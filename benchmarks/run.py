"""Compare as-of eligibility with a retrospective last-forecast baseline."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from engine import analyze

# Explicit expected selections for each fixture under the documented cutoff policy.
ORACLE = {"delivery": {"delivered": (8000, 1)},
          "release-review": {"tests_green": (7500, 1)},
          "retrospective": {"cutover": (6000, 0)}}


def evaluate():
    total = audit_correct = naive_correct = 0
    scores_correct = 0
    for stem, expected in ORACLE.items():
        data = json.loads((ROOT / f"examples/{stem}.json").read_text())
        result = analyze(data)
        actual = {e["event"]: (e["probability_bps"], e["outcome"]) for e in result["events"]
                  if e["status"] == "scored"}
        naive = {}
        for row in sorted(data["forecasts"], key=lambda item: item["issued_at"]):
            naive[row["event"]] = row["probability_bps"]
        for event in data["events"]:
            name = event["id"]
            label = expected.get(name)
            baseline = ((naive[name], event["outcome"]["value"])
                        if name in naive and event["outcome"] else None)
            audit_correct += actual.get(name) == label
            naive_correct += baseline == label
            total += 1
        scores_correct += result["brier"] == {
            "numerator": sum((p - 10000 * y) ** 2 for p, y in expected.values()),
            "denominator": len(expected) * 100000000}
    return {"events": total, "correct_event_selections": audit_correct,
            "retrospective_baseline_correct": naive_correct, "exact_batch_scores": scores_correct}


if __name__ == "__main__":
    result = evaluate()
    print(json.dumps(result, sort_keys=True))
    sys.exit(0 if result["correct_event_selections"] == result["events"]
             and result["exact_batch_scores"] == len(ORACLE) else 1)
