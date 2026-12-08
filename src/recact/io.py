"""Shared JSONL readers for catalogue, requests, labels and rankings."""

import json
from pathlib import Path


def jsonl(path: Path):
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            try:
                row = json.loads(line)
                if not isinstance(row, dict):
                    raise ValueError("expected an object")
            except ValueError as exc:
                raise ValueError(f"{path}:{line_number}: {exc}") from exc
            yield row


def index(rows, field):
    result = {}
    for row in rows:
        key = row.get(field)
        if not isinstance(key, str) or not key or key in result:
            raise ValueError(f"Missing, invalid or duplicate {field}: {key!r}")
        result[key] = row
    if not result:
        raise ValueError(f"No records for {field}")
    return result
