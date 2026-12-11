"""Replay the public examples against both Draft 2020-12 schemas."""
import json
from pathlib import Path
import subprocess
import sys

from jsonschema import Draft202012Validator


def main():
    root = Path(__file__).resolve().parents[1]
    checks = []
    for name in ("input", "output"):
        schema = json.loads((root / "schemas" / (name + ".json")).read_bytes())
        Draft202012Validator.check_schema(schema)
        checks.append(Draft202012Validator(schema))
    examples = sorted((root / "examples").glob("*.json"))
    if len(examples) < 3:
        raise ValueError("expected at least three published examples")
    for path in examples:
        checks[0].validate(json.loads(path.read_bytes()))
        raw = subprocess.check_output([sys.executable, root / "scripts/run.py", path])
        checks[1].validate(json.loads(raw))
        print(path.name, "OK")


if __name__ == "__main__":
    main()
