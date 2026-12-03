"""Tests for ref.py — standard library only:  python3 -m unittest discover tests

They pin down the behaviour the skill relies on, above all that `check` fails closed: a mapping sheet it
cannot read must never come out as « all good ».
"""
import subprocess, sys, tempfile, unittest
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "ref.py"


def run(*args):
    p = subprocess.run([sys.executable, str(REF), *args], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


class Reading(unittest.TestCase):
    def test_list(self):
        code, out = run("list")
        self.assertEqual(code, 0); self.assertIn("apqc/pcf-cross-industry", out)

    def test_show_by_hierarchy_and_pcf_id(self):
        for key in ("9.2.2", "10743"):
            code, out = run("show", key)
            self.assertEqual(code, 0); self.assertIn("Invoice customer", out); self.assertIn("parent", out)

    def test_show_category_lists_children(self):
        code, out = run("show", "9.0")
        self.assertEqual(code, 0); self.assertIn("9.5", out)

    def test_search(self):
        code, out = run("search", "invoice")
        self.assertEqual(code, 0); self.assertIn("10743", out)

    def test_tree_level(self):
        code, out = run("tree", "9.0", "--level", "2")
        self.assertEqual(code, 0); self.assertIn("9.5", out); self.assertNotIn("9.5.1 ", out)

    def test_metrics(self):
        code, out = run("metrics", "9.2.2")
        self.assertEqual(code, 0); self.assertIn("metric(s)", out)

    def test_unknown_element(self):
        code, out = run("show", "99.99")
        self.assertNotEqual(code, 0); self.assertIn("Not found", out)


class Errors(unittest.TestCase):
    """A usage line, never a traceback."""
    def test_missing_arguments(self):
        for args in (["search"], ["show"], ["metrics"], ["check"], ["compare", "8.0"], ["tree", "9.0", "--level"]):
            code, out = run(*args)
            self.assertNotEqual(code, 0, args); self.assertNotIn("Traceback", out, args)

    def test_absent_version(self):
        code, out = run("show", "9.5", "--v", "0.1")
        self.assertNotEqual(code, 0); self.assertIn("not in the repository", out)

    def test_unknown_framework(self):
        code, out = run("show", "9.5", "--ref", "nobody/nothing")
        self.assertNotEqual(code, 0); self.assertIn("not found", out)


class Check(unittest.TestCase):
    def sheet(self, raw: bytes):
        f = tempfile.NamedTemporaryFile(suffix=".csv", delete=False); f.write(raw); f.close()
        self.addCleanup(Path(f.name).unlink)
        return run("check", f.name)

    def test_correct_sheet(self):
        code, out = self.sheet(b"pcf_id,name\n10743,Invoice customer\nout of scope,\n")
        self.assertEqual(code, 0); self.assertIn("all good", out); self.assertIn("1 out of scope", out)

    def test_wrong_id_and_wrong_case(self):
        code, out = self.sheet(b"pcf_id,name\n99999,x\n10497,administer payroll\n")
        self.assertEqual(code, 1); self.assertIn("99999", out); self.assertIn("Administer Payroll", out)

    def test_hierarchy_id_hint(self):
        code, out = self.sheet(b"pcf_id\n9.2.2\n")
        self.assertEqual(code, 1); self.assertIn("its PCF ID is 10743", out)

    def test_excel_bom_and_semicolons_are_read(self):
        for raw in (b"\xef\xbb\xbfpcf_id,name\n99999,x\n", b"pcf_id;name\n99999;x\n"):
            code, out = self.sheet(raw)
            self.assertEqual(code, 1, raw); self.assertIn("99999", out, raw)

    def test_fails_closed(self):
        for raw in (b"pcf,name\n99999,x\n",          # no pcf_id column
                    b"pcf_id\n",                       # no line
                    b"pcf_id,name\n,Invoice customer\n"):  # empty pcf_id
            code, out = self.sheet(raw)
            self.assertNotEqual(code, 0, raw); self.assertNotIn("all good", out, raw)

    def test_empty_excel_rows_ignored(self):
        code, out = self.sheet(b"pcf_id;name\n10743;Invoice customer\n;\n")
        self.assertEqual(code, 0, out)


class Examples(unittest.TestCase):
    def test_every_example_passes_check(self):
        sheets = sorted((REF.parent / "examples").glob("*/mapping.csv"))
        self.assertTrue(sheets)
        for sheet in sheets:
            code, out = run("check", str(sheet))
            self.assertEqual(code, 0, f"{sheet}: {out}")


if __name__ == "__main__":
    unittest.main()
