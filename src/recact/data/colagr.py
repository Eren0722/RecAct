"""Export the frozen CoLaGR Amazon cache without reassigning IDs or splits."""

import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory


SID_FILE = "sentence-t5-base_rqkmeans_3x256_psid.sem_ids"
CACHE_FILES = ("id_mapping.json", "all_item_seqs.json", "metadata.sentence.json", SID_FILE)
SPLITS = ("train", "valid", "test")


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_row(stream, row):
    stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")


def read_cache(source, expected_hashes):
    if set(expected_hashes) != set(CACHE_FILES):
        raise ValueError("The CoLaGR config must pin all four cache files")
    cache = {}
    for filename in CACHE_FILES:
        # Hash the same bytes that will be parsed.
        contents = (source / filename).read_bytes()
        if hashlib.sha256(contents).hexdigest() != expected_hashes[filename]:
            raise ValueError(f"Unexpected CoLaGR cache SHA-256 for {filename}")
        cache[filename] = json.loads(contents)
    return tuple(cache[name] for name in CACHE_FILES)


def ordered_tokens(mapping, field):
    tokens = mapping[f"id2{field}"]
    if not tokens or tokens[0] != "[PAD]" or any(
        not isinstance(token, str) or not token for token in tokens
    ):
        raise ValueError(f"Invalid source {field} mapping")
    expected = {token: index for index, token in enumerate(tokens)}
    if len(expected) != len(tokens) or mapping[f"{field}2id"] != expected:
        raise ValueError(f"Non-bijective source {field} mapping")
    return tokens[1:]


def write_catalog(path, items, metadata, sids):
    if set(items) != set(metadata) or set(items) != set(sids):
        raise ValueError("Metadata, SIDs and original item mapping cover different catalogues")
    seen_sids = set()
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        for original_id, item in enumerate(items, start=1):
            sid = sids[item]
            if not isinstance(sid, list) or len(sid) != 3 or any(
                type(code) is not int or not 0 <= code < 256 for code in sid
            ):
                raise ValueError("Expected three codes in the original 256-entry codebooks")
            address = tuple(sid)
            if address in seen_sids or not isinstance(metadata[item], str):
                raise ValueError("SID collision or invalid item metadata")
            seen_sids.add(address)
            write_row(stream, {
                "item_id": item,
                "original_item_id": original_id,
                "sid": sid,
                "metadata_text": metadata[item],
            })


def write_split(path, split, sequences, user_to_id, max_history):
    path.mkdir()
    count = 0
    with (
        (path / "requests.jsonl").open("w", encoding="utf-8", newline="\n") as requests,
        (path / "labels.jsonl").open("w", encoding="utf-8", newline="\n") as labels,
    ):
        for user, sequence in sequences.items():
            if split == "train":
                positions = range(1, len(sequence) - 2)
            else:
                positions = (len(sequence) - (2 if split == "valid" else 1),)
            for position in positions:
                request_id = f"{split}:{count}"
                write_row(requests, {
                    "request_id": request_id,
                    "user_id": user,
                    "original_user_id": user_to_id[user],
                    "history": sequence[max(0, position - max_history):position],
                })
                write_row(labels, {
                    "request_id": request_id,
                    "target_item_id": sequence[position],
                })
                count += 1
    return count


def prepare(config, cache_root, destination):
    recipe = config["source"]
    expected = recipe["sha256"]
    category = recipe["category"]
    source = Path(cache_root) / category / "processed"
    destination = Path(destination)
    if destination.exists():
        raise FileExistsError(f"Dataset output already exists: {destination}")
    max_history = config["max_history"]
    if type(max_history) is not int or max_history <= 0:
        raise ValueError("max_history must be a positive integer")
    mapping, sequences, metadata, sids = read_cache(source, expected)
    items = ordered_tokens(mapping, "item")
    users = ordered_tokens(mapping, "user")
    if set(sequences) != set(users):
        raise ValueError("Cached sequences do not cover the original user mapping")
    catalog = set(items)
    for sequence in sequences.values():
        if not isinstance(sequence, list) or len(sequence) < 5 or any(
            not isinstance(item, str) or item not in catalog for item in sequence
        ):
            raise ValueError("Invalid cached 5-core sequence")

    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".prepare-", dir=destination.parent) as temp:
        staging = Path(temp) / "dataset"
        staging.mkdir()
        write_catalog(staging / "items.jsonl", items, metadata, sids)
        counts = {
            "users": len(users),
            "items": len(items),
            "events": sum(map(len, sequences.values())),
            **{
                split: write_split(staging / split, split, sequences, mapping["user2id"], max_history)
                for split in SPLITS
            },
        }
        if counts != config["counts"]:
            raise ValueError(f"Unexpected CoLaGR benchmark counts: {counts}")
        manifest = {
            "dataset": config["id"],
            "category": category,
            "protocol": config["protocol"],
            "max_history": max_history,
            "counts": counts,
            "source_sha256": expected,
            "output_sha256": {
                path.relative_to(staging).as_posix(): sha256(path)
                for path in sorted(staging.rglob("*.jsonl"))
            },
        }
        (staging / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
        staging.rename(destination)
    return manifest
