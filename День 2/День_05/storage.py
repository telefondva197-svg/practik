"""Модуль постоянного хранения задач (JSON)."""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path
from typing import Iterable, List, Protocol, runtime_checkable

from .exceptions import StorageError
from .models import Task


@runtime_checkable
class StorageProtocol(Protocol):
    """Контракт хранилища (День 2)."""

    def save_all(self, tasks: Iterable[Task]) -> None: ...
    def load_all(self) -> List[Task]: ...


class JsonStorage:
    """JSON-хранилище задач.

    Особенности:
    - Отсутствие файла при первом запуске → пустой список (не ошибка).
    - Повреждённый JSON / нечитаемый файл → StorageError.
    - Атомарная запись: сначала пишем в *.tmp, потом rename.
    - Резервная копия: перед перезаписью старый файл копируется в *.bak.
    """

    def __init__(self, filepath: str | os.PathLike = "data/tasks.json") -> None:
        self.path = Path(filepath)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.backup_path = self.path.with_suffix(self.path.suffix + ".bak")

    # --- запись ------------------------------------------------------------
    def save_all(self, tasks: Iterable[Task]) -> None:
        data = [t.to_dict() for t in tasks]
        payload = json.dumps(data, ensure_ascii=False, indent=2)

        tmp_path = self.path.with_suffix(self.path.suffix + ".tmp")
        try:
            # 1. Резервная копия старого файла (домашнее задание)
            if self.path.exists():
                shutil.copy2(self.path, self.backup_path)

            # 2. Атомарная запись через временный файл
            tmp_path.write_text(payload, encoding="utf-8")
            os.replace(tmp_path, self.path)
        except OSError as exc:
            # подчистим временный файл, если остался
            if tmp_path.exists():
                try:
                    tmp_path.unlink()
                except OSError:
                    pass
            raise StorageError(f"Ошибка записи в {self.path}: {exc}") from exc

    # --- чтение ------------------------------------------------------------
    def load_all(self) -> List[Task]:
        if not self.path.exists():
            return []  # первый запуск — не ошибка
        try:
            raw = self.path.read_text(encoding="utf-8")
        except OSError as exc:
            raise StorageError(f"Ошибка чтения {self.path}: {exc}") from exc

        if not raw.strip():
            return []

        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise StorageError(
                f"Файл {self.path} повреждён (некорректный JSON): {exc}"
            ) from exc

        if not isinstance(data, list):
            raise StorageError(
                f"Файл {self.path} повреждён: ожидался список задач."
            )

        try:
            return [Task.from_dict(item) for item in data]
        except (KeyError, TypeError, ValueError) as exc:
            raise StorageError(
                f"Файл {self.path} повреждён: некорректная структура задачи ({exc})."
            ) from exc

    # --- восстановление из резервной копии (домашнее задание) --------------
    def restore_from_backup(self) -> List[Task]:
        if not self.backup_path.exists():
            raise StorageError(f"Резервная копия {self.backup_path} не найдена.")
        shutil.copy2(self.backup_path, self.path)
        return self.load_all()