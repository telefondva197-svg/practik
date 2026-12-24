from taskflow.manager import TaskManager

def main() -> None:
    tm = TaskManager()

    print("-- Невалидные данные --")
    for args in [("ab", 2), ("Нормальная задача", 9), ("   ", 1)]:
        print(args, "->", tm.add_task(*args))
    print("В коллекции после ошибок:", len(tm.get_all_tasks()))

    print("\n-- Валидные данные --")
    print(tm.add_task("Купить молоко", 2, ["home", "shopping"]))
    print(tm.add_task("Сдать отчёт", 1, ["work"]))
    print(tm.add_task("Позвонить маме", 4))

    print("\n-- CRUD --")
    print("complete 1:", tm.complete_task(1))
    print("complete 99:", tm.complete_task(99))
    print("delete 2:", tm.delete_task(2))

    print("\n-- Поиск по приоритету 4 --")
    print([t.title for t in tm.get_by_priority(4)])

    print("\n-- ДЗ: поиск по подстроке 'МОЛО' --")
    print([t.title for t in tm.search_by_title("МОЛО")])

    print("\n-- ДЗ: статистика --")
    print(tm.stats())

if __name__ == "__main__":
    main()