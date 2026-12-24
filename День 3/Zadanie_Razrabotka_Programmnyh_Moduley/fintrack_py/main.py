from storage import MemoryStorage
from modules.validator import validate_transaction
from modules.analytics import calculate_totals, expenses_by_category
from modules.exporter import export_to_csv, export_to_json


def run():
    db = MemoryStorage()
    while True:
        print("\n=== FinTrack ===")
        print("1. Добавить операцию | 2. Список | 3. Аналитика | 4. Экспорт | 0. Выход")
        cmd = input("Выбор: ").strip()

        if cmd == "1":
            title = input("Название: ").strip()
            try:
                amount = float(input("Сумма: ").strip())
            except ValueError:
                print("Ошибка: сумма должна быть числом.")
                continue
            category = input("Категория: ").strip()
            tx_type = input("Тип (income/expense): ").strip().lower()

            ok, msg = validate_transaction(title, amount, category, tx_type)
            if not ok:
                print(msg)
                continue

            db.add(title, amount, category, tx_type)
            print("Сохранено.")

        elif cmd == "2":
            items = db.get_all()
            if not items:
                print("Операций пока нет.")
            for t in items:
                print(f"[{t.id}] {t.tx_type.upper()}: {t.title} - {t.amount:.2f} ({t.category})")

        elif cmd == "3":
            items = db.get_all()
            totals = calculate_totals(items)
            by_cat = expenses_by_category(items)
            print(f"Доходы: {totals['income']:.2f}")
            print(f"Расходы: {totals['expense']:.2f}")
            print(f"Баланс: {totals['balance']:.2f}")
            if by_cat:
                print("Расходы по категориям:")
                for cat, total in by_cat.items():
                    print(f"  {cat}: {total:.2f}")
            else:
                print("Расходов по категориям нет.")

        elif cmd == "4":
            fmt = input("Формат (csv/json): ").strip().lower()
            filepath = input("Имя файла: ").strip()
            if not filepath:
                print("Ошибка: имя файла не может быть пустым.")
                continue
            items = db.get_all()
            try:
                if fmt == "csv":
                    export_to_csv(items, filepath)
                    print(f"Сохранено в {filepath}")
                elif fmt == "json":
                    export_to_json(items, filepath)
                    print(f"Сохранено в {filepath}")
                else:
                    print("Неизвестный формат. Выберите csv или json.")
            except OSError as e:
                print(f"Ошибка записи файла: {e}")

        elif cmd == "0":
            break


if __name__ == "__main__":
    run()
