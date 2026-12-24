from storage import MemoryStorage
import modules.validator
import modules.analytics
import modules.exporter

# TODO: Импортировать функции из modules.validator, modules.analytics, modules.exporter

def run():
    db = MemoryStorage()

while True:
    print("=== FinTrack ===")
    print("1. Добавить операцию | 2. Список | 3. Аналитика | 4. Экспорт | 0. Выход")
    cmd = input("Выбор: ").strip()

    if cmd == "1":
#=====================================================================================================================
        while True:
            try:
                title = input("Название: ")
                amount = float(input("Сумма: "))
                category = input("Категория: ")
                tx_type = input("Тип (income/expense): ")

                if tx_type is not ("income", "expense"):
                    print("переделывай")
                    break  
                
            except ValueError:
                print("переделывай")
#=====================================================================================================================
        db.add(title, amount, category, tx_type)
        print("Сохранено.")

    elif cmd == "2":
        for t in db.get_all():
            print(f"[{t.id}] {t.tx_type.upper()}: {t.title} — {t.amount:.2f} ({t.category})")

    elif cmd == "3":
        pass # TODO: Вызвать модуль analytics
    elif cmd == "4":
        pass # TODO: Вызвать модуль exporter
    elif cmd == "0":
        break

if __name__ == "__main__":
    run()
