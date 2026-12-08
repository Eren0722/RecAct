import json
import tempfile
import unittest
from pathlib import Path

from recact.cli import evaluate_config
from recact.data.colagr import SID_FILE, prepare, sha256
from recact.data.prepared import prepared_paths
from recact.io import jsonl


class CoLaGRDataTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "example" / "processed"
        self.source.mkdir(parents=True)
        self.destination = self.root / "build"
        items = ["[PAD]", "c", "a", "b", "d", "e"]
        users = ["[PAD]", "u"]
        assets = {
            "id_mapping.json": {
                "id2user": users, "user2id": dict(zip(users, range(len(users)))),
                "id2item": items, "item2id": dict(zip(items, range(len(items)))),
            },
            "all_item_seqs.json": {"u": ["a", "b", "c", "d", "e"]},
            "metadata.sentence.json": {item: "item " + item for item in items[1:]},
            SID_FILE: {item: [0, 0, index] for index, item in enumerate(items[1:])},
        }
        for name, value in assets.items():
            (self.source / name).write_text(json.dumps(value), encoding="utf-8")
        self.config = {
            "id": "sample", "max_history": 2, "protocol": "test", "root": "build",
            "items": "items.jsonl",
            "source": {
                "category": "example",
                "sha256": {name: sha256(self.source / name) for name in assets},
            },
            "counts": {"users": 1, "items": 5, "events": 5, "train": 2, "valid": 1, "test": 1},
        }

    def test_prepare_preserves_mapping_and_leave_last_two_out(self):
        manifest = prepare(self.config, self.root, self.destination)
        catalogue = list(jsonl(self.destination / "items.jsonl"))
        self.assertEqual([(row["original_item_id"], row["item_id"]) for row in catalogue],
                         list(enumerate(["c", "a", "b", "d", "e"], start=1)))
        for split, expected in {
            "train": [(["a"], "b"), (["a", "b"], "c")],
            "valid": [(["b", "c"], "d")],
            "test": [(["c", "d"], "e")],
        }.items():
            requests = list(jsonl(self.destination / split / "requests.jsonl"))
            labels = list(jsonl(self.destination / split / "labels.jsonl"))
            self.assertEqual(len(requests), len(labels))
            self.assertEqual(len(requests), len(expected))
            for index, (request, label, (history, target)) in enumerate(zip(requests, labels, expected)):
                self.assertEqual(request, {
                    "request_id": f"{split}:{index}", "user_id": "u",
                    "original_user_id": 1, "history": history,
                })
                self.assertEqual(label, {"request_id": f"{split}:{index}", "target_item_id": target})
        self.assertEqual(manifest["counts"], self.config["counts"])
        self.assertEqual(len(manifest["output_sha256"]), 7)
        with self.assertRaises(FileExistsError):
            prepare(self.config, self.root, self.destination)

    def test_modified_input_does_not_publish_a_dataset(self):
        (self.source / "all_item_seqs.json").write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            prepare(self.config, self.root, self.destination)
        self.assertFalse(self.destination.exists())

    def test_wrong_expected_count_does_not_publish_a_dataset(self):
        self.config["counts"]["test"] = 2
        with self.assertRaisesRegex(ValueError, "benchmark counts"):
            prepare(self.config, self.root, self.destination)
        self.assertFalse(self.destination.exists())

    def test_evaluator_checks_selected_split_and_data_bytes(self):
        prepare(self.config, self.root, self.destination)
        registry = self.root / "configs" / "dataset"
        registry.mkdir(parents=True)
        (registry / "sample.yaml").write_text(json.dumps(self.config), encoding="utf-8")
        experiment = self.root / "experiment.yaml"
        experiment.write_text(json.dumps({
            "dataset": "sample", "protocol": "test", "split": "valid",
            "cutoffs": [1], "predictions": {"model": "ranking.jsonl"},
        }), encoding="utf-8")
        (self.root / "ranking.jsonl").write_text(
            '{"request_id":"valid:0","items":["d","e"]}\n', encoding="utf-8"
        )
        self.assertEqual(evaluate_config(self.root, experiment)["metrics"]["model"]["ndcg@1"], 1)
        labels = self.destination / "valid" / "labels.jsonl"
        labels.write_text('{"request_id":"valid:0","target_item_id":"e"}\n', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Prepared data does not match"):
            evaluate_config(self.root, experiment)

    def test_prediction_paths_do_not_need_a_label_file(self):
        prepare(self.config, self.root, self.destination)
        (self.destination / "valid" / "labels.jsonl").unlink()
        self.assertEqual(prepared_paths(self.root, "sample", self.config, "test", "valid",
                                        with_labels=False), [
            self.destination / "items.jsonl", self.destination / "valid" / "requests.jsonl",
        ])
