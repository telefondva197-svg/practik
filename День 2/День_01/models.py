"""Модели данных (DTO) для TaskFlow."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import IntEnum
from typing import List


class Priority(IntEnum):
    """Приоритет задачи: 1 (наименьший) .. 4 (наивысший)."""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


@dataclass(frozen=True)
class Task:
    """Сущность задачи."""
    id: int
    title: str
    priority: Priority = Priority.MEDIUM
    is_done: bool = False
    tags: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.id < 0:
            raise ValueError("Task.id must be >= 0")
        if not self.title.strip():
            raise ValueError("Task.title must be non-empty")
        if not (1 <= int(self.priority) <= 4):
            raise ValueError("Task.priority must be in range 1..4")
        if not all(isinstance(t, str) and t for t in self.tags):
            raise ValueError("Task.tags must contain non-empty strings")


@dataclass(frozen=True)
class TaskUpdate:
    """DTO для частичного обновления задачи."""
    title: str | None = None
    priority: Priority | None = None
    is_done: bool | None = None
    tags: List[str] | None = None