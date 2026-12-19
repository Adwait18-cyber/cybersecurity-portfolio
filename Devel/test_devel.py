import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from devel import main, MASK


class Tests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.src = Path(folder.name) / "in.json"
        self.out = self.src.with_name("out.json")
        self.console = io.StringIO()

    def run_cli(self, data, *args):
        self.src.write_text(data, encoding="utf-8")
        with redirect_stdout(self.console), redirect_stderr(self.console):
            return main([str(self.src), *args])

    def clean(self, data, *args):
        self.assertEqual(self.run_cli(data, "-o", str(self.out), *args), 0)
        return json.loads(self.out.read_text())

    def test_nested(self):
        self.assertEqual(self.clean('[{"Access_Token":"abc","ok":true}]'),
                         [{"Access_Token": MASK, "ok": True}])

    def test_custom(self):
        self.assertEqual(self.clean('{"Roll-No":12}', "--key", "roll_no"), {"Roll-No": MASK})

    def test_inline(self):
        self.assertEqual(self.clean('"hi a@b.org bearer xyz=="'), f"hi {MASK} {MASK}")

    def test_check(self):
        self.assertEqual(self.run_cli('{"password":"hidden"}', "--check"), 1)
        self.assertNotIn("hidden", self.console.getvalue())
        self.assertFalse(self.out.exists())

    def test_clean(self):
        self.assertEqual(self.run_cli('{"tokenCount":0}', "--check"), 0)

    def test_preserve(self):
        self.assertEqual(self.run_cli('{"pwd":"hidden"}', "-o", str(self.src)), 2)
        self.assertIn("hidden", self.src.read_text())

    def test_invalid(self):
        for data in ['{"a":1,"a":2}', 'NaN', 'hidden']:
            self.assertEqual(self.run_cli(data, "-o", str(self.out)), 2)
            self.assertFalse(self.out.exists())
            self.assertNotIn("hidden", self.console.getvalue())

    def test_lines(self):
        self.src = self.src.with_suffix(".jsonl")
        self.assertEqual(self.run_cli('1\n\n{"pwd":2}', "-o", str(self.out)), 0)
        self.assertEqual(list(map(json.loads, self.out.read_text().splitlines())), [1, {"pwd": MASK}])

    def test_bad_last_line(self):
        self.src = self.src.with_suffix(".jsonl")
        self.assertEqual(self.run_cli('1\nbad', "-o", str(self.out)), 2)
        self.assertFalse(self.out.exists())

    def test_recheck_export(self):
        self.clean('{"pwd":"demo","message":"contact demo@example.org"}')
        self.assertEqual(self.run_cli(self.out.read_text(), "--check"), 0)

    def test_mixed_masks(self):
        self.assertEqual(self.run_cli('{"pwd":"[REDACTED]","token":"demo"}',
                                      "--check", "--json-report"), 1)
        self.assertEqual(json.loads(self.console.getvalue())["fields"], 1)

    def test_json_report(self):
        self.src = self.src.with_suffix(".ndjson")
        data = '{"password":"hidden"}\n\n{"note":"a@b.org Bearer example"}'
        self.assertEqual(self.run_cli(data, "--check", "--json-report"), 1)
        self.assertEqual(json.loads(self.console.getvalue()),
                         dict(records=2, fields=1, emails=1, bearers=1, matches=3))

    def test_streaming(self):
        from unittest.mock import patch
        self.src = self.src.with_suffix(".jsonl")
        with patch.object(Path, "read_text", side_effect=AssertionError):
            self.assertEqual(self.run_cli("1\n2\n3", "--check"), 0)

    def test_invalid_report(self):
        self.src = self.src.with_suffix(".jsonl")
        self.assertEqual(self.run_cli('{"pwd":"hidden"}\ninvalid', "--check", "--json-report"), 2)
        self.assertNotIn("hidden", self.console.getvalue())
        self.assertNotIn("matches", self.console.getvalue())
