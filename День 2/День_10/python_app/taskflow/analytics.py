from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from .models import Task

@dataclass(frozen=True)
class SummaryReport:
    total: int
    done: int
    completion_rate: float
    by_priority: dict[int, int]
    top_tags: list[tuple[str, int]]

class AnalyticsService:
    """Строит отчёты по задачам, не изменяя их и не управляя хранилищем."""

    def build_summary(self, tasks: list[Task]) -> SummaryReport:
        total = len(tasks)
        done = sum(task.is_done for task in tasks)
        rate = round(done / total * 100, 1) if total else 0.0
        priorities = dict(sorted(Counter(t.priority for t in tasks).items()))
        tags = Counter(tag for task in tasks for tag in task.tags)
        top_tags = sorted(tags.items(), key=lambda item: (-item[1], item[0]))[:3]
        return SummaryReport(total, done, rate, priorities, top_tags)

    def render_markdown(self, report: SummaryReport) -> str:
        lines = [
            "# TaskFlow — аналитический отчёт", "",
            f"- Всего задач: **{report.total}**",
            f"- Выполнено: **{report.done}**",
            f"- Процент выполнения: **{report.completion_rate:.1f}%**", "",
            "## Распределение по приоритетам", "",
            "| Приоритет | Количество |", "|---:|---:|",
        ]
        lines.extend(f"| {priority} | {count} |" for priority, count in report.by_priority.items())
        if not report.by_priority:
            lines.append("| — | 0 |")
        lines += ["", "## Топ-3 популярных тега", "", "| Тег | Использований |", "|---|---:|"]
        lines.extend(f"| {tag} | {count} |" for tag, count in report.top_tags)
        if not report.top_tags:
            lines.append("| — | 0 |")
        return "\n".join(lines) + "\n"

    def export_markdown(self, report: SummaryReport, filename: str) -> None:
        Path(filename).write_text(self.render_markdown(report), encoding="utf-8")
