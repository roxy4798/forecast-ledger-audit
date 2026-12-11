import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def invoke(path):
    return subprocess.run([sys.executable, str(ROOT / "scripts/run.py"), str(path)],
                          capture_output=True, check=False)


class CliTests(unittest.TestCase):
    def test_examples_are_reproducible_and_traceable(self):
        examples = sorted((ROOT / "examples").glob("*.json"))
        self.assertGreaterEqual(len(examples), 3)
        for path in examples:
            with self.subTest(path=path.name):
                first = invoke(path)
                self.assertEqual(first.returncode, 0, first.stderr)
                self.assertEqual(first.stdout, invoke(path).stdout)
                receipt = json.loads(first.stdout)
                self.assertEqual(receipt["input_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())

    def test_malformed_and_oversized_requests(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "request.json"
            for body in (b'{"x":1,"x":2}', b'{"x":NaN}', b'\xff', b'[' * 5000,
                         b'{}', b'0' * 1_048_577):
                with self.subTest(prefix=repr(body[:12])):
                    path.write_bytes(body)
                    result = invoke(path)
                    self.assertEqual(result.returncode, 2)
                    self.assertFalse(result.stdout)
                    self.assertTrue(json.loads(result.stderr)["error"])
