"""The thesis search builds from the invented examples and never edits them."""
import csv
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "thesis_search"


class ThesisSearch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name) / "thesis_search"
        self.dir.mkdir()
        for name in ("build_overview.py", "set_status.py", "overview_template.html"):
            shutil.copy(SRC / name, self.dir / name)
        shutil.copytree(SRC / "examples", self.dir / "examples")

    def run_script(self, *args):
        return subprocess.run([sys.executable, str(self.dir / args[0]), *args[1:]],
                              capture_output=True, text=True, encoding="utf-8")

    def rows(self, path):
        with open(self.dir / path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def test_builds_from_examples_without_warnings(self):
        r = self.run_script("build_overview.py")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("from examples/", r.stdout)
        self.assertNotIn("WARN", r.stdout)
        self.assertNotIn("__DATA__", (self.dir / "examples" / "overview.example.html").read_text(encoding="utf-8"))

    def test_page_script_has_valid_syntax(self):
        runtime = shutil.which("node")
        if not runtime:
            self.skipTest("node is not installed")
        self.run_script("build_overview.py")
        page = (self.dir / "examples" / "overview.example.html").read_text(encoding="utf-8")
        script = self.dir / "page.js"
        script.write_text(max(re.findall(r"<script>(.*?)</script>", page, re.S), key=len), encoding="utf-8")
        r = subprocess.run([runtime, "--check", str(script)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_committed_example_page_is_current(self):
        self.run_script("build_overview.py")
        built = (self.dir / "examples" / "overview.example.html").read_bytes()
        committed = (SRC / "examples" / "overview.example.html").read_bytes()
        self.assertEqual(built, committed, "run: python3 thesis_search/build_overview.py")

    def test_set_status_never_edits_examples(self):
        before = (self.dir / "examples" / "projects.example.csv").read_bytes()
        self.assertNotEqual(self.run_script("set_status.py", "P-001", "very").returncode, 0)
        self.assertEqual((self.dir / "examples" / "projects.example.csv").read_bytes(), before)

    def test_rejecting_a_lab_rejects_only_undecided_projects(self):
        (self.dir / "data").mkdir()
        for n in ("labs", "projects"):
            shutil.copy(self.dir / "examples" / f"{n}.example.csv", self.dir / "data" / f"{n}.csv")
        r = self.run_script("set_status.py", "G01", "reject")
        self.assertEqual(r.returncode, 0, r.stderr)
        status = {p["id"]: p["status"] for p in self.rows("data/projects.csv")}
        self.assertEqual(status["P-001"], "rejected")
        self.assertEqual(status["P-002"], "medium interested")


if __name__ == "__main__":
    unittest.main()
