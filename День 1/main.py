from scenario_loader import ScenarioLoader, ScenarioValidationError
from game_engine import GameEngine
from save_manager import SaveManager
from scenario_editor import ScenarioEditor

def play_game(path: str):
    try:
        start, scenes = ScenarioLoader.load_from_file(path)
    except Exception as e:
        print(f"Ошибка запуска: {e}")
        return
    engine = GameEngine(start, scenes)
    while True:
        v = engine.get_current_view()
        print(f"\n{'='*40}\nСтаты: {v['stats']} | Инвентарь: {v['inventory']}\n{'-'*40}\n{v['text']}\n{'-'*40}")
        if v["is_ending"]:
            print("КОНЕЦ ИГРЫ.")
            break
        for ch in v["choices"]:
            st = "" if ch["available"] else f" [ЗАБЛОКИРОВАНО: {ch['reason']}]"
            print(f"{ch['index']+1}. {ch['text']}{st}")
        cmd = input("\nВыбор (или S-сохр, L-загр, Q-выход): ").strip().lower()
        if cmd == 'q': break
        elif cmd == 's':
            SaveManager.save(engine.export_state())
            print("Сохранено!")
        elif cmd == 'l':
            try:
                engine.import_state(SaveManager.load())
                print("Загружено!")
            except Exception as e: print(f"Ошибка: {e}")
        elif cmd.isdigit() and not engine.make_choice(int(cmd)-1):
            print("Недоступно!")

if __name__ == "__main__":
    while True:
        c = input("\n1. Играть | 2. Свой файл | 3. Редактор | 0. Выход: ").strip()
        if c == "1": play_game("data/quest.json")
        elif c == "2": play_game(input("Путь: ").strip())
        elif c == "3": ScenarioEditor.run()
        elif c == "0": break
