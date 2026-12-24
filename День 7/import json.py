import sys
import json
import os
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')
sys.stdin.reconfigure(encoding='utf-8')

FILE_NAME = "users_data.json"


def load_data():
    """Загружает данные из файла. Если файла нет — возвращает пустой словарь."""
    if not os.path.exists(FILE_NAME):
        return {}
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}


def save_data(data):
    """Сохраняет словарь с данными в JSON-файл."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def user_session(username, data):
    """Меню работы конкретного пользователя."""
    while True:
        print(f"\n--- Личный кабинет: {username} ---")
        print("1. Добавить новую запись")
        print("2. Посмотреть все мои записи")
        print("3. Выйти из аккаунта")
        
        choice = input("Выберите действие (1-3): ").strip()
        
        if choice == "1":
            text = input("Введите ваш текст: ").strip()
            if text:
                timestamp = datetime.now().strftime("%d.%m.%Y %H:%M")
                data[username].append({"date": timestamp, "text": text})
                save_data(data)
                print("Запись успешно сохранена!")
            else:
                print("Нельзя сохранить пустой текст.")
                
        elif choice == "2":
            notes = data[username]
            if not notes:
                print("У вас пока нет сохранённых записей.")
            else:
                print(f"\nЗаписи пользователя {username}:")
                for i, note in enumerate(notes, 1):
                    print(f"{i}. [{note['date']}] {note['text']}")
                    
        elif choice == "3":
            print(f"Вы вышли из профиля {username}.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


def main():
    data = load_data()
    
    while True:
        print("\n=== ГЛАВНОЕ МЕНЮ ===")
        if data:
            print("Сохранённые пользователи:", ", ".join(data.keys()))
        else:
            print("Пока нет ни одного пользователя.")
            
        print("1. Войти или зарегистрироваться")
        print("2. Закрыть программу")
        
        choice = input("Выберите действие (1-2): ").strip()
        
        if choice == "1":
            username = input("Введите имя пользователя: ").strip()
            if not username:
                print("Имя не может быть пустым.")
                continue
                
            if username not in data:
                data[username] = []
                save_data(data)
                print(f"Создан новый профиль: {username}")
            else:
                print(f"С возвращением, {username}!")
                
            user_session(username, data)
            
        elif choice == "2":
            print("Программа завершена. Все данные сохранены.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


if __name__ == "__main__":
    main()
