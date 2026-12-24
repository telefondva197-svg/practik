import json
from models import Scene, Choice

class ScenarioValidationError(Exception):
    pass

class ScenarioLoader:
    @staticmethod
    def load_from_file(filepath: str):
        with open(filepath, 'r', encoding='utf-8') as f:
            return ScenarioLoader.parse_and_validate(json.load(f))

    @staticmethod
    def parse_and_validate(data: dict):
        if "start_scene" not in data or "scenes" not in data:
            raise ScenarioValidationError("Нет обязательных полей start_scene или scenes.")
        start_scene, raw_scenes = data["start_scene"], data["scenes"]
        if start_scene not in raw_scenes:
            raise ScenarioValidationError(f"Стартовая сцена '{start_scene}' не найдена.")
        scenes, has_ending = {}, False
        for s_id, s_data in raw_scenes.items():
            choices = [Choice(c["text"], c["next_scene"], c.get("req_item"), c.get("req_stat", {}), c.get("give_item"), c.get("stat_change", {})) for c in s_data.get("choices", [])]
            is_end = s_data.get("is_ending", False)
            if is_end: has_ending = True
            if not is_end and not choices:
                raise ScenarioValidationError(f"Тупик: у сцены '{s_id}' нет выборов.")
            scenes[s_id] = Scene(s_id, s_data["text"], is_end, choices)
        if not has_ending:
            raise ScenarioValidationError("Нет финальной сцены (is_ending: true).")
        for scene in scenes.values():
            for ch in scene.choices:
                if ch.next_scene not in scenes:
                    raise ScenarioValidationError(f"Битая ссылка в '{scene.id}' -> '{ch.next_scene}'.")
        return start_scene, scenes
