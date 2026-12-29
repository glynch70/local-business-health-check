import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/local-business-health-check/scripts/report.py"
SOURCE = ROOT / "examples/mobile-repairs.json"
render = runpy.run_path(str(SCRIPT))["render"]


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(SOURCE.read_text(encoding="utf-8"))

    def test_example_reproduces(self):
        expected = (ROOT / "examples/mobile-repairs.md").read_text(encoding="utf-8")
        self.assertEqual(render(self.data), expected)

    def test_priority_beats_input_order(self):
        normal = render(self.data)
        self.data["actions"].reverse()
        self.assertEqual(render(self.data), normal)

    def test_unavailable_evidence_is_not_a_failure(self):
        for area in self.data["areas"].values():
            area.update(status="Not checked", finding="Unavailable", sources=["S5"])
        self.data["actions"] = []
        report = render(self.data)
        self.assertEqual(report.count("| Not checked |"), 5)
        self.assertNotIn("## Action plan", report)

    def test_missing_source(self):
        del self.data["sources"]["S5"]
        with self.assertRaisesRegex(ValueError, "Unknown source"):
            render(self.data)

    def test_unreferenced_action(self):
        self.data["actions"][0]["sources"] = []
        with self.assertRaisesRegex(ValueError, "needs a source"):
            render(self.data)

    def test_keep_output_short(self):
        self.data["actions"] *= 2
        with self.assertRaisesRegex(ValueError, "zero to three"):
            render(self.data)

    def test_missing_area(self):
        del self.data["areas"]["Local search"]
        with self.assertRaisesRegex(ValueError, "five named areas"):
            render(self.data)

    def test_problems_need_a_next_step(self):
        self.data["actions"] = []
        with self.assertRaisesRegex(ValueError, "leading issue"):
            render(self.data)

    def test_no_invalid_dates(self):
        self.data["date"] = "2026-02-29"
        with self.assertRaises(ValueError):
            render(self.data)

    def test_no_invented_status(self):
        self.data["areas"]["Reviews"]["status"] = "98/100"
        with self.assertRaisesRegex(ValueError, "status"):
            render(self.data)

    def test_escape_table_and_markup(self):
        self.data["areas"]["Website"]["finding"] = "Click | <em>open</em> [text](link)"
        report = render(self.data)
        self.assertIn(r"Click \| &lt;em&gt;", report)
        self.assertNotIn("[text](link)", report)

    def test_cannot_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "audit.md"
            command = [sys.executable, str(SCRIPT), str(SOURCE), "-o", str(output)]
            first = subprocess.run(command, capture_output=True)
            self.assertEqual(first.returncode, 0)
            output.write_text("Later edits", encoding="utf-8")
            again = subprocess.run(command, capture_output=True)
            self.assertNotEqual(again.returncode, 0)
            self.assertEqual(output.read_text(encoding="utf-8"), "Later edits")
