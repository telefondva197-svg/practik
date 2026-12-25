from dataclasses import dataclass, field

@dataclass
class Task:
    id: int
    title: str
    priority: int
    is_done: bool = False
    tags: list[str] = field(default_factory=list)
