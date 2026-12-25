import json

class SaveManager:
    @staticmethod
    def save(data: dict, path: str = "data/save.json"):
        with open(path, 'w', encoding='utf-8') as f: json.dump(data, f, ensure_ascii=False, indent=2)

    @staticmethod
    def load(path: str = "data/save.json") -> dict:
        with open(path, 'r', encoding='utf-8') as f: return json.load(f)
