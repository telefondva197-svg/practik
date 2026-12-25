import json
from pathlib import Path
from dataclasses import asdict, dataclass
@dataclass
class Task:
    id:int
    title:str
    priority:int
    tags:list[str]
    completed:bool=False
class TaskManager:
    """Менеджер задач с индексами и отложенной записью."""
    def __init__(self,path=None,auto_save=True):
        self.path=Path(path) if path else None
        self.auto_save=auto_save
        self.tasks={}
        self.tag_index={}
        self.dirty=False
    def add_task(self,title,priority,task_id,tags=()):
        if task_id in self.tasks: raise ValueError("duplicate task id")
        if not title.strip() or priority<1: raise ValueError("invalid task")
        task=Task(task_id,title,priority,sorted(set(tags)))
        self.tasks[task_id]=task
        for tag in task.tags: self.tag_index.setdefault(tag,set()).add(task_id)
        self._changed()
        return task
    def get_task(self,task_id): return self.tasks.get(task_id)
    def update_status(self,task_id,completed):
        task=self.tasks.get(task_id)
        if task is None: return False
        task.completed=completed; self._changed(); return True
    def complete_task(self,task_id): return self.update_status(task_id,True)
    def remove_task(self,task_id):
        task=self.tasks.pop(task_id,None)
        if task is None: return False
        for tag in task.tags:
            ids=self.tag_index.get(tag,set()); ids.discard(task_id)
            if not ids: self.tag_index.pop(tag,None)
        self._changed(); return True
    def find_by_tag(self,tag):
        return [self.tasks[i] for i in self.tag_index.get(tag,set()) if i in self.tasks]
    def _changed(self):
        self.dirty=True
        if self.auto_save: self.flush()
    def flush(self):
        if not self.dirty or self.path is None: self.dirty=False; return
        self.path.parent.mkdir(parents=True,exist_ok=True)
        tmp=self.path.with_suffix(self.path.suffix+".tmp")
        tmp.write_text(json.dumps([asdict(t) for t in self.tasks.values()],ensure_ascii=False),encoding="utf-8")
        tmp.replace(self.path); self.dirty=False
    def load(self):
        if not self.path or not self.path.exists(): return
        self.tasks.clear(); self.tag_index.clear()
        for row in json.loads(self.path.read_text(encoding="utf-8")):
            t=Task(**row); self.tasks[t.id]=t
            for tag in t.tags: self.tag_index.setdefault(tag,set()).add(t.id)
        self.dirty=False
