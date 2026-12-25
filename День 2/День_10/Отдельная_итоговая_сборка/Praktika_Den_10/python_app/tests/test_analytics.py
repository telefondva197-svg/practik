import tempfile
import unittest
from pathlib import Path
from taskflow.analytics import AnalyticsService
from taskflow.models import Task

class AnalyticsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = AnalyticsService()

    def test_summary_and_top_tags(self) -> None:
        tasks = [
            Task(1, "A", 1, True, ["work", "urgent"]),
            Task(2, "B", 2, False, ["work", "home"]),
            Task(3, "C", 1, True, ["work"]),
        ]
        report = self.service.build_summary(tasks)
        self.assertEqual(report.total, 3)
        self.assertEqual(report.done, 2)
        self.assertEqual(report.completion_rate, 66.7)
        self.assertEqual(report.by_priority, {1: 2, 2: 1})
        self.assertEqual(report.top_tags[0], ("work", 3))

    def test_empty_tasks(self) -> None:
        report = self.service.build_summary([])
        self.assertEqual(report.total, 0)
        self.assertEqual(report.done, 0)
        self.assertEqual(report.completion_rate, 0.0)
        self.assertEqual(report.top_tags, [])

    def test_markdown_export(self) -> None:
        report = self.service.build_summary([Task(1, "A", 3, True, ["x"])])
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "report.md"
            self.service.export_markdown(report, str(target))
            self.assertIn("100.0%", target.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
