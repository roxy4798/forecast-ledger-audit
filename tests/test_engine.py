import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from engine import analyze


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "examples/release-review.json").read_text())

    def test_snapshot(self):
        result = analyze(self.data)
        self.assertEqual(result["brier"], {"numerator": 6250000, "denominator": 100000000})
        self.assertEqual(result["excluded_forecasts"], {"superseded": 1})
        self.assertEqual([e["status"] for e in result["events"]], ["pending_outcome", "pending_close", "scored"])
        self.assertEqual(result["calibration"], [{"decile": 7, "count": 1,
                                                "probability_sum_bps": 7500, "positives": 1}])

    def test_endpoint(self):
        self.data["forecasts"][1]["probability_bps"] = 10000
        self.assertEqual(analyze(self.data)["calibration"][0]["decile"], 9)

    def test_empty(self):
        self.data["forecasts"] = []
        result = analyze(self.data)
        self.assertIsNone(result["brier"])
        self.assertFalse(result["calibration"])

    def test_forecast_order_independence(self):
        expected = analyze(self.data)
        self.data["forecasts"].reverse()
        self.assertEqual(expected, analyze(self.data))

    def test_ambiguous_revision(self):
        self.data["forecasts"].append(self.data["forecasts"][0])
        with self.assertRaises(ValueError):
            analyze(self.data)

    def test_future_early_outcome(self):
        self.data["events"][2]["outcome"] = {"known_at":"2026-04-10T12:00:00Z", "value":1}
        before = analyze(self.data)
        self.assertEqual(before["events"][1]["status"], "pending_close")
        self.data["as_of"] = "2026-04-10T12:00:00Z"
        self.assertEqual(analyze(self.data)["events"][1]["status"], "early_outcome")

    def test_invalid_probability_date_and_outcome(self):
        for row, key, value in [(self.data["forecasts"][0], "probability_bps", True),
                                (self.data["events"][0], "closes_at", "2026-02-30T12:00:00Z"),
                                (self.data["events"][0]["outcome"], "value", 2)]:
            old = row[key]
            row[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                analyze(self.data)
            row[key] = old
