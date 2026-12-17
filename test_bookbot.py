import json
import subprocess
import sys
import tempfile
from pathlib import Path

from main import analyze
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

class AnalysisTests(unittest.TestCase):
    def test_counts(self):
        words, letters = analyze(["Aba   b\t2!"])
        self.assertEqual(words, 3)
        self.assertEqual(letters["a"], letters["b"])
        self.assertEqual(letters["b"], 2)

    def test_empty(self):
        words, letters = analyze([])
        self.assertEqual((words, sum(letters.values())), (0, 0))

    def test_single_pass(self):
        lines = Path("sample.txt").read_text().splitlines()
        self.assertEqual(analyze(iter(lines)), analyze([" ".join(lines)]))

    def test_normalized_unicode_letters(self):
        _, letters = analyze(["Á A\u0301 ñ Ñ n 2026!"])
        self.assertEqual((letters["á"], letters["ñ"], letters["n"]), (2, 2, 1))
        self.assertEqual(sum(letters.values()), 5)

class PipelineTests(unittest.TestCase):
    def test_stdin(self):
        actual = cli("-", text=Path("sample.txt").read_text())
        self.assertEqual(actual.returncode, 0, actual.stderr)
        self.assertEqual(actual.stdout, cli("sample.txt").stdout.replace("sample.txt", "-"))

    def test_json(self):
        report = json.loads(cli("-", "--json", text="¡Ñandú! ñ").stdout)
        self.assertEqual(report["words"], 2)
        self.assertEqual(report["letters"]["ñ"], 2)

    def test_top(self):
        report = json.loads(cli("-", "--json", "--top", "2", text="çbbáá").stdout)
        self.assertEqual(list(report["letters"].items()), [("b", 2), ("á", 2)])
        self.assertEqual(cli("sample.txt", "--top", "1").stdout.count("character"), 1)
        for value in ("0", "-1", "x"):
            self.assertNotEqual(cli("sample.txt", "--top", value).returncode, 0)
