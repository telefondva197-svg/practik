from .models import Task

class TaskManager:
    \"\"\"Минимальный менеджер для демонстрации CLI Дня 10.\"\"\"
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, priority: int, tags: list[str]) -> Task:
        if len(title.strip()) < 3:
            raise ValueError("Название должно содержать минимум 3 символа")
        if priority not in (1, 2, 3, 4):
            raise ValueError("Приоритет должен быть от 1 до 4")
        task = Task(self._next_id, title.strip(), priority, tags=tags)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def complete_task(self, task_id: int) -> None:
        if task_id not in self._tasks:
            raise ValueError(f"Задача #{task_id} не найдена")
        self._tasks[task_id].is_done = True

    def get_all_tasks(self) -> list[Task]:
        return list(self._tasks.values())
