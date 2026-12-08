"""Prepare datasets, generate predictions, or run paired offline evaluation."""

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

from .data.amazon2023 import download
from .data.colagr import prepare
from .data.prepared import prepared_paths
from .evaluation import evaluate
from .io import index, jsonl


DEFAULT_CACHE = Path("data/_downloads/AmazonReviews2023")


def read_config(path):
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError(f"Expected YAML mapping: {path}")
    return config


def dataset_config(root, name):
    if not isinstance(name, str) or re.fullmatch(r"[a-z0-9_]+", name) is None:
        raise ValueError("dataset must name a config under configs/dataset")
    return read_config(root / "configs" / "dataset" / f"{name}.yaml")


def evaluate_config(root, config_path):
    config = read_config(root / config_path)
    name = config["dataset"]
    dataset = dataset_config(root, name)
    base = root / dataset["root"]
    items_path = base / dataset["items"]
    split = config.get("split")
    if "source" in dataset:
        items_path, requests_path, labels_path = prepared_paths(
            root, name, dataset, config["protocol"], split, with_labels=True
        )
    else:
        if split is not None:
            raise ValueError("This legacy or synthetic dataset already defines a fixed cohort")
        requests_path = base / dataset["requests"]
        labels_path = base / dataset["labels"]
    cutoffs = config["cutoffs"]
    if not isinstance(cutoffs, list) or not cutoffs or any(
        type(k) is not int or k <= 0 for k in cutoffs
    ) or len(set(cutoffs)) != len(cutoffs):
        raise ValueError("cutoffs must be distinct positive integers")
    entries = config["predictions"]
    if not isinstance(entries, dict) or not entries:
        raise ValueError("predictions must name at least one ranking file")
    requests = index(jsonl(requests_path), "request_id")
    if split is not None and (
        len(requests) != dataset["counts"][split] or
        any(key != f"{split}:{row}" for row, key in enumerate(requests))
    ):
        raise ValueError("Request rows do not match the configured full split")
    result = evaluate(
        index(jsonl(items_path), "item_id"),
        requests,
        index(jsonl(labels_path), "request_id"),
        {name: index(jsonl(root / path), "request_id") for name, path in entries.items()},
        cutoffs,
    )
    report = {"dataset": name, "protocol": config["protocol"], **result}
    if split is not None:
        report["split"] = split
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    evaluation = commands.add_parser("evaluate", help="evaluate paired ranking files")
    evaluation.add_argument("--root", type=Path, default=Path.cwd())
    evaluation.add_argument("--config", type=Path, default=Path("configs/experiment/smoke.yaml"))
    preparation = commands.add_parser("prepare", help="prepare a pinned CoLaGR data cache")
    preparation.add_argument("dataset")
    preparation.add_argument("--cache-root", type=Path)
    preparation.add_argument("--root", type=Path, default=Path.cwd())
    download_parser = commands.add_parser("download", help="download and rebuild the official Amazon data cache")
    download_parser.add_argument("dataset")
    download_parser.add_argument("--cache-root", type=Path)
    download_parser.add_argument("--sid-file", type=Path, help="copy an existing matching SID file into the cache")
    download_parser.add_argument("--root", type=Path, default=Path.cwd())
    prediction = commands.add_parser("predict", help="generate rankings with the frozen T5-SID baseline")
    prediction.add_argument("--root", type=Path, default=Path.cwd())
    prediction.add_argument("--config", type=Path,
                            default=Path("configs/experiment/t5_sid_video_games.yaml"))
    prediction.add_argument("--asset-root", type=Path, required=True)
    prediction.add_argument("--device", default="cpu")
    prediction.add_argument("--output", type=Path, required=True)
    prediction.add_argument("--limit", type=int)
    if argv is None:
        argv = sys.argv[1:]
    # Keep the original no-command form valid.
    if not argv or argv[0] in {"--config", "--root"}:
        argv = ["evaluate", *argv]
    args = parser.parse_args(argv)
    try:
        if args.command == "prepare":
            dataset = dataset_config(args.root, args.dataset)
            if "source" not in dataset:
                raise ValueError("Preparation requires a registered CoLaGR benchmark")
            result = prepare(dataset, args.cache_root or args.root / DEFAULT_CACHE, args.root / dataset["root"])
        elif args.command == "download":
            dataset = dataset_config(args.root, args.dataset)
            if "source" not in dataset:
                raise ValueError("Download requires a registered Amazon Reviews 2023 benchmark")
            result = download(dataset, args.cache_root or args.root / DEFAULT_CACHE, args.sid_file)
        elif args.command == "predict":
            from .prediction import predict_t5_sid

            experiment = read_config(args.root / args.config)
            if experiment.get("model") != "T5-SID":
                raise ValueError("Unknown prediction model")
            model = read_config(args.root / "configs/model/T5-SID.yaml")
            name = experiment["dataset"]
            result = predict_t5_sid(
                args.root, name, dataset_config(args.root, name), experiment, model,
                args.asset_root, args.device, args.root / args.output, args.limit,
            )
        else:
            result = evaluate_config(args.root, args.config)
    except (OSError, EOFError, KeyError, ValueError, yaml.YAMLError) as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
