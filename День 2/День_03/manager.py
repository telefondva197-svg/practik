"""Ядро бизнес-логики. Никакого ввода-вывода."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .validator import validate_task_data, validate_tags


@dataclass
class Task:
    id: int
    title: str
    priority: int
    done: bool = False
    tags: list[str] = field(default_factory=list)


class TaskManager:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    # ---------- CRUD ----------
    def add_task(self, title: str, priority: int,
                 tags: Optional[list[str]] = None) -> tuple[bool, str]:
        tags = tags or []
        ok, msg = validate_task_data(title, priority)
        if not ok:
            return False, msg
        ok, msg = validate_tags(tags)
        if not ok:
            return False, msg

        task = Task(
            id=self._next_id,
            title=title.strip(),
            priority=priority,
            tags=list(tags),
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return True, "OK"

    def complete_task(self, task_id: int) -> tuple[bool, str]:
        task = self._tasks.get(task_id)
        if task is None:
            return False, f"Задача с ID {task_id} не найдена"
        task.done = True
        return True, "OK"

    def delete_task(self, task_id: int) -> tuple[bool, str]:
        if task_id not in self._tasks:
            return False, f"Задача с ID {task_id} не найдена"
        del self._tasks[task_id]
        return True, "OK"

    def get_all_tasks(self) -> list[Task]:
        return list(self._tasks.values())

    def get_by_priority(self, priority: int) -> list[Task]:
        return [t for t in self._tasks.values() if t.priority == priority]

    # ---------- Домашнее задание ----------
    def search_by_title(self, substring: str) -> list[Task]:
        """Поиск по подстроке в заголовке без учёта регистра."""
        needle = substring.strip().lower()
        return [t for t in self._tasks.values() if needle in t.title.lower()]

    def stats(self) -> dict[str, int]:
        """Статистика: всего / выполнено / осталось."""
        total = len(self._tasks)
        done = sum(1 for t in self._tasks.values() if t.done)
        return {"total": total, "done": done, "remaining": total - done}