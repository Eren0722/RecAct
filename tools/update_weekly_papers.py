"""Collect a completed week of Agentic Rec candidates from the arXiv Atom API."""

import argparse
import re
import sys
import time
import xml.etree.ElementTree as ET
from datetime import UTC, date, datetime, timedelta
from html import escape
from json import dumps, loads
from pathlib import Path
from tempfile import NamedTemporaryFile
from textwrap import wrap
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
ARXIV_API = "https://export.arxiv.org/api/query"
ATOM = {"a": "http://www.w3.org/2005/Atom", "s": "http://a9.com/-/spec/opensearch/1.1/"}
PAGE_SIZE = 80
MAX_PAGES = 10
MAX_FEED_BYTES = 2_000_000
ARXIV_ID = re.compile(
    r"https?://arxiv\.org/abs/(?P<id>\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7})v(?P<version>[1-9]\d*)"
)

REC_QUERY = ("recommender", "recommenders", "recommendation", "recommendations", "RecSys")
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
        r"code evolution|harness evolution)\b", re.I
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
    if REC_CONTEXT.search(context) is None or AGENT.search(context) is None:
        return None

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
        entries.append((int(identity["version"]), {
            "id": arxiv_id,
            "title": title,
            "url": f"https://arxiv.org/abs/{arxiv_id}",
            "authors": authors,
            "published": published.astimezone(UTC).date().isoformat(),
            "summary": excerpt(abstract),
            "topic": paper_topic(title, abstract),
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

    papers = [paper for _, paper in by_id.values() if start <= paper["published"] <= end and paper["topic"]]
    papers.sort(key=lambda paper: (paper["published"], paper["id"]), reverse=True)
    return {"week_start": start, "week_end": end, "papers": papers}


def markdown_text(value):
    return re.sub(r"([\\`*_{}\[\]~|])", r"\\\1", escape(value, quote=False))


def render_week(issue):
    start, end = issue["week_start"], issue["week_end"]
    lines = [
        f"# Agentic Rec 周报 · {start}", "",
        "[周报归档](README.md) · [本期 JSON](" + start + ".json)", "",
        f"首次提交时间为 {start} 至 {end}（UTC，含首尾）。",
        f"从 arXiv 检索得到 **{len(issue['papers'])} 篇自动筛选候选**，待人工核对范围和代码。", "",
    ]
    for paper in issue["papers"]:
        authors = ", ".join(markdown_text(author) for author in paper["authors"])
        lines += [
            f"## [{markdown_text(paper['title'])}]({paper['url']})", "",
            f"{TOPIC_LABELS[paper['topic']]} · {paper['published']} · {authors}", "",
            markdown_text(paper["summary"]), "",
        ]
    if not issue["papers"]:
        lines += ["本周没有找到符合自动筛选条件的论文。", ""]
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


def render_week_card(issue):
    """Render a compact GitHub README preview from the same feed as the portal."""
    papers = issue["papers"]
    dates = f"{issue['week_start']} — {issue['week_end']}"
    rows = []
    y = 116
    for paper in papers[:4]:
        title_lines = wrap(paper["title"], width=62, max_lines=2, placeholder="…")
        rows.append(f'<path d="M29 {y - 19}H691" stroke="#d9e3dc"/>')
        rows.append(f'<path d="M32 {y - 8}h9l4 4v11H32z" fill="none" stroke="#217261"/>')
        for line in title_lines:
            rows.append(f'<text x="58" y="{y}" class="paper-title">{escape(line)}</text>')
            y += 22
        label = f"{paper['published']}  ·  {TOPIC_LABELS[paper['topic']]}"
        rows.append(f'<text x="58" y="{y - 4}" class="meta">{escape(label)}</text>')
        y += 34
    footer = "View the complete issue ↗" if papers else "No matching papers this week ↗"
    height = y + 22
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{height}" viewBox="0 0 720 {height}">',
        f'<title>RecAct weekly papers · {escape(dates)}</title>',
        '<style>.paper-title{font:600 16px system-ui,sans-serif;fill:#173b35}'
        '.meta{font:13px system-ui,sans-serif;fill:#41645b}'
        '.date{font:13px system-ui,sans-serif;fill:#d7e9dc}</style>',
        f'<rect x=".5" y=".5" width="719" height="{height - 1}" rx="16" fill="#f3f8f2" stroke="#c9dbd0"/>',
        '<path d="M16 1h688a15 15 0 0 1 15 15v66H1V16A15 15 0 0 1 16 1z" fill="#123d36"/>',
        '<path d="M30 25h23v24H30zM30 33h23m-17-12v8m11-8v8" fill="none" stroke="#bce2a8" stroke-width="1.7"/>',
        '<text x="67" y="46" font-family="Georgia,serif" font-size="27" fill="#fff">Agentic Rec Weekly</text>',
        f'<text x="31" y="68" class="date">{escape(dates)}  ·  {len(papers)} arXiv candidates</text>',
        *rows,
        f'<text x="31" y="{y - 4}" class="meta">{escape(footer)}</text>',
        '</svg>', '',
    ])


def save_issue(issue, output_dir):
    start = issue["week_start"]
    past = set()
    for path in output_dir.glob("????-??-??.json"):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.stem) and path.with_suffix(".md").is_file():
            past.add(path.stem)
    weeks = sorted(past | {start}, reverse=True)
    archive = [
        "# Agentic Rec 每周论文", "",
        "按 arXiv 首次提交时间（UTC）归档。主题标签由规则生成，所有论文均待人工核对。",
        "", "## 历史周报", "",
    ] + [f"- [{week}]({week}.md) · [JSON]({week}.json)" for week in weeks]
    serialized = dumps(issue, ensure_ascii=False, indent=2) + "\n"
    newest = serialized
    if weeks[0] != start:
        newest = (output_dir / f"{weeks[0]}.json").read_text(encoding="utf-8")
        if loads(newest)["week_start"] != weeks[0]:
            raise ValueError("Newest archived issue has an inconsistent date")
    card = render_week_card(loads(newest))
    output_dir.mkdir(parents=True, exist_ok=True)
    write_if_changed(output_dir / f"{start}.md", render_week(issue))
    write_if_changed(output_dir / f"{start}.json", serialized)
    write_if_changed(output_dir / "latest.json", newest)
    write_if_changed(output_dir / "latest.svg", card)
    write_if_changed(output_dir / "README.md", "\n".join(archive) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--week", type=date.fromisoformat, help="first day of the week, a Monday in UTC")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs" / "weekly-papers")
    args = parser.parse_args(argv)
    latest = previous_week(datetime.now(UTC).date())
    week_start = args.week or latest
    if week_start.weekday() != 0 or week_start > latest:
        parser.error("--week must be the Monday of a completed UTC week")
    try:
        issue = collect(week_start)
        save_issue(issue, args.output_dir)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Weekly papers update failed: {error}\n")
    print(f"{issue['week_start']} to {issue['week_end']}: {len(issue['papers'])} candidate papers")


if __name__ == "__main__":
    sys.exit(main())
