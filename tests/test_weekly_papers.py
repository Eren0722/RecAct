import json
import unittest
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import update_weekly_papers as weekly


START = date(2026, 11, 30)


def atom_page(records, *, total=None, offset=0):
    atom = "{" + weekly.ATOM["a"] + "}"
    search = "{" + weekly.ATOM["s"] + "}"
    feed = ET.Element(atom + "feed")
    ET.SubElement(feed, search + "totalResults").text = str(len(records) if total is None else total)
    ET.SubElement(feed, search + "startIndex").text = str(offset)
    for arxiv_id, published, title, abstract in records:
        entry = ET.SubElement(feed, atom + "entry")
        for field, value in {
            "id": f"http://arxiv.org/abs/{arxiv_id}",
            "title": title,
            "published": published,
            "summary": abstract,
        }.items():
            ET.SubElement(entry, atom + field).text = value
        author = ET.SubElement(entry, atom + "author")
        ET.SubElement(author, atom + "name").text = "Example Author"
    return ET.tostring(feed, encoding="utf-8")


class WeeklyPaperTests(unittest.TestCase):
    def test_completed_week_crosses_years(self):
        self.assertEqual(weekly.previous_week(date(2027, 1, 4)), date(2026, 12, 28))
        self.assertEqual(weekly.previous_week(date(2027, 1, 10)), date(2026, 12, 28))
        self.assertIn("submittedDate:[202612280000 TO 202701032359]", weekly.query_for(date(2026, 12, 28)))

    def test_selects_recommendation_agent_mechanisms(self):
        self.assertEqual(weekly.paper_topic(
            "Memory-Augmented Agentic Recommendation",
            "We build a recommender with a collaborative memory.",
        ), "memory")
        self.assertEqual(weekly.paper_topic(
            "Tool-Using Agents for Conversational Recommendation",
            "The agent calls a catalogue tool and revises its recommendation.",
        ), "tools")
        self.assertEqual(weekly.paper_topic(
            "Recursive Self-Improvement of Recommender Systems",
            "We introduce an agent for iterative code evolution and evaluate its changes.",
        ), "self-improvement")

    def test_does_not_promote_gr_or_generic_agents(self):
        self.assertIsNone(weekly.paper_topic(
            "A Generative Recommender with Better Semantic IDs",
            "Prior agents use tools. We propose a lightweight sequence ranker for generative recommendation.",
        ))
        self.assertIsNone(weekly.paper_topic(
            "Robotic Agent Planning with Memory",
            "We design a planning agent and provide recommendations for its deployment.",
        ))
        self.assertIsNone(weekly.paper_topic(
            "A Better Recommender with Recursive Self-Improvement",
            "We use self-training to improve a sequential recommendation model without external feedback.",
        ))
        self.assertIsNone(weekly.paper_topic(
            "An Agentic Information Discovery System",
            "We build a research agent with retrieval and ranking for scientific papers.",
        ))

    def test_selects_verified_recent_agent_mechanisms(self):
        examples = [
            ("Candidate-Ranking Agent with Feedback-Refined Transferable Skills",
             "Agentic recommender systems can use a skill bank to guide candidate ordering.",
             "self-improvement"),
            ("Agentic Waterfall: An Intent-Driven Information Discovery Framework",
             "Users direct recommendations. Our controller maintains user state and coordinates retrieval and ranking.",
             "planning"),
            ("WeightRec: Evolving Sequential Recommenders with LLM-Guided Weight Edits",
             "We propose a framework for sequential recommenders. An LLM agent evaluates candidate programs on subsequent interactions.",
             "self-improvement"),
        ]
        for title, abstract, expected in examples:
            with self.subTest(title=title):
                self.assertEqual(weekly.paper_topic(title, abstract), expected)

    def test_reviewed_work_survives_filter_without_promoting_similar_titles(self):
        title = "User simulation for recommender systems"
        abstract = "We study the choices made by simulated users."
        records = [
            (paper_id + "v1", "2026-12-03T02:00:00Z", title, abstract)
            for paper_id in ("2612.00001", "2612.00002")
        ]
        with patch.object(weekly, "reviewed_topics", return_value={"2612.00001": "simulation"}):
            issue = weekly.collect(START, fetch=lambda *_: atom_page(records))
        self.assertEqual([(p["id"], p["topic"]) for p in issue["papers"]], [("2612.00001", "simulation")])

    def test_earlier_public_version_displaces_later_preprint_across_weeks(self):
        record = {"id": "2612.00001", "published": "2026-11-25", "venue": "Workshop"}
        earlier = {"week_start": "2026-11-23", "week_end": "2026-11-29", "papers": []}
        later = {"week_start": "2026-11-30", "week_end": "2026-12-06", "papers": [
            {"id": "2612.00001", "published": "2026-12-03"},
            {"id": "2612.00002", "published": "2026-12-04"},
        ]}
        for issue in (earlier, later):
            weekly.add_publisher_papers(issue, [record])
            weekly.add_publisher_papers(issue, [record])
        self.assertEqual(earlier["papers"], [record])
        self.assertEqual([p["id"] for p in later["papers"]], ["2612.00002"])

    def test_all_candidates_can_be_earlier_releases(self):
        issue = {"week_start": "2026-12-21", "week_end": "2026-12-27", "papers": [
            {"id": "2612.00001", "published": "2026-12-21"},
        ]}
        weekly.add_publisher_papers(issue, [{"id": "2612.00001", "published": "2026-10-03"}])
        self.assertEqual(issue["papers"], [])
        self.assertIn("本周暂无新增论文", weekly.render_week(issue))

    def test_later_venue_date_does_not_replace_first_submission(self):
        first = {"id": "2612.00001", "published": "2026-12-03"}
        issue = {"week_start": "2026-11-30", "week_end": "2026-12-06", "papers": [first]}
        weekly.add_publisher_papers(issue, [dict(first, published="2026-12-04")])
        self.assertEqual(issue["papers"], [first])

    def test_formal_publication_appears_only_in_its_own_week(self):
        current = {"week_start": "2026-11-30", "week_end": "2026-12-06", "papers": []}
        earlier = {"week_start": "2026-11-23", "week_end": "2026-11-29", "papers": []}
        records = [{"id": "10.1038/s41598-026-82871-2", "published": "2026-12-03"}]
        weekly.add_publisher_papers(current, records)
        weekly.add_publisher_papers(current, records)
        weekly.add_publisher_papers(earlier, records)
        self.assertEqual(len(current["papers"]), 1)
        self.assertEqual(current["papers"][0]["id"], "10.1038/s41598-026-82871-2")
        self.assertEqual(earlier["papers"], [])

    def test_feed_selects_first_publication_and_deduplicates_versions(self):
        records = [
            ("2612.00001v1", "2026-12-01T10:00:00Z", "Memory for Agentic Recommendation", "A recommender agent."),
            ("2612.00001v3", "2026-12-01T10:00:00Z", "Memory in Agentic Recommendation", "A recommender agent."),
            ("2612.00002v1", "2026-12-07T01:00:00+02:00", "Agents for Item Recommendation", "We use tooling."),
            ("2611.00001v2", "2026-11-29T23:59:59Z", "Tool-Using Recommender Agents", "We use tools."),
            ("2612.00003v1", "2026-12-07T00:00:00Z", "Tool-Using Recommender Agents", "We use tools."),
            ("2612.00004v1", "2026-12-02T00:00:00Z", "Generative Recommendation with SIDs", "We tune T5."),
        ]
        result = weekly.collect(START, fetch=lambda query, start: atom_page(records))
        self.assertEqual(result["week_start"], "2026-11-30")
        self.assertEqual(result["week_end"], "2026-12-06")
        self.assertEqual([paper["id"] for paper in result["papers"]], ["2612.00002", "2612.00001"])
        self.assertEqual(result["papers"][0]["published"], "2026-12-06")
        self.assertEqual(result["papers"][1]["title"], "Memory in Agentic Recommendation")
        self.assertEqual(result["papers"][1]["url"], "https://arxiv.org/abs/2612.00001")
        self.assertEqual(result["papers"][1]["authors"], ["Example Author"])

    def test_uses_serial_paging_and_waits_between_requests(self):
        paper = ("2612.00001v1", "2026-12-03T00:00:00Z", "Tool-Using Recommender Agents", "We use tools.")
        fetches = []

        def fetch(query, offset):
            fetches.append(offset)
            return atom_page([paper], total=2, offset=offset)

        with patch.object(weekly, "PAGE_SIZE", 1), patch.object(weekly.time, "sleep") as pause:
            result = weekly.collect(START, fetch=fetch)
        self.assertEqual(fetches, [0, 1])
        pause.assert_called_once_with(3)
        self.assertEqual(len(result["papers"]), 1)

    def test_faulty_or_truncated_feeds_do_not_become_empty_reports(self):
        broken = [
            (b"<feed", "Malformed"),
            (b"<html />", "not an Atom"),
            (atom_page([], total=1), "incomplete"),
            (atom_page([], total=1_000), "above the pagination limit"),
            (atom_page([], offset=1), "incomplete"),
            (atom_page([("error", "2026-12-03T10:00:00Z", "Error", "Bad query")]), "error record"),
        ]
        for page, message in broken:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                weekly.collect(START, fetch=lambda query, start: page)
        self.assertEqual(weekly.collect(START, fetch=lambda query, start: atom_page([]))["papers"], [])

    def test_output_is_stable_and_backfill_keeps_latest(self):
        with TemporaryDirectory() as scratch:
            output = Path(scratch) / "weekly"
            older = {"week_start": "2026-11-30", "week_end": "2026-12-06", "papers": []}
            newer = {"week_start": "2026-12-07", "week_end": "2026-12-13", "papers": []}
            weekly.save_issue(newer, output)
            weekly.save_issue(older, output)
            prior = {file.name: file.read_bytes() for file in output.iterdir()}
            weekly.save_issue(older, output)
            self.assertEqual(prior, {file.name: file.read_bytes() for file in output.iterdir()})
            self.assertEqual(json.loads(prior["latest.json"]), newer)
            self.assertEqual(json.loads(prior["2026-11-30.json"]), older)
            self.assertIn(b"[2026-12-07](2026-12-07.md)", prior["README.md"])
            self.assertIn(b"[2026-11-30](2026-11-30.md)", prior["README.md"])

    def test_escapes_untrusted_metadata_for_markdown(self):
        paper = {
            "id": "2612.00001", "title": "Tools for [Agentic] Recommendation <img src=x>",
            "url": "https://arxiv.org/abs/2612.00001", "authors": ["A & B"],
            "published": "2026-12-03", "summary": "[click](https://example.test)",
            "topic": "tools",
        }
        rendered = weekly.render_week({
            "week_start": "2026-11-30", "week_end": "2026-12-06", "papers": [paper]
        })
        self.assertIn(r"\[Agentic\]", rendered)
        self.assertIn("&lt;img src=x&gt;", rendered)
        self.assertIn("A &amp; B", rendered)
        self.assertIn(r"\[click\](https://example.test)", rendered)

    def test_readme_replaces_only_the_marked_section(self):
        issue = {
            "week_start": "2026-11-30", "week_end": "2026-12-06", "papers": [{
                "title": "Tools for [Agentic] Recommendation", "url": "https://arxiv.org/abs/2612.00001",
                "code": "https://github.com/example/paper",
            }],
        }
        with TemporaryDirectory() as scratch:
            path = Path(scratch) / "README.md"
            path.write_text(f"# Intro\n{weekly.README_START}\nPrevious\n{weekly.README_END}\n## Install\n")
            weekly.update_readme(path, issue)
            before = path.read_bytes()
            weekly.update_readme(path, issue)
            self.assertEqual(path.read_bytes(), before)
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("# Intro\n"))
            self.assertTrue(text.endswith("\n## Install\n"))
            self.assertNotIn("Previous", text)
            self.assertIn(r"[Tools for \[Agentic\] Recommendation](https://arxiv.org/abs/2612.00001)", text)
            self.assertIn("[作者代码](https://github.com/example/paper)", text)

    def test_month_excludes_older_papers_but_keeps_browsable_weeks(self):
        with TemporaryDirectory() as scratch:
            output = Path(scratch)
            for start, end, paper in [
                ("2026-11-02", "2026-11-08", "2611.00001"),
                ("2026-11-09", "2026-11-15", "2611.00002"),
                ("2026-11-30", "2026-12-06", "2612.00001"),
            ]:
                weekly.save_issue({"week_start": start, "week_end": end, "papers": [{
                    "id": paper, "title": paper, "published": start, "authors": [],
                    "summary": "", "url": f"https://arxiv.org/abs/{paper}", "topic": "tools",
                }]}, output)
            month = weekly.save_month(output)
            self.assertEqual(month["week_start"], "2026-11-09")
            self.assertEqual(month["week_end"], "2026-12-06")
            self.assertEqual([paper["id"] for paper in month["papers"]], ["2612.00001", "2611.00002"])
            self.assertEqual(month["weeks"][-1], "2026-11-02")

    def test_reviewed_anonymous_source_is_checked_without_github_credentials(self):
        url = "https://anonymous.4open.science/r/CHARMED-532A/"
        issue = {"papers": [{"id": "2612.17860"}, {"id": "other", "code": url}]}
        with patch.dict(weekly.os.environ, {"GH_TOKEN": "test"}), patch.object(weekly, "urlopen") as fetch:
            fetch.return_value.__enter__.return_value.read.return_value = b"def run(): pass"
            weekly.verify_code_links(issue)
            fetch.assert_called_once()
            request = fetch.call_args.args[0]
            self.assertEqual(request.full_url, "https://anonymous.4open.science/api/repo/CHARMED-532A/file/medreview/pipeline.py")
            self.assertFalse(request.has_header("Authorization"))
        self.assertEqual(issue["papers"][0]["code"], url)
        self.assertNotIn("code", issue["papers"][1])
        with patch.object(weekly, "urlopen") as fetch:
            self.assertFalse(weekly.anonymous_code_available(url, "../file.py"))
            self.assertFalse(weekly.anonymous_code_available(url.replace("science", "science.invalid"), "a.py"))
            fetch.assert_not_called()
            fetch.return_value.__enter__.return_value.read.return_value = b"<html>not available</html>"
            self.assertFalse(weekly.anonymous_code_available(url, "a.py"))
            fetch.side_effect = OSError("expired")
            weekly.verify_code_links(issue)
            self.assertNotIn("code", issue["papers"][0])

    def test_code_links_require_author_evidence_and_public_implementation(self):
        self.assertIsNone(weekly.CODE_MENTION.search("Baseline https://github.com/example/other"))
        match = weekly.CODE_MENTION.search("Code is available at https://github.com/example/paper.")
        self.assertEqual(match.group(1), "https://github.com/example/paper")
        issue = {"papers": [{"id": "2612.01134"}, {"id": "2612.00002", "code": match.group(1)}]}
        with patch.object(weekly, "code_available", side_effect=[True, False]):
            weekly.verify_code_links(issue)
        self.assertEqual(issue["papers"][0]["code"], "https://github.com/llm-ml/Agent-R")
        self.assertNotIn("code", issue["papers"][1])
