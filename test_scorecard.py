import tempfile
import unittest
from pathlib import Path

from scorecard import load, score


class ScoreTests(unittest.TestCase):
    def test_distinguishes_types_and_reports_key_errors(self):
        self.assertEqual(
            score({"active": True, "id": 2}, {"active": 1, "extra": None}),
            {"missing": ["id"], "unexpected": ["extra"],
             "mismatched": ["active"], "exact_match": False},
        )

    def test_nested_object_order_is_irrelevant(self):
        self.assertTrue(score({"a": {"x": 1, "y": 2}},
                              {"a": {"y": 2, "x": 1}})["exact_match"])

    def test_rejects_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "record.json"
            path.write_text('{"a":1,"a":2}', encoding="utf-8")
            with self.assertRaises(ValueError):
                load(path)
