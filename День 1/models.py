from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class Choice:
    text: str
    next_scene: str
    req_item: Optional[str] = None
    req_stat: Dict[str, int] = field(default_factory=dict)
    give_item: Optional[str] = None
    stat_change: Dict[str, int] = field(default_factory=dict)

@dataclass
class Scene:
    id: str
    text: str
    is_ending: bool
    choices: List[Choice] = field(default_factory=list)

@dataclass
class PlayerState:
    current_scene_id: str
    stats: Dict[str, int] = field(default_factory=lambda: {"hp": 100})
    inventory: List[str] = field(default_factory=list)
