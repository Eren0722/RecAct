"""Collect a completed week of Agentic Rec candidates from the arXiv Atom API."""

import argparse
import csv
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from datetime import UTC, date, datetime, timedelta
from html import escape
from json import dumps, loads
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
ARXIV_API = "https://export.arxiv.org/api/query"
ATOM = {"a": "http://www.w3.org/2005/Atom", "s": "http://a9.com/-/spec/opensearch/1.1/",
        "arxiv": "http://arxiv.org/schemas/atom"}
PAGE_SIZE = 80
MAX_PAGES = 10
MAX_FEED_BYTES = 2_000_000
ARXIV_ID = re.compile(
    r"https?://arxiv\.org/abs/(?P<id>\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7})v(?P<version>[1-9]\d*)"
)

REC_QUERY = ("recommender", "recommenders", "recommendation", "recommendations", "RecSys",
             "personalized information discovery")
AGENT_QUERY = ("agent", "agents", "agentic", "multi-agent", "self-evolving", "self-improvement")

REC_CONTEXT = re.compile(
    r"\b(?:recommenders?|recsys|"
    r"recommendations? (?:systems?|agents?|frameworks?|tasks?|models?|benchmarks?|pipelines?)|"
    r"(?:item|product|sequential|generative|conversational|collaborative|interactive|personalized|"
    r"proactive|music|movie|poi|news|next[- ]item|agentic|multimodal) recommendations?)\b",
    re.I,
)
REC_TITLE = re.compile(r"\b(?:recommendations?|recommenders?|recsys|recommending)\b", re.I)
AGENT = re.compile(r"\b(?:agentic|agents?)\b", re.I)
DIRECT = re.compile(
    r"\b(?:agentic(?:\s+[\w-]+){0,3}\s+(?:recommendations?|recommenders?)|"
    r"(?:recommendation|recommender) agents?|agents? for (?:\w+ )?(?:recommendation|recommenders?)|"
    r"agent[- ](?:based|driven|assisted|powered)(?:\s+[\w-]+){0,3}\s+(?:recommendations?|recommenders?))\b",
    re.I,
)
CENTRAL = re.compile(
    r"\b(?:we|this (?:paper|work|study))\s+(?:propose|proposes|introduce|introduces|"
    r"present|presents|develop|develops|design|designs|build|builds|"
    r"study|studies|evaluate|evaluates|investigate|investigates)\b", re.I
)
MECHANISMS = {
    "self-improvement": re.compile(
        r"\b(?:self[- ](?:evolv\w*|improv\w*|iterat\w*)|recursive self.improvement|"
        r"code evolution|harness evolution|skill bank evolution|weight edits?|weight editing)\b", re.I
    ),
    "simulation": re.compile(r"\b(?:user simulat\w*|synthetic users?|simulated users?)\b", re.I),
    "memory": re.compile(r"\b(?:memor(?:y|ies)|profile(?:s| update)?|collaborative evidence)\b", re.I),
    "tools": re.compile(
        r"\b(?:tool[- ](?:use|using|calls?|calling|augmented|driven)|tools?|"
        r"active retriev\w*|information seeking|call(?:s|ing)? \w+ tools?)\b", re.I
    ),
    "planning": re.compile(
        r"\b(?:planning|planner|feedback|reflection|coordination|orchestration|"
        r"multi[- ]agents?|query revision|dialogue|autonomous|action|iterative)\b", re.I
    ),
    "evaluation": re.compile(r"\b(?:benchmarks?|bake[- ]off|evaluation frameworks?)\b", re.I),
}
CODE_REPO = re.compile(r"https://github\.com/([a-zA-Z0-9][a-zA-Z0-9-]*/[a-zA-Z0-9_.-]+[a-zA-Z0-9_-])")
ANON_REPO = re.compile(r"https://anonymous\.4open\.science/r/([A-Za-z0-9][A-Za-z0-9_-]*)/")
CODE_MENTION = re.compile(
    r"\b(?:code|implementation|source)\s*(?:(?:is\s+)?(?:publicly\s+)?available\s+at\s*)?[:：]?\s*"
    r"(" + CODE_REPO.pattern + r")(?=[/\s.)]|$)", re.I,
)
README_START = "<!-- weekly-papers:start -->"
README_END = "<!-- weekly-papers:end -->"

TOPIC_LABELS = {
    "memory": "Memory",
    "tools": "Tools",
    "planning": "Planning",
    "simulation": "Simulation",
    "evaluation": "Evaluation",
    "self-improvement": "Self-improvement",
    "agentic-recommendation": "Agentic recommendation",
}


def previous_week(today):
    return today - timedelta(days=today.weekday() + 7)


def query_for(week_start):
    def fields(terms):
        return " OR ".join(f'{field}:"{term}"' for field in ("ti", "abs") for term in terms)

    start = week_start.strftime("%Y%m%d")
    end = (week_start + timedelta(days=6)).strftime("%Y%m%d")
    return f"({fields(REC_QUERY)}) AND ({fields(AGENT_QUERY)}) AND submittedDate:[{start}0000 TO {end}2359]"


def paper_topic(title, abstract):
    context = f"{title} {abstract}"
    if (AGENT.search(title) and re.search(r"information discovery", title, re.I)
            and all(re.search(pattern, abstract, re.I) for pattern in
                    (r"recommendations?", r"user state", r"retrieval", r"ranking"))):
        return "planning"
    if REC_CONTEXT.search(context) is None or AGENT.search(context) is None:
        return None

    if re.search(r"candidate[- ]ranking agent", title, re.I) and re.search(r"skill bank", abstract, re.I):
        return "self-improvement"
    if (MECHANISMS["self-improvement"].search(title)
            and re.search(r"LLM agent", abstract, re.I)
            and re.search(r"evaluat\w* (?:candidate programs|interventions)", abstract, re.I)
            and re.search(r"(?:feedback|subsequent interactions)", abstract, re.I)):
        return "self-improvement"

    signals = [key for key, pattern in MECHANISMS.items() if pattern.search(context)]
    if not DIRECT.search(title) and not signals:
        return None

    # A background mention of agents should not qualify an ordinary ranker.
    # Prefer recommendation/agent language in the title or in the contribution sentence.
    contribution = CENTRAL.search(abstract)
    focal = abstract[contribution.start():].split(". ", 1)[0] if contribution else ""
    rsi = "self-improvement" in signals and (
        MECHANISMS["self-improvement"].search(title) or
        MECHANISMS["self-improvement"].search(focal)
    )
    central = DIRECT.search(title) or (
        REC_TITLE.search(title) and AGENT.search(title)
    ) or DIRECT.search(focal) or (
        REC_TITLE.search(title) and AGENT.search(focal) and
        any(pattern.search(focal) for pattern in MECHANISMS.values())
    ) or (REC_TITLE.search(title) and rsi and AGENT.search(focal))
    if not central:
        return None
    if rsi:
        return "self-improvement"
    for key in ("evaluation", "simulation", "memory", "tools", "planning"):
        if MECHANISMS[key].search(title):
            return key
    return next((key for key in signals if key != "self-improvement"), "agentic-recommendation")


def excerpt(text, words=24):
    parts = text.split()
    return " ".join(parts[:words]) + ("…" if len(parts) > words else "")


def parse_feed(payload):
    try:
        feed = ET.fromstring(payload)
    except ET.ParseError as error:
        raise ValueError(f"Malformed arXiv Atom response: {error}") from error
    if feed.tag != f"{{{ATOM['a']}}}feed":
        raise ValueError("arXiv API response is not an Atom feed")

    try:
        total = int(feed.findtext("s:totalResults", "-1", ATOM))
        offset = int(feed.findtext("s:startIndex", "-1", ATOM))
    except ValueError as error:
        raise ValueError("Invalid arXiv pagination metadata") from error
    if total < 0 or offset < 0:
        raise ValueError("arXiv response is missing pagination metadata")

    entries = []
    for entry in feed.findall("a:entry", ATOM):
        def metadata(field):
            return " ".join(entry.findtext(field, "", ATOM).split())

        identity = ARXIV_ID.fullmatch(metadata("a:id"))
        title = metadata("a:title")
        abstract = metadata("a:summary")
        authors = [" ".join((name.text or "").split()) for name in entry.findall("a:author/a:name", ATOM)]
        if identity is None or not title or not abstract or not authors or not all(authors):
            raise ValueError("arXiv returned an error record or incomplete paper metadata")
        try:
            published = datetime.fromisoformat(metadata("a:published"))
            if published.tzinfo is None:
                raise ValueError("missing timezone")
        except ValueError as error:
            raise ValueError("Paper has an invalid first-publication time") from error
        arxiv_id = identity["id"]
        code = CODE_MENTION.search(metadata("arxiv:comment"))
        entries.append((int(identity["version"]), {
            "id": arxiv_id,
            "title": title,
            "url": f"https://arxiv.org/abs/{arxiv_id}",
            "authors": authors,
            "published": published.astimezone(UTC).date().isoformat(),
            "summary": excerpt(abstract),
            "topic": paper_topic(title, abstract),
            **({"code": code.group(1)} if code else {}),
        }))
    return total, offset, entries


def fetch_page(query, start):
    params = urlencode({
        "search_query": query,
        "start": start,
        "max_results": PAGE_SIZE,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    })
    request = Request(f"{ARXIV_API}?{params}", headers={
        "User-Agent": "RecAct weekly papers (https://github.com/Eren0722/RecAct)",
        "Accept": "application/atom+xml",
    })
    for attempt in range(3):
        try:
            with urlopen(request, timeout=30) as response:
                payload = response.read(MAX_FEED_BYTES + 1)
            if len(payload) > MAX_FEED_BYTES:
                raise ValueError("arXiv Atom response exceeded the size limit")
            return payload
        except HTTPError as error:
            if error.code not in {429, 500, 502, 503, 504} or attempt == 2:
                raise
            retry_after = error.headers.get("Retry-After", "")
            if retry_after and (not retry_after.isdecimal() or int(retry_after) > 60):
                raise
            time.sleep(max(3 * 2**attempt, int(retry_after or 0)))
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(3 * 2**attempt)


def reviewed_topics():
    """Recover reviewed preprints that the abstract-only screen misses."""
    labels = {
        "rsi": "self-improvement", "simulation-user": "simulation",
        "simulation-data": "simulation", "simulation-environment": "simulation",
        "rec-quality": "evaluation", "output-quality": "evaluation",
        "action-quality": "evaluation", "simulation-validity": "evaluation",
        "simulation-utility": "evaluation", "memory": "memory",
        "tool-use": "tools", "retrieval-process": "tools",
    }
    with (ROOT / "papers" / "catalog.tsv").open(encoding="utf-8", newline="") as stream:
        return {
            row["preprint"]: next(
                (labels.get(t, "tools") for t in row["topics"].split(",")
                 if t in labels or t.startswith("tools-")), "planning"
            )
            for row in csv.DictReader(stream, delimiter="\t", restval="")
            if row["preprint"]
        }


def collect(week_start, fetch=fetch_page):
    start = week_start.isoformat()
    end = (week_start + timedelta(days=6)).isoformat()
    query = query_for(week_start)
    by_id = {}
    offset = 0
    total = None
    for page in range(MAX_PAGES):
        if page:
            time.sleep(3)
        reported, returned_offset, entries = parse_feed(fetch(query, offset))
        if total is None:
            total = reported
            if total > PAGE_SIZE * MAX_PAGES:
                raise ValueError(f"arXiv query returned {total} papers, above the pagination limit")
        if reported != total or returned_offset != offset or len(entries) != min(PAGE_SIZE, total - offset):
            raise ValueError("arXiv pagination changed or returned an incomplete page")
        for version, paper in entries:
            if version > by_id.get(paper["id"], (0, None))[0]:
                by_id[paper["id"]] = version, paper
        offset += len(entries)
        if offset == total:
            break
    else:
        raise ValueError("arXiv pagination did not complete")

    reviewed = reviewed_topics()
    papers = []
    for _, paper in by_id.values():
        if start <= paper["published"] <= end:
            paper["topic"] = paper["topic"] or reviewed.get(paper["id"])
            if paper["topic"]:
                papers.append(paper)
    papers.sort(key=lambda paper: (paper["published"], paper["id"]), reverse=True)
    return {"week_start": start, "week_end": end, "papers": papers}


def markdown_text(value):
    return re.sub(r"([\\`*_{}\[\]~|])", r"\\\1", escape(value, quote=False))


def render_week(issue):
    start, end = issue["week_start"], issue["week_end"]
    lines = [
        f"# Agentic Rec 周报 · {start}", "",
        "[周报归档](README.md) · [本期 JSON](" + start + ".json)", "",
        f"首次公开时间为 {start} 至 {end}（UTC，含首尾）。",
        f"本期 **{len(issue['papers'])} 篇**，包括 arXiv 候选及已核对的会议和期刊条目。", "",
    ]
    for paper in issue["papers"]:
        authors = ", ".join(markdown_text(author) for author in paper["authors"])
        code = f" · [作者代码]({paper['code']})" if paper.get("code") else ""
        venue = f" · {markdown_text(paper['venue'])}" if paper.get("venue") else ""
        lines += [
            f"## [{markdown_text(paper['title'])}]({paper['url']})", "",
            f"{TOPIC_LABELS[paper['topic']]} · {paper['published']} · {authors}{venue}{code}", "",
            markdown_text(paper["summary"]), "",
        ]
    if not issue["papers"]:
        lines += ["按作品首次公开时间去重后，本周暂无新增论文。", ""]
    return "\n".join(lines)


def write_if_changed(path, content):
    encoded = content.encode()
    if path.exists() and path.read_bytes() == encoded:
        return
    with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(encoded)
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def code_available(url):
    match = CODE_REPO.fullmatch(url)
    if not match:
        return False
    headers = {
        "User-Agent": "RecAct weekly papers",
        "Accept": "application/vnd.github+json",
    }
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = Request(f"https://api.github.com/repos/{match.group(1)}", headers=headers)
    try:
        with urlopen(request, timeout=8) as response:
            metadata = loads(response.read(256_000))
        return metadata["private"] is False and metadata["size"] > 0
    except (OSError, ValueError, KeyError):
        return False


def anonymous_code_available(url, path):
    # Only probe a maintained source file. The landing page can be an empty JS shell.
    repo = ANON_REPO.fullmatch(url)
    if not repo or not re.fullmatch(r"(?:[\w-]+/)*[\w-]+\.(?:py|js|ts|ipynb|rs|java|cpp|R)", path):
        return False
    api = f"https://anonymous.4open.science/api/repo/{repo.group(1)}/file/{path}"
    request = Request(api, headers={"User-Agent": "RecAct weekly papers"})
    try:
        with urlopen(request, timeout=8) as response:
            content = response.read(2048).strip()
            return bool(content) and not content.startswith((b"<", b'{"error"'))
    except OSError:
        return False


def verify_code_links(issue):
    known = loads((ROOT / "papers" / "author-code.json").read_text(encoding="utf-8"))
    for paper in issue["papers"]:
        extracted = paper.pop("code", None)
        candidate = known.get(paper["id"]) or extracted
        if isinstance(candidate, dict) and paper["id"] in known:
            if anonymous_code_available(candidate["url"], candidate["file"]):
                paper["code"] = candidate["url"]
        elif isinstance(candidate, str) and code_available(candidate):
            paper["code"] = candidate


def add_publisher_papers(issue, entries=None):
    if entries is None:
        entries = loads((ROOT / "papers" / "publisher-papers.json").read_text(encoding="utf-8"))
    papers = {paper["id"]: paper for paper in issue["papers"]}
    for paper in entries:
        # A reviewed record uses the work's earliest public date and the same
        # ID as a subsequent preprint. Do not count the later deposit again.
        current = papers.get(paper["id"])
        if current and current["published"] < paper["published"]:
            continue
        papers.pop(paper["id"], None)
        if issue["week_start"] <= paper["published"] <= issue["week_end"]:
            papers[paper["id"]] = paper.copy()
    issue["papers"] = sorted(papers.values(), key=lambda paper: (paper["published"], paper["id"]), reverse=True)


def update_readme(path, issue):
    content = path.read_text(encoding="utf-8")
    if content.count(README_START) != 1 or content.count(README_END) != 1:
        raise ValueError("README needs exactly one pair of weekly paper markers")
    before, _, remaining = content.partition(README_START)
    _, end, after = remaining.partition(README_END)
    if not end:
        raise ValueError("README weekly markers are out of order")
    papers = issue["papers"]
    lines = ["", "", f"**{issue['week_start']} 至 {issue['week_end']}（UTC）**", ""]
    for paper in papers:
        code = f" · [作者代码]({paper['code']})" if paper.get("code") else ""
        venue = f" · {markdown_text(paper['venue'])}" if paper.get("venue") else ""
        lines.append(f"- [{markdown_text(paper['title'])}]({paper['url']}){venue}{code}")
    if not papers:
        lines.append("本周未筛出符合条件的论文。")
    write_if_changed(path, before + README_START + "\n".join(lines) + "\n\n" + README_END + after)


def save_issue(issue, output_dir):
    start = issue["week_start"]
    past = set()
    for path in output_dir.glob("????-??-??.json"):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.stem) and path.with_suffix(".md").is_file():
            past.add(path.stem)
    weeks = sorted(past | {start}, reverse=True)
    archive = [
        "# Agentic Rec 每周论文", "",
        "同一作品按最早核实的公开日期归档，会议和期刊条目标有出处。",
        "", "## 历史周报", "",
    ] + [f"- [{week}]({week}.md) · [JSON]({week}.json)" for week in weeks]
    serialized = dumps(issue, ensure_ascii=False, indent=2) + "\n"
    newest = serialized
    if weeks[0] != start:
        newest = (output_dir / f"{weeks[0]}.json").read_text(encoding="utf-8")
        if loads(newest)["week_start"] != weeks[0]:
            raise ValueError("Newest archived issue has an inconsistent date")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_if_changed(output_dir / f"{start}.md", render_week(issue))
    write_if_changed(output_dir / f"{start}.json", serialized)
    write_if_changed(output_dir / "latest.json", newest)
    write_if_changed(output_dir / "README.md", "\n".join(archive) + "\n")


def save_month(output_dir):
    latest = loads((output_dir / "latest.json").read_text(encoding="utf-8"))
    start = date.fromisoformat(latest["week_start"]) - timedelta(weeks=3)
    weeks = sorted(
        (path.stem for path in output_dir.glob("????-??-??.json")
         if re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.stem) and path.with_suffix(".md").is_file()),
        reverse=True,
    )
    papers = {}
    for week in weeks:
        if start.isoformat() <= week <= latest["week_start"]:
            issue = loads((output_dir / f"{week}.json").read_text(encoding="utf-8"))
            for paper in issue["papers"]:
                papers.setdefault(paper["id"], paper)
    month = {
        "week_start": start.isoformat(),
        "week_end": latest["week_end"],
        "papers": sorted(papers.values(), key=lambda paper: (paper["published"], paper["id"]), reverse=True),
        "weeks": weeks,
    }
    write_if_changed(output_dir / "month.json", dumps(month, ensure_ascii=False, indent=2) + "\n")
    return month


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--week", type=date.fromisoformat, help="first day of the week, a Monday in UTC")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs" / "weekly-papers")
    parser.add_argument("--readme", type=Path, help="update the marked weekly section in this README")
    parser.add_argument("--refresh-month", action="store_true", help="recheck all four weeks ending at the selected week")
    args = parser.parse_args(argv)
    if args.readme and args.readme.resolve() == (args.output_dir / "README.md").resolve():
        parser.error("--readme must differ from the archive README")
    latest = previous_week(datetime.now(UTC).date())
    week_start = args.week or latest
    if week_start.weekday() != 0 or week_start > latest:
        parser.error("--week must be the Monday of a completed UTC week")
    try:
        weeks = [week_start]
        if args.week is None:
            recent = (week_start - timedelta(weeks=offset) for offset in range(7, 0, -1))
            weeks = [week for week in recent
                     if not (args.output_dir / f"{week.isoformat()}.json").is_file()] + weeks
        if args.refresh_month:
            weeks = sorted(set(weeks) | {week_start - timedelta(weeks=offset) for offset in range(4)})
        for index, week in enumerate(weeks):
            if index:
                time.sleep(3)
            issue = collect(week)
            add_publisher_papers(issue)
            verify_code_links(issue)
            save_issue(issue, args.output_dir)
            print(f"{issue['week_start']} to {issue['week_end']}: {len(issue['papers'])} candidate papers")
        month = save_month(args.output_dir)
        if args.readme:
            update_readme(args.readme, month)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Weekly papers update failed: {error}\n")


if __name__ == "__main__":
    sys.exit(main())
