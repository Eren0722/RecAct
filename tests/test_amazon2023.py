import gzip
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from io import BytesIO
from unittest.mock import patch

from recact.data import amazon2023
from recact.data.colagr import SID_FILE


class AmazonDownloadTests(unittest.TestCase):
    def test_stream_download_requests_and_validates_contiguous_ranges(self):
        requests = []

        def ranged_response(request, timeout):
            requested = request.get_header("Range")
            requests.append(requested)
            if requested == "bytes=0-3":
                response = BytesIO(b"abcd")
                response.headers = {"Content-Range": "bytes 0-3/6"}
            else:
                response = BytesIO(b"ef")
                response.headers = {"Content-Range": "bytes 4-5/6"}
            response.status = 206
            return response

        with (
            patch.object(amazon2023, "CHUNK_SIZE", 4),
            patch.object(amazon2023, "urlopen", side_effect=ranged_response),
        ):
            target = BytesIO()
            amazon2023.stream_download("https://example.test/data", target)
        self.assertEqual(requests, ["bytes=0-3", "bytes=4-7"])
        self.assertEqual(target.getvalue(), b"abcdef")

    def test_build_cache_then_install_matching_sid_without_downloading_again(self):
        source = {
            "train": "u,B,A\n",
            "valid": "u,C,A B\n",
            "test": "u,D,A B C\n",
        }
        expected_content = {
            "id_mapping.json": {
                "user2id": {"[PAD]": 0, "u": 1},
                "item2id": {"[PAD]": 0, "B": 1, "A": 2, "C": 3, "D": 4},
                "id2user": ["[PAD]", "u"],
                "id2item": ["[PAD]", "B", "A", "C", "D"],
            },
            "all_item_seqs.json": {"u": ["A", "B", "C", "D"]},
            "metadata.sentence.json": {
                item: f"{item} & add-on Durable. Games.  " for item in "ABCD"
            },
            SID_FILE: {item: [0, 0, n] for n, item in enumerate("ABCD")},
        }
        hashes = {
            name: hashlib.sha256(json.dumps(value).encode("utf-8")).hexdigest()
            for name, value in expected_content.items()
        }
        config = {
            "id": "amazon2023_video_games",
            "source": {"category": "Video_Games", "sha256": hashes},
        }

        def fake_fetch(relative_path, destination):
            destination.parent.mkdir(parents=True, exist_ok=True)
            if relative_path.endswith(".csv.gz"):
                split = destination.name.split(".")[1]
                content = "user_id,parent_asin,history\n" + source[split]
            else:
                content = "".join(json.dumps({
                    "parent_asin": item, "title": f"<b>{item}</b> &amp; add-on",
                    "features": ["Durable"], "categories": ["Games"], "description": [],
                }) + "\n" for item in "ABCD")
            with gzip.open(destination, "wt", encoding="utf-8") as stream:
                stream.write(content)

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            processed = root / "Video_Games" / "processed"
            with patch.object(amazon2023, "fetch", side_effect=fake_fetch) as fetch:
                self.assertFalse(amazon2023.download(config, root)["sid_ready"])
                self.assertEqual(fetch.call_count, 4)
                self.assertEqual(
                    set(path.name for path in processed.iterdir()), set(amazon2023.SOURCE_FILES)
                )
                sid = root / "sid.json"
                sid.write_text("{}", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "Unexpected SID SHA-256"):
                    amazon2023.download(config, root, sid)
                self.assertFalse((processed / SID_FILE).exists())
                sid.write_text(json.dumps(expected_content[SID_FILE]), encoding="utf-8")
                self.assertTrue(amazon2023.download(config, root, sid)["sid_ready"])
                self.assertEqual(fetch.call_count, 4)
                self.assertEqual(amazon2023.sha256(processed / SID_FILE), hashes[SID_FILE])
