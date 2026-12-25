"""Простой файловый логгер с ротацией по размеру."""

from __future__ import annotations

import os
import threading
from datetime import datetime
from pathlib import Path

MAX_LOG_SIZE = 50 * 1024  # 50 КБ


class Logger:
    """Пишет события в logs/taskflow.log с ротацией по размеру."""

    _lock = threading.Lock()

    def __init__(self, log_path: str | os.PathLike = "logs/taskflow.log",
                 max_size: int = MAX_LOG_SIZE) -> None:
        self.log_path = Path(log_path)
        self.max_size = max_size
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    # --- внутренняя запись -------------------------------------------------
    def _rotate_if_needed(self, incoming: int) -> None:
        if self.log_path.exists() and \
                self.log_path.stat().st_size + incoming > self.max_size:
            backup = self.log_path.with_suffix(self.log_path.suffix + ".1")
            if backup.exists():
                backup.unlink()
            self.log_path.rename(backup)

    def _write(self, level: str, source: str, message: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"{timestamp} | {level:<7} | {source:<14} | {message}\n"
        data = line.encode("utf-8")
        with self._lock:
            self._rotate_if_needed(len(data))
            with self.log_path.open("ab") as f:
                f.write(data)

    # --- публичный API -----------------------------------------------------
    def info(self, source: str, message: str) -> None:
        self._write("INFO", source, message)

    def warning(self, source: str, message: str) -> None:
        self._write("WARNING", source, message)

    def error(self, source: str, message: str) -> None:
        self._write("ERROR", source, message)