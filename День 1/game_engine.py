from models import Scene, Choice, PlayerState

class GameEngine:
    def __init__(self, start_scene: str, scenes: dict):
        self.scenes = scenes
        self.state = PlayerState(current_scene_id=start_scene)

    def is_choice_available(self, choice: Choice):
        if choice.req_item and choice.req_item not in self.state.inventory:
            return False, f"Нужен предмет: {choice.req_item}"
        for stat, min_val in choice.req_stat.items():
            if self.state.stats.get(stat, 0) < min_val:
                return False, f"Нужно {stat} >= {min_val}"
        return True, ""

    def get_current_view(self):
        scene = self.scenes[self.state.current_scene_id]
        choices_view = [{"index": i, "text": c.text, "available": self.is_choice_available(c)[0], "reason": self.is_choice_available(c)[1]} for i, c in enumerate(scene.choices)]
        return {"text": scene.text, "is_ending": scene.is_ending, "stats": self.state.stats.copy(), "inventory": list(self.state.inventory), "choices": choices_view}

    def make_choice(self, idx: int) -> bool:
        scene = self.scenes[self.state.current_scene_id]
        if idx < 0 or idx >= len(scene.choices) or not self.is_choice_available(scene.choices[idx])[0]:
            return False
        ch = scene.choices[idx]
        if ch.give_item and ch.give_item not in self.state.inventory:
            self.state.inventory.append(ch.give_item)
        for s, d in ch.stat_change.items():
            self.state.stats[s] = self.state.stats.get(s, 0) + d
        self.state.current_scene_id = ch.next_scene
        return True

    def export_state(self):
        return {"current_scene_id": self.state.current_scene_id, "stats": self.state.stats, "inventory": self.state.inventory}

    def import_state(self, data: dict):
        if data["current_scene_id"] not in self.scenes:
            raise ValueError("Неподходящее сохранение.")
        self.state = PlayerState(data["current_scene_id"], data["stats"], data["inventory"])
