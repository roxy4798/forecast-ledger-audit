"""Read one bounded JSON request and emit a reproducible analysis receipt."""
import argparse
import hashlib
import json
from pathlib import Path
import stat
import sys

from engine import analyze


def distinct(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate object key")
        result[key] = value
    return result


def invalid_constant(_):
    raise ValueError("non-finite number")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    args = parser.parse_args()
    try:
        if not stat.S_ISREG(args.request.stat().st_mode):
            raise ValueError("request must be a regular file")
        with args.request.open("rb") as stream:
            raw = stream.read(1_048_577)
        if len(raw) > 1_048_576:
            raise ValueError("request exceeds 1 MiB")
        request = json.loads(raw.decode("utf-8"), object_pairs_hook=distinct,
                             parse_constant=invalid_constant)
        result = analyze(request)
        result["input_sha256"] = hashlib.sha256(raw).hexdigest()
        print(json.dumps(result, sort_keys=True, allow_nan=False))
    except (ValueError, OSError, RecursionError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
