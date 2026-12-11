"""Reconstruct and score the last eligible forecast for each binary event."""
from collections import Counter
from datetime import datetime
import re

ID = re.compile(r"[a-z][a-z0-9_-]{0,47}")
STAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
SCALE = 10_000


def timestamp(value):
    if not isinstance(value, str) or not STAMP.fullmatch(value):
        raise ValueError("timestamps must use YYYY-MM-DDTHH:MM:SSZ")
    datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    return value


def identifier(value):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError("expected a short lowercase identifier")
    return value


def fields(row, names):
    if not isinstance(row, dict) or set(row) != set(names.split()):
        raise ValueError(f"expected fields: {names}")


def sequence(rows, limit, label):
    if not isinstance(rows, list) or len(rows) > limit:
        raise ValueError(f"{label} must be a list of at most {limit} rows")
    return rows


def analyze(request):
    fields(request, "as_of events forecasts")
    cutoff = timestamp(request["as_of"])
    events = {}
    for row in sequence(request["events"], 1000, "events"):
        fields(row, "id closes_at outcome")
        name = identifier(row["id"])
        if name in events:
            raise ValueError("duplicate event identifier")
        closes = timestamp(row["closes_at"])
        outcome = row["outcome"]
        if outcome is not None:
            fields(outcome, "known_at value")
            timestamp(outcome["known_at"])
            if type(outcome["value"]) is not int or outcome["value"] not in (0, 1):
                raise ValueError("binary outcome must be 0 or 1")
        events[name] = (closes, outcome)
    eligible = {}
    seen = set()
    excluded = Counter()
    for row in sequence(request["forecasts"], 5000, "forecasts"):
        fields(row, "event issued_at probability_bps")
        name = identifier(row["event"])
        if name not in events:
            raise ValueError("forecast references an unknown event")
        issued = timestamp(row["issued_at"])
        key = (name, issued)
        if key in seen:
            raise ValueError("ambiguous forecasts for the same event and timestamp")
        seen.add(key)
        probability = row["probability_bps"]
        if type(probability) is not int or not 0 <= probability <= SCALE:
            raise ValueError("probability_bps must be an integer in 0..10000")
        if issued > cutoff:
            excluded["after_cutoff"] += 1
        elif issued >= events[name][0]:
            excluded["at_or_after_close"] += 1
        else:
            if name in eligible:
                excluded["superseded"] += 1
            if name not in eligible or issued > eligible[name][0]:
                eligible[name] = (issued, probability)
    receipts = []
    bins = {}
    squares = 0
    for name, (closes, outcome) in sorted(events.items()):
        receipt = {"event": name, "closes_at": closes}
        if name in eligible:
            issued, probability = eligible[name]
            receipt.update(issued_at=issued, probability_bps=probability)
        if outcome and outcome["known_at"] <= cutoff and outcome["known_at"] < closes:
            receipt.update(status="early_outcome", known_at=outcome["known_at"])
        elif name not in eligible:
            receipt["status"] = "no_eligible_forecast"
        elif closes > cutoff:
            receipt["status"] = "pending_close"
        elif outcome is None or outcome["known_at"] > cutoff:
            receipt["status"] = "pending_outcome"
        else:
            value = outcome["value"]
            error = (probability - SCALE * value) ** 2
            receipt.update(status="scored", outcome=value, known_at=outcome["known_at"],
                           squared_error_numerator=error)
            squares += error
            bin_index = min(probability // 1000, 9)
            bucket = bins.setdefault(bin_index, [0, 0, 0])
            bucket[0] += 1
            bucket[1] += probability
            bucket[2] += value
        receipts.append(receipt)
    scored = sum(bucket[0] for bucket in bins.values())
    calibration = [{"decile": index, "count": count, "probability_sum_bps": probabilities,
                    "positives": positives} for index, (count, probabilities, positives) in sorted(bins.items())]
    return {"as_of": cutoff, "events": receipts, "excluded_forecasts": dict(excluded),
            "scored_count": scored, "brier": {"numerator": squares, "denominator": scored * SCALE ** 2}
            if scored else None, "calibration": calibration}
