"""Verify prepared catalogue and request files before model or evaluator use."""

import json

from .colagr import SPLITS, sha256


def prepared_paths(root, name, dataset, protocol, split, *, with_labels):
    if split not in SPLITS or protocol != dataset["protocol"]:
        raise ValueError("Use a registered split and its dataset protocol")
    base = root / dataset["root"]
    manifest = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
    frozen_fields = ("protocol", "counts", "max_history")
    if manifest["dataset"] != name or manifest["source_sha256"] != dataset["source"]["sha256"] or any(
        manifest[field] != dataset[field] for field in frozen_fields
    ):
        raise ValueError("Prepared dataset manifest does not match the dataset config")
    paths = [base / dataset["items"], base / split / "requests.jsonl"]
    if with_labels:
        paths.append(base / split / "labels.jsonl")
    for path in paths:
        name_in_manifest = path.relative_to(base).as_posix()
        if sha256(path) != manifest["output_sha256"][name_in_manifest]:
            raise ValueError(f"Prepared data does not match its manifest: {path}")
    return paths
