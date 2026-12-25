from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
import json


class QuestStatus(str, Enum):
    LOCKED = "locked"
    AVAILABLE = "available"
    ACTIVE = "active"
    COMPLETED = "completed"


@dataclass
class Objective:
    id: str
    description: str
    target: int = 1
    progress: int = 0

    def __post_init__(self):
        if not self.id.strip():
            raise ValueError("Objective id cannot be empty")
        if self.target < 1:
            raise ValueError("Objective target must be at least 1")
        if self.progress < 0:
            raise ValueError("Objective progress cannot be negative")
        self.progress = min(self.progress, self.target)

    @property
    def completed(self) -> bool:
        return self.progress >= self.target

    def add_progress(self, amount: int = 1) -> None:
        if amount < 1:
            raise ValueError("Progress amount must be positive")
        self.progress = min(self.target, self.progress + amount)


@dataclass
class Quest:
    id: str
    title: str
    description: str = ""
    objectives: list[Objective] = field(default_factory=list)
    prerequisites: list[str] = field(default_factory=list)
    rewards: dict[str, int] = field(default_factory=dict)
    status: QuestStatus = QuestStatus.LOCKED

    @property
    def completed(self) -> bool:
        return bool(self.objectives) and all(item.completed for item in self.objectives)


class QuestEngine:
    """Manage quest availability, progress, completion and rewards."""

    def __init__(self) -> None:
        self.quests: dict[str, Quest] = {}
        self.inventory: dict[str, int] = {}
        self.claimed_rewards: set[str] = set()

    def add_quest(self, quest: Quest) -> None:
        if not quest.id.strip():
            raise ValueError("Quest id cannot be empty")
        if quest.id in self.quests:
            raise ValueError(f"Quest already exists: {quest.id}")
        self.quests[quest.id] = quest
        self._refresh_availability()

    def start_quest(self, quest_id: str) -> Quest:
        quest = self._get(quest_id)
        self._refresh_availability()
        if quest.status == QuestStatus.LOCKED:
            raise ValueError(f"Quest '{quest_id}' is locked")
        if quest.status == QuestStatus.COMPLETED:
            raise ValueError(f"Quest '{quest_id}' is already completed")
        quest.status = QuestStatus.ACTIVE
        return quest

    def add_progress(self, quest_id: str, objective_id: str, amount: int = 1) -> Quest:
        quest = self._get(quest_id)
        if quest.status != QuestStatus.ACTIVE:
            raise ValueError("Start the quest before updating progress")
        objective = next((o for o in quest.objectives if o.id == objective_id), None)
        if objective is None:
            raise KeyError(f"Unknown objective '{objective_id}' in quest '{quest_id}'")
        objective.add_progress(amount)
        if quest.completed:
            quest.status = QuestStatus.COMPLETED
            self._grant_rewards(quest)
            self._refresh_availability()
        return quest

    def get_quest(self, quest_id: str) -> Quest:
        return self._get(quest_id)

    def list_quests(self) -> list[Quest]:
        self._refresh_availability()
        return list(self.quests.values())

    def save(self, path: str | Path) -> None:
        data = {
            "quests": [self._quest_to_dict(q) for q in self.quests.values()],
            "inventory": self.inventory,
            "claimed_rewards": sorted(self.claimed_rewards),
        }
        Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path) -> "QuestEngine":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        engine = cls()
        for raw in data.get("quests", []):
            quest = Quest(
                id=raw["id"], title=raw["title"], description=raw.get("description", ""),
                objectives=[Objective(**o) for o in raw.get("objectives", [])],
                prerequisites=raw.get("prerequisites", []), rewards=raw.get("rewards", {}),
                status=QuestStatus(raw.get("status", "locked")),
            )
            engine.quests[quest.id] = quest
        engine.inventory = {k: int(v) for k, v in data.get("inventory", {}).items()}
        engine.claimed_rewards = set(data.get("claimed_rewards", []))
        engine._refresh_availability()
        return engine

    def _get(self, quest_id: str) -> Quest:
        try:
            return self.quests[quest_id]
        except KeyError:
            raise KeyError(f"Quest not found: {quest_id}") from None

    def _refresh_availability(self) -> None:
        completed = {qid for qid, q in self.quests.items() if q.status == QuestStatus.COMPLETED}
        for quest in self.quests.values():
            if quest.status in (QuestStatus.ACTIVE, QuestStatus.COMPLETED):
                continue
            quest.status = (QuestStatus.AVAILABLE if all(p in completed for p in quest.prerequisites)
                            else QuestStatus.LOCKED)

    def _grant_rewards(self, quest: Quest) -> None:
        if quest.id in self.claimed_rewards:
            return
        for item, amount in quest.rewards.items():
            self.inventory[item] = self.inventory.get(item, 0) + int(amount)
        self.claimed_rewards.add(quest.id)

    @staticmethod
    def _quest_to_dict(q: Quest) -> dict:
        return {
            "id": q.id, "title": q.title, "description": q.description,
            "objectives": [{"id": o.id, "description": o.description,
                            "target": o.target, "progress": o.progress} for o in q.objectives],
            "prerequisites": q.prerequisites, "rewards": q.rewards, "status": q.status.value,
        }
