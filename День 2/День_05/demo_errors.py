"""Демонстрация перехвата доменных исключений на границе CLI."""

from __future__ import annotations

from .exceptions import TaskFlowError
from .logger import Logger
from .task_manager import TaskManager


def run_demo() -> None:
    logger = Logger()
    manager = TaskManager(logger=logger)

    print("=== Создание корректной задачи ===")
    task = manager.create_task("Подготовить отчёт", 3)
    print(f"OK: создана задача #{task.id}")

    cases = [
        ("пустое имя", lambda: manager.create_task("   ", 3)),
        ("отрицательный приоритет", lambda: manager.create_task("Задача", -1)),
        ("несуществующий ID (get)", lambda: manager.get_task(999)),
        ("несуществующий ID (delete)", lambda: manager.delete_task(999)),
        ("ошибка сохранения",
         lambda: manager.save("/nonexistent_dir/tasks.txt")),
    ]

    for label, action in cases:
        try:
            action()
            print(f"FAIL: {label} — ошибка не была брошена")
        except TaskFlowError as exc:
            logger.error("CLI", f"{label}: {exc}")
            print(f"Перехвачено [{type(exc).__name__}]: {exc}")

    print("\nДемонстрация завершена. Лог: logs/taskflow.log")


if __name__ == "__main__":
    run_demo()