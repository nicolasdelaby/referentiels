"""Tests for ref.py — standard library only:  python3 -m unittest discover tests

They pin down the behaviour the skill relies on, above all that `check` fails closed: a mapping sheet it
cannot read must never come out as « all good ».
"""
import csv, json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "ref.py"
ITIL = REF.parent / "axelos" / "itil" / "v2011"


def run(*args):
    p = subprocess.run([sys.executable, str(REF), *args], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


class Reading(unittest.TestCase):
    def test_list(self):
        code, out = run("list")
        self.assertEqual(code, 0); self.assertIn("apqc/pcf-cross-industry", out)

    def test_show_by_hierarchy_and_id(self):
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
        for args in (["search"], ["show"], ["metrics"], ["check"], ["compare", "8.0"], ["tree", "9.0", "--level"],
                     ["overlap"], ["import"], ["overlap", ".", "--n", "x"]):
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
        code, out = self.sheet(b"id,name\n10743,Invoice customer\nout of scope,\n")
        self.assertEqual(code, 0); self.assertIn("all good", out); self.assertIn("1 out of scope", out)

    def test_wrong_id_and_wrong_case(self):
        code, out = self.sheet(b"id,name\n99999,x\n10497,administer payroll\n")
        self.assertEqual(code, 1); self.assertIn("99999", out); self.assertIn("Administer Payroll", out)

    def test_hierarchy_id_hint(self):
        code, out = self.sheet(b"id\n9.2.2\n")
        self.assertEqual(code, 1); self.assertIn("its ID is 10743", out)

    def test_excel_bom_and_semicolons_are_read(self):
        for raw in (b"\xef\xbb\xbfid,name\n99999,x\n", b"id;name\n99999;x\n"):
            code, out = self.sheet(raw)
            self.assertEqual(code, 1, raw); self.assertIn("99999", out, raw)

    def test_fails_closed(self):
        for raw in (b"pcf,name\n99999,x\n",          # no id column
                    b"id\n",                           # no line
                    b"id,name\n,Invoice customer\n"):     # empty id
            code, out = self.sheet(raw)
            self.assertNotEqual(code, 0, raw); self.assertNotIn("all good", out, raw)

    def test_legacy_pcf_id_column(self):
        """Sheets made before v2.0 name the column pcf_id: still read."""
        code, out = self.sheet(b"pcf_id,name\n10743,Invoice customer\n")
        self.assertEqual(code, 0, out); self.assertIn("all good", out)

    def test_empty_excel_rows_ignored(self):
        code, out = self.sheet(b"id;name\n10743;Invoice customer\n;\n")
        self.assertEqual(code, 0, out)


class Itil(unittest.TestCase):
    """A framework written by contributors: codes as IDs, details, metrics, frozen."""
    R = ("--ref", "axelos/itil")

    def test_list_frozen(self):
        code, out = run("list")
        self.assertEqual(code, 0); self.assertIn("axelos/itil", out); self.assertIn("frozen", out)

    def test_show_by_id_and_hierarchy(self):
        for key in ("ITIL2011-SO-INC", "4.2"):
            code, out = run("show", key, *self.R)
            self.assertEqual(code, 0, out); self.assertIn("Incident Management", out)
            self.assertIn("Service Operation", out); self.assertIn("Triggers:", out)

    def test_stage_lists_processes_and_functions(self):
        code, out = run("show", "ITIL2011-SO", *self.R)
        self.assertEqual(code, 0); self.assertIn("ITIL2011-SO-EVT", out); self.assertIn("ITIL2011-SO-SD", out)

    def test_counts(self):
        rows = list(csv.DictReader((ITIL / "elements.csv").read_text(encoding="utf-8").splitlines()))
        types = [r["type"] for r in csv.DictReader((ITIL / "details.csv").read_text(encoding="utf-8").splitlines())]
        self.assertEqual(sum(r["level"] == "1" for r in rows), 5)
        self.assertEqual((types.count("process"), types.count("function")), (26, 4))

    def test_search_details(self):
        code, out = run("search", "major incidents", "--def", *self.R)
        self.assertEqual(code, 0); self.assertIn("ITIL2011-SO-INC", out)

    def test_metrics(self):
        code, out = run("metrics", "ITIL2011-ST-CHG", *self.R)
        self.assertEqual(code, 0); self.assertIn("Change success rate", out)

    def test_check_sheet(self):
        f = tempfile.NamedTemporaryFile(suffix=".csv", delete=False)
        f.write(b"id,name\nITIL2011-SO-INC,Incident Management\nITIL2011-SO-XXX,x\n"); f.close()
        self.addCleanup(Path(f.name).unlink)
        code, out = run("check", f.name, *self.R)
        self.assertEqual(code, 1); self.assertIn("ITIL2011-SO-XXX", out); self.assertIn("1 correct", out)

    def test_notice_names_the_trade_mark(self):
        self.assertIn("PeopleCert", (ITIL / "NOTICE.md").read_text(encoding="utf-8"))


class OwnImport(unittest.TestCase):
    """ref.py import <source.json>: checks everything before writing anything."""
    def source(self, elements, metrics=None, framework="test/never-written"):
        d = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, d)
        (d / "e.csv").write_text(elements, encoding="utf-8")
        src = {"framework": framework, "title": "T", "version": "1", "elements": "e.csv", "notice": "n"}
        if metrics is not None:
            (d / "m.csv").write_text(metrics, encoding="utf-8"); src["metrics"] = "m.csv"
        (d / "source.json").write_text(json.dumps(src), encoding="utf-8")
        return run("import", str(d / "source.json"))

    def tearDown(self):
        self.assertFalse((REF.parent / "test").exists(), "a faulty source wrote something")

    def test_faulty_sources_write_nothing(self):
        H = "id,hierarchy_id,name,description\n"
        for e, m in ((H + "A,1.0,a,x\nA,1.1,b,y\n", None),            # id used twice
                     (H + "A,1.0,a,x\nB,2.1,b,y\n", None),            # no parent 2.0
                     (H + "A,1.0,a,\n", None),                         # empty description
                     ("id,name\nA,a\n", None),                        # missing columns
                     (H + "A,1.0,a,x\n", "id,category,metric_id,metric,formula,unit\nZ,c,M1,m,f,u\n")):  # unknown id
            code, out = self.source(e, m)
            self.assertNotEqual(code, 0, e); self.assertIn("nothing written", out, e)

    def test_source_must_sit_in_its_folder(self):
        code, out = self.source("id,hierarchy_id,name,description\nA,1.0,a,x\n")
        self.assertNotEqual(code, 0); self.assertIn("must sit in", out)

    def test_reimport_in_place_changes_nothing(self):
        files = [p for p in sorted(ITIL.rglob("*")) if p.is_file() and "source" not in p.parts and p.name != "version.json"]
        before = {p: p.read_bytes() for p in files}
        code, out = run("import", str(ITIL / "source" / "source.json"))
        self.assertEqual(code, 0, out)
        self.assertEqual({p: p.read_bytes() for p in files}, before)


class Overlap(unittest.TestCase):
    """ref.py overlap: our own wording must not copy third-party texts."""
    def folder(self, text):
        d = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, d)
        if text is not None:
            (d / "theirs.txt").write_text(text, encoding="utf-8")
        return run("overlap", str(d), "--ref", "axelos/itil")

    def test_copied_sentence_is_caught(self):
        code, out = self.folder("Some site says: restore normal service to users quickly after an unplanned interruption.")
        self.assertEqual(code, 1); self.assertIn("ITIL2011-SO-INC", out)

    def test_unrelated_text_passes(self):
        code, out = self.folder("The quick brown fox jumps over the lazy dog near the river bank today.")
        self.assertEqual(code, 0, out); self.assertIn("no shared sequence", out)

    def test_fails_closed_on_empty_folder(self):
        code, out = self.folder(None)
        self.assertNotEqual(code, 0); self.assertNotIn("no shared sequence", out)


class Examples(unittest.TestCase):
    def test_every_example_passes_check(self):
        sheets = sorted((REF.parent / "examples").glob("*/mapping.csv"))
        self.assertTrue(sheets)
        for sheet in sheets:
            code, out = run("check", str(sheet))
            self.assertEqual(code, 0, f"{sheet}: {out}")


if __name__ == "__main__":
    unittest.main()
