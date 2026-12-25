"""Command-line interface using a command dispatch table."""
import argparse
from collections.abc import Callable
from .manager import TaskManager

def build_parser() -> argparse.ArgumentParser:
    """Build the CLI parser."""
    parser = argparse.ArgumentParser(prog="taskflow")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add a task")
    add.add_argument("title")
    add.add_argument("--priority", type=int, default=1)
    sub.add_parser("list", help="list tasks")
    done = sub.add_parser("done", help="complete a task")
    done.add_argument("task_id", type=int)
    delete = sub.add_parser("delete", help="delete a task")
    delete.add_argument("task_id", type=int)
    return parser

def main() -> None:
    """Parse arguments and dispatch the requested command."""
    parser = build_parser()
    args = parser.parse_args()
    manager = TaskManager()
    def add_task() -> None:
        task = manager.add(args.title, args.priority)
        print(f"Added #{task.task_id}: {task.title}")
    def list_tasks() -> None:
        for task in manager.list_all():
            state = "✓" if task.completed else " "
            print(f"[{state}] #{task.task_id} {task.title} (priority {task.priority})")
    def complete_task() -> None:
        print("Completed" if manager.complete(args.task_id) else "Task not found")
    def delete_task() -> None:
        print("Deleted" if manager.remove(args.task_id) else "Task not found")
    handlers: dict[str, Callable[[], None]] = {
        "add": add_task, "list": list_tasks, "done": complete_task, "delete": delete_task
    }
    handlers[args.command]()

if __name__ == "__main__":
    main()
