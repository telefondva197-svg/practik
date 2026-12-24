"""Модуль валидации. Никакого ввода-вывода."""
from __future__ import annotations

ALLOWED_PRIORITIES = (1, 2, 3, 4)
MIN_TITLE_LEN = 3
TAG_PATTERN = r"^[a-zA-Z0-9_\-]{1,20}$"


def validate_task_data(title: str, priority: int) -> tuple[bool, str]:
    """Проверяет заголовок и приоритет. Возвращает (ok, message)."""
    if not isinstance(title, str):
        return False, "Название задачи должно быть строкой"
    clean_title = title.strip()
    if len(clean_title) < MIN_TITLE_LEN:
        return False, "Название задачи должно содержать минимум 3 символа"
    if not isinstance(priority, int) or isinstance(priority, bool):
        return False, "Приоритет должен быть целым числом"
    if priority not in ALLOWED_PRIORITIES:
        return False, "Приоритет должен быть числом от 1 до 4"
    return True, "OK"


def validate_tags(tags: list[str]) -> tuple[bool, str]:
    """Проверяет формат тегов: латиница/цифры/_/-, длина 1..20."""
    import re
    if not isinstance(tags, (list, tuple)):
        return False, "Теги должны быть списком строк"
    for tag in tags:
        if not isinstance(tag, str) or not re.match(TAG_PATTERN, tag):
            return False, f"Некорректный тег: {tag!r}"
    return True, "OK"