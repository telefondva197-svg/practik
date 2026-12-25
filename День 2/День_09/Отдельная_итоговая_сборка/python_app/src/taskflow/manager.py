"""Domain operations for the TaskFlow task manager."""
from dataclasses import dataclass

@dataclass
class Task:
    """A single task tracked by the application."""
    task_id: int
    title: str
    priority: int
    completed: bool = False

class TaskManager:
    """In-memory task repository with constant-time ID access."""
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}

    def add(self, title: str, priority: int) -> Task:
        """Create and store a task, returning the created entity."""
        if not title.strip() or priority < 1:
            raise ValueError("title and positive priority are required")
        task = Task(len(self._tasks) + 1, title.strip(), priority)
        self._tasks[task.task_id] = task
        return task

    def list_all(self) -> list[Task]:
        """Return tasks in insertion order."""
        return list(self._tasks.values())

    def complete(self, task_id: int) -> bool:
        """Mark a task complete; return False if its ID is unknown."""
        task = self._tasks.get(task_id)
        if task is None:
            return False
        task.completed = True
        return True

    def remove(self, task_id: int) -> bool:
        """Delete a task by ID."""
        return self._tasks.pop(task_id, None) is not None
