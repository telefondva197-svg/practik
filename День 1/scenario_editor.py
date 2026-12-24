import json
from scenario_loader import ScenarioLoader, ScenarioValidationError

class ScenarioEditor:
    @staticmethod
    def run():
        print("\n--- РЕДАКТОР ---")
        start_scene = input("ID стартовой сцены: ").strip()
        scenes = {}
        while True:
            s_id = input("\nID сцены (или 'готово'): ").strip()
            if s_id.lower() == 'готово': break
            text = input("Текст сцены: ").strip()
            is_end = input("Финальная? (да/нет): ").strip().lower() == 'да'
            choices = []
            if not is_end:
                while True:
                    c_text = input("  Вариант выбора (Enter - стоп): ").strip()
                    if not c_text: break
                    choices.append({
                        "text": c_text,
                        "next_scene": input("  ID следующей сцены: ").strip(),
                        "req_item": input("  Нужен предмет (Enter - нет): ").strip() or None,
                        "give_item": input("  Дать предмет (Enter - нет): ").strip() or None
                    })
            scenes[s_id] = {"text": text, "is_ending": is_end, "choices": choices}
        data = {"start_scene": start_scene, "scenes": scenes}
        try:
            ScenarioLoader.parse_and_validate(data)
            fname = input("Имя файла (например data/my.json): ").strip()
            with open(fname, 'w', encoding='utf-8') as f: json.dump(data, f, ensure_ascii=False, indent=2)
            print("Сохранено!")
        except ScenarioValidationError as e:
            print(f"Ошибка валидации: {e}")
