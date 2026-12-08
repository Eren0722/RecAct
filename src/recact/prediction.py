"""Write ranked outputs from request-only data."""

from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory

from .data.colagr import write_row
from .data.prepared import prepared_paths
from .io import index, jsonl


def predict_t5_sid(root, dataset_name, dataset, experiment, config, assets, device, output, limit):
    if config["model"] != "T5-SID" or dataset_name != config["dataset"]:
        raise ValueError("T5-SID must use its matching frozen catalogue and checkpoint")
    if limit is not None and limit <= 0:
        raise ValueError("limit must be a positive number of requests")
    if output.exists():
        raise FileExistsError(f"Ranking output already exists: {output}")
    split = experiment["split"]
    items, requests = prepared_paths(
        root, dataset_name, dataset, experiment["protocol"], split, with_labels=False
    )
    try:
        from .model.sequential_recommender.t5_sid import T5SID
    except ModuleNotFoundError as exc:
        raise ValueError("Use an environment with PyTorch and Transformers or install .[t5-sid]") from exc

    model = T5SID(config, assets, index(jsonl(items), "item_id"), device)
    expected = dataset["counts"][split] if limit is None else min(limit, dataset["counts"][split])
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".predict-", dir=output.parent) as temp:
        staged = Path(temp) / "rankings.jsonl"
        count = 0
        with staged.open("x", encoding="utf-8", newline="\n") as stream:
            for count, request in enumerate(islice(jsonl(requests), limit), start=1):
                if request["request_id"] != f"{split}:{count - 1}":
                    raise ValueError("Unexpected order of the prepared request rows")
                write_row(stream, model.recommend(request))
        if count != expected:
            raise ValueError(f"Unexpected number of processed requests: {count}")
        output.hardlink_to(staged)
    return {"model": "T5-SID", "dataset": dataset_name, "split": split, "n": count,
            "output": str(output), "complete_split": count == dataset["counts"][split]}
