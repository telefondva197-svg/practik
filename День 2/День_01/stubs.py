"""Заглушки (stubs): только сигнатуры, без бизнес-логики."""
from __future__ import annotations

from typing import List, Optional

from .contracts import ITaskManager, IStorage
from .models import Priority, Task, TaskUpdate


class StorageStub(IStorage):
    def __init__(self, seed: Optional[List[Task]] = None) -> None:
        self._tasks: List[Task] = list(seed or [])

    def save_all(self, tasks: List[Task]) -> bool:
        self._tasks = list(tasks)
        return True

    def load_all(self) -> List[Task]:
        return list(self._tasks)

    def find_by_id(self, task_id: int) -> Optional[Task]:
        return next((t for t in self._tasks if t.id == task_id), None)


class TaskManagerStub(ITaskManager):
    def create_task(self, title: str, priority: Priority = Priority.MEDIUM,
                    tags: Optional[List[str]] = None) -> Task:
        return Task(id=0, title=title, priority=priority, tags=tags or [])

    def get_task(self, task_id: int) -> Optional[Task]:
        return None

    def list_tasks(self) -> List[Task]:
        return []

    def filter_by_tag(self, tag: str) -> List[Task]:
        return []

    def update_task(self, task_id: int, patch: TaskUpdate) -> Optional[Task]:
        return None

    def delete_task(self, task_id: int) -> bool:
        return False