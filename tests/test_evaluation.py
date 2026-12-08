import math
import unittest
from pathlib import Path

from recact.cli import evaluate_config
from recact.evaluation import evaluate, validate_rank


class ProtocolTests(unittest.TestCase):
    def test_paired_evaluation(self):
        report = evaluate_config(Path(__file__).resolve().parents[1], "configs/experiment/smoke.yaml")
        self.assertEqual(report["baseline"], "fixed")
        self.assertEqual(report["metrics"]["fixed"]["recall@1"], 0.5)
        self.assertTrue(math.isclose(report["metrics"]["fixed"]["ndcg@3"], (1 + 1 / math.log2(3)) / 2))
        self.assertEqual(report["paired"]["adaptive"]["@1"], {
            "ndcg_delta": 0.0, "lost_hits": 1, "new_hits": 1,
        })

    def test_invalid_ranks(self):
        for ranking in (["x"], ["a", "a"], "a"):
            with self.subTest(ranking=ranking), self.assertRaises(ValueError):
                validate_rank(ranking, {"a"})

    def test_missing_requests_fail(self):
        with self.assertRaisesRegex(ValueError, "cover the same request IDs"):
            evaluate({"a"}, {"r1": {"user_id": "u", "history": []}},
                     {"r1": {"target_item_id": "a"}}, {"fixed": {}}, [1])
