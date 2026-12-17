import subprocess
import sys
import tempfile
from pathlib import Path
import unittest


def cli(*args, text=None):
    return subprocess.run(
        [sys.executable, "main.py", *args], input=text, capture_output=True, text=True
    )


class CommandTests(unittest.TestCase):
    def test_sample(self):
        result = cli("sample.txt")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Begin report of sample.txt", result.stdout)
        self.assertIn("8 words found", result.stdout)

    def test_read_errors(self):
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "bad.txt"
            bad.write_bytes(b"\xff")
            for path in (folder, str(bad), str(bad) + ".missing"):
                with self.subTest(path=path):
                    result = cli(path)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(path, result.stderr)
                    self.assertNotIn("Traceback", result.stderr)
                    self.assertEqual(result.stdout, "")
