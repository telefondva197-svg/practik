from taskflow.manager import TaskManager

def test_add_and_complete() -> None:
    manager = TaskManager()
    task = manager.add("Write tests", 2)
    assert task.task_id == 1
    assert manager.complete(1)
    assert manager.list_all()[0].completed

def test_delete_and_missing_id() -> None:
    manager = TaskManager()
    manager.add("Temporary", 1)
    assert manager.remove(1)
    assert not manager.remove(1)

def test_invalid_task() -> None:
    manager = TaskManager()
    try:
        manager.add(" ", 0)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid task must be rejected")
