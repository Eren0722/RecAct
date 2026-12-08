"""Paired evaluation for one next-item target per request."""

import math
from statistics import mean


def validate_rank(ranking, catalog):
    if not isinstance(ranking, list) or any(
        not isinstance(item, str) or item not in catalog for item in ranking
    ):
        raise ValueError("Ranked items must be catalogue IDs")
    if len(set(ranking)) != len(ranking):
        raise ValueError("Duplicate ranked items")


def evaluate(catalog, requests, labels, conditions, cutoffs):
    if set(labels) != set(requests):
        raise ValueError("Evaluator labels and requests must match exactly")
    for request in requests.values():
        if set(request) & {"target", "target_item_id", "label"}:
            raise ValueError("Target fields must stay in the evaluator file")
        user = request.get("user_id")
        history = request.get("history")
        if not isinstance(user, str) or not user or not isinstance(history, list):
            raise ValueError("Requests require user_id and ordered history")
        if any(not isinstance(item, str) or item not in catalog for item in history):
            raise ValueError("History contains an unknown catalogue ID")
    targets = {key: label.get("target_item_id") for key, label in labels.items()}
    if any(not isinstance(item, str) or item not in catalog for item in targets.values()):
        raise ValueError("Evaluator labels contain an unknown catalogue ID")

    metrics, per_request = {}, {}
    for name, predictions in conditions.items():
        if set(predictions) != set(requests):
            raise ValueError(f"{name}: predictions must cover the same request IDs")
        ranks = {}
        for key in requests:
            ordering = predictions[key].get("items")
            validate_rank(ordering, catalog)
            ranks[key] = ordering.index(targets[key]) + 1 if targets[key] in ordering else None
        per_request[name] = ranks
        metrics[name] = {"n": len(ranks)}
        for k in cutoffs:
            metrics[name][f"recall@{k}"] = mean(
                rank is not None and rank <= k for rank in ranks.values()
            )
            metrics[name][f"ndcg@{k}"] = mean(
                1 / math.log2(rank + 1) if rank is not None and rank <= k else 0
                for rank in ranks.values()
            )

    baseline = next(iter(conditions))
    deltas = {}
    for name, ranks in per_request.items():
        if name == baseline:
            continue
        base_ranks = per_request[baseline]
        deltas[name] = {}
        for k in cutoffs:
            base_hits = {key for key, rank in base_ranks.items() if rank is not None and rank <= k}
            hits = {key for key, rank in ranks.items() if rank is not None and rank <= k}
            deltas[name][f"@{k}"] = {
                "ndcg_delta": metrics[name][f"ndcg@{k}"] - metrics[baseline][f"ndcg@{k}"],
                "lost_hits": len(base_hits - hits),
                "new_hits": len(hits - base_hits),
            }
    return {"baseline": baseline, "metrics": metrics, "paired": deltas}
