from taskflow.analytics import AnalyticsService
from taskflow.manager import TaskManager

def main() -> None:
    manager = TaskManager()
    analytics = AnalyticsService()
    print("TaskFlow Day 10. Команды: add <название> | <приоритет> | <теги через запятую>, done <id>, report [filename.md], list, exit")
    while True:
        try:
            raw = input("> ").strip()
        except EOFError:
            break
        if not raw:
            continue
        command, _, argument = raw.partition(" ")
        try:
            if command == "exit":
                break
            if command == "add":
                parts = [part.strip() for part in argument.split("|")]
                title = parts[0]
                priority = int(parts[1]) if len(parts) > 1 and parts[1] else 2
                tags = [tag.strip() for tag in parts[2].split(",") if tag.strip()] if len(parts) > 2 else []
                task = manager.add_task(title, priority, tags)
                print(f"[OK] Создана задача #{task.id}")
            elif command == "done":
                manager.complete_task(int(argument))
                print("[OK] Задача выполнена")
            elif command == "list":
                for task in manager.get_all_tasks():
                    mark = "x" if task.is_done else " "
                    print(f"[{mark}] #{task.id} (P{task.priority}) {task.title} [{', '.join(task.tags)}]")
            elif command == "report":
                report = analytics.build_summary(manager.get_all_tasks())
                markdown = analytics.render_markdown(report)
                print(markdown)
                if argument:
                    analytics.export_markdown(report, argument)
                    print(f"[OK] Отчёт сохранён: {argument}")
            else:
                print("Неизвестная команда")
        except (ValueError, OSError) as error:
            print(f"[Ошибка] {error}")

if __name__ == "__main__":
    main()
