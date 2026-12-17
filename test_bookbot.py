import subprocess
import sys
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
