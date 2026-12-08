"""Rebuild the pinned Amazon Reviews 2023 cache from the official release.

Cache serialization and metadata normalization follow the data pipeline
credited in licenses/LATTE-MIT.txt.
"""

import csv
import gzip
import html
import json
import re
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen

from .colagr import SID_FILE, SPLITS, sha256


ORIGIN = "https://mcauleylab.ucsd.edu/public_datasets/data/amazon_2023"
BENCHMARK = "benchmark/5core/last_out_w_his"
METADATA = "raw/meta_categories"
CATEGORIES = {"Industrial_and_Scientific", "Musical_Instruments", "Video_Games"}
METADATA_FIELDS = ("title", "features", "categories", "description")
INTERACTION_FILES = ("id_mapping.json", "all_item_seqs.json")
SOURCE_FILES = (*INTERACTION_FILES, "metadata.sentence.json")
CHUNK_SIZE = 8 * 1024 * 1024


def stream_download(url, stream):
    offset = 0
    total = None
    while total is None or offset < total:
        request = Request(url, headers={"Range": f"bytes={offset}-{offset + CHUNK_SIZE - 1}"})
        with urlopen(request, timeout=30) as response:
            if response.status == 200 and offset == 0:
                shutil.copyfileobj(response, stream)
                return
            bounds = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)", response.headers.get("Content-Range", ""))
            if response.status != 206 or bounds is None:
                raise ValueError(f"Invalid download range from {url}")
            start, end, size = map(int, bounds.groups())
            if start != offset or not start <= end < size or total not in (None, size):
                raise ValueError(f"Inconsistent download range from {url}")
            total = size
            shutil.copyfileobj(response, stream)
            offset = stream.tell()
            if offset != end + 1:
                raise ValueError(f"Incomplete download range from {url}")


def fetch(relative_path, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_file() and destination.stat().st_size:
        return
    print(f"Downloading {relative_path}", file=sys.stderr, flush=True)
    with TemporaryDirectory(prefix=".download-", dir=destination.parent) as temp:
        staged = Path(temp) / destination.name
        with staged.open("wb") as stream:
            stream_download(f"{ORIGIN}/{relative_path}", stream)
        with staged.open("rb") as stream:
            if stream.read(2) != b"\x1f\x8b":
                raise ValueError(f"Expected gzip from official source: {relative_path}")
        staged.replace(destination)


def build_interactions(paths):
    # Preserve the published row order and cache serialization for hash parity.
    mapping = {
        "user2id": {"[PAD]": 0}, "item2id": {"[PAD]": 0},
        "id2user": ["[PAD]"], "id2item": ["[PAD]"],
    }
    sequences = {}
    users, items = mapping["user2id"], mapping["item2id"]
    for path in paths:
        with gzip.open(path, "rt", encoding="utf-8-sig", newline="") as stream:
            rows = csv.DictReader(stream)
            if not {"user_id", "parent_asin", "history"} <= set(rows.fieldnames or ()):
                raise ValueError(f"Missing required columns in {path}")
            for row in rows:
                if not row["history"]:
                    continue
                user, target = row["user_id"], row["parent_asin"]
                if user not in users:
                    users[user] = len(users)
                    mapping["id2user"].append(user)
                history = row["history"].split(" ")
                for item in (target, *history):
                    if item not in items:
                        items[item] = len(items)
                        mapping["id2item"].append(item)
                if len(history) + 1 > len(sequences.get(user, ())):
                    sequences[user] = [*history, target]
    return mapping, sequences


def clean_text(value):
    text = ", ".join(map(str, value)) if isinstance(value, list) else value
    text = re.sub(r"<[^>]+>", "", html.unescape(text).strip())
    text = re.sub(r"[\n\t]", " ", text)
    text = re.sub(r" +", " ", text)
    return re.sub(r"[^\x00-\x7f]", " ", text)


def metadata_feature(value):
    if isinstance(value, float):
        return f"{value}. "
    if isinstance(value, list) and value:
        return ", ".join(map(clean_text, value)) + ". "
    return clean_text(value) + " "


def build_metadata(path, items):
    metadata = {}
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            item = row["parent_asin"]
            if item in items:
                metadata[item] = "".join(metadata_feature(row[field]) for field in METADATA_FIELDS)
    return metadata


def download(config, cache_root, sid_file=None):
    recipe = config["source"]
    category, expected = recipe["category"], recipe["sha256"]
    if category not in CATEGORIES or set(expected) != {*SOURCE_FILES, SID_FILE}:
        raise ValueError("Download requires a supported Amazon Reviews 2023 configuration")
    if sid_file is not None and sha256(sid_file) != expected[SID_FILE]:
        raise ValueError(f"Unexpected SID SHA-256 for {category}: {sid_file}")

    cache = Path(cache_root) / category
    processed = cache / "processed"
    missing = []
    for name in SOURCE_FILES:
        path = processed / name
        if not path.exists():
            missing.append(name)
        elif sha256(path) != expected[name]:
            raise ValueError(f"Existing cache hash differs from the configuration: {path}")
    cached_sid = processed / SID_FILE
    if cached_sid.exists() and sha256(cached_sid) != expected[SID_FILE]:
        raise ValueError(f"Existing SID hash differs from the configuration: {cached_sid}")
    if missing or (sid_file is not None and not cached_sid.exists()):
        cache.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=".build-", dir=cache) as temp:
            stage = Path(temp)
            if missing:
                interactions = [f"{BENCHMARK}/{category}.{split}.csv.gz" for split in SPLITS]
                metadata_path = f"{METADATA}/meta_{category}.jsonl.gz"
                raw = cache / "downloads"
                for path in (*interactions, metadata_path):
                    fetch(path, raw / path)
                mapping, sequences = build_interactions(raw / path for path in interactions)
                metadata = build_metadata(raw / metadata_path, mapping["item2id"])
                for name, value in zip(SOURCE_FILES, (mapping, sequences, metadata)):
                    (stage / name).write_text(json.dumps(value), encoding="utf-8")
                    if sha256(stage / name) != expected[name]:
                        raise ValueError(f"Rebuilt {category} cache did not match the pinned hash: {name}")
            if sid_file is not None and not cached_sid.exists():
                shutil.copyfile(sid_file, stage / SID_FILE)
                if sha256(stage / SID_FILE) != expected[SID_FILE]:
                    raise ValueError(f"SID changed while copying: {sid_file}")
            processed.mkdir(exist_ok=True)
            for path in stage.iterdir():
                path.replace(processed / path.name)

    return {
        "dataset": config["id"],
        "cache_root": str(cache_root),
        "verified_files": list(SOURCE_FILES),
        "sid_ready": cached_sid.is_file(),
    }
