"""Валидация входных данных задачи."""

from __future__ import annotations

from .exceptions import ValidationError

MIN_PRIORITY = 1
MAX_PRIORITY = 5


class Validator:
    @staticmethod
    def validate_title(title: str) -> None:
        if not isinstance(title, str) or not title.strip():
            raise ValidationError("Название задачи не может быть пустым.")

    @staticmethod
    def validate_priority(priority: int) -> None:
        if not isinstance(priority, int) or isinstance(priority, bool):
            raise ValidationError("Приоритет должен быть целым числом.")
        if priority < MIN_PRIORITY or priority > MAX_PRIORITY:
            raise ValidationError(
                f"Приоритет должен быть в диапазоне "
                f"{MIN_PRIORITY}..{MAX_PRIORITY}, получено: {priority}."
            )

    @classmethod
    def validate_task(cls, title: str, priority: int) -> None:
        cls.validate_title(title)
        cls.validate_priority(priority)