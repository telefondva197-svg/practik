"""Демонстрация цикла жизни данных: save → перезапуск → load."""

from __future__ import annotations

from pathlib import Path

from .exceptions import StorageError
from .logger import Logger
from .storage import JsonStorage
from .task_manager import TaskManager

DATA_FILE = "data/tasks.json"


def _fresh_manager(storage: JsonStorage) -> TaskManager:
    """Имитация нового запуска приложения."""
    mgr = TaskManager(storage=storage, logger=Logger())
    mgr.load()
    return mgr


def run_demo() -> None:
    storage = JsonStorage(DATA_FILE)

    # --- 1. Создаём 3 задачи и сохраняем ----------------------------------
    print("=== 1. Создание и сохранение ===")
    mgr = _fresh_manager(storage)
    mgr.create_task("Подготовить отчёт", 3)
    mgr.create_task("Позвонить заказчику", 5)
    mgr.create_task("Проверить почту", 1)
    mgr.save()

    # --- 2. «Перезапуск»: новый TaskManager читает тот же файл ------------
    print("\n=== 2. Перезапуск и загрузка ===")
    mgr2 = _fresh_manager(storage)
    tasks = mgr2.list_tasks()
    print(f"Восстановлено задач: {len(tasks)}")
    for t in tasks:
        print(f"  #{t.id} | {t.title!r} | priority={t.priority} | done={t.done}")
    print(f"Следующий ID после загрузки: {mgr2._next_id}")

    # --- 3. Новая задача должна получить ID = 4 ---------------------------
    print("\n=== 3. Проверка счётчика ID ===")
    t4 = mgr2.create_task("Новая задача после перезапуска", 2)
    print(f"OK: создана задача #{t4.id} (ожидалось 4)")
    mgr2.save()

    # --- 4. Битый файл → StorageError -------------------------------------
    print("\n=== 4. Обработка повреждённого файла ===")
    Path(DATA_FILE).write_text("{ это не json", encoding="utf-8")
    try:
        mgr2.load()
        print("FAIL: ошибка не была брошена")
    except StorageError as exc:
        print(f"Перехвачено [StorageError]: {exc}")

    # --- 5. Восстановление из резервной копии (домашнее задание) -----------
    print("\n=== 5. Восстановление из tasks.bak ===")
    try:
        restored = storage.restore_from_backup()
        print(f"Восстановлено задач из .bak: {len(restored)}")
    except StorageError as exc:
        print(f"Перехвачено [StorageError]: {exc}")

    print("\nДемонстрация завершена.")


if __name__ == "__main__":
    run_demo()