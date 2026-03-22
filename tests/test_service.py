import json
import pytest

from agent_demo.service import TaskService


def test_create_and_list_open_tasks() -> None:
    service = TaskService()

    first = service.create_task("write docs")
    second = service.create_task("add CI")

    tasks = service.list_tasks("open")
    assert [t.id for t in tasks] == [first.id, second.id]
    assert all(not t.done for t in tasks)


def test_complete_task_moves_it_to_done() -> None:
    service = TaskService()
    task = service.create_task("finish README")

    service.complete_task(task.id)

    open_tasks = service.list_tasks("open")
    done_tasks = service.list_tasks("done")

    assert open_tasks == []
    assert [t.id for t in done_tasks] == [task.id]


def test_stats_are_reported() -> None:
    service = TaskService()
    t1 = service.create_task("a")
    service.create_task("b")
    service.complete_task(t1.id)

    assert service.stats() == {"total": 2, "open": 1, "done": 1}


def test_delete_task_removes_it() -> None:
    service = TaskService()
    task = service.create_task("to delete")
    service.delete_task(task.id)
    assert service.list_tasks() == []


def test_delete_task_raises_for_missing_id() -> None:
    service = TaskService()
    with pytest.raises(KeyError):
        service.delete_task(999)


def test_update_task_title_changes_title() -> None:
    service = TaskService()
    task = service.create_task("old title")
    updated = service.update_task_title(task.id, "new title")
    assert updated.title == "new title"
    assert service.list_tasks()[0].title == "new title"


def test_update_task_title_raises_for_missing_id() -> None:
    service = TaskService()
    with pytest.raises(KeyError):
        service.update_task_title(999, "title")


def test_update_task_title_raises_for_empty_title() -> None:
    service = TaskService()
    task = service.create_task("original")
    with pytest.raises(ValueError):
        service.update_task_title(task.id, "  ")


def test_save_and_load_json_roundtrip(tmp_path) -> None:
    service = TaskService()
    t1 = service.create_task("task one", tags=["a"])
    service.create_task("task two")
    service.complete_task(t1.id)

    path = tmp_path / "tasks.json"
    service.save_to_json(path)

    service2 = TaskService()
    service2.load_from_json(path)

    tasks = service2.list_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "task one"
    assert tasks[0].done is True
    assert tasks[0].tags == ["a"]
    assert tasks[1].title == "task two"
    assert tasks[1].done is False


def test_save_to_json_creates_valid_json(tmp_path) -> None:
    service = TaskService()
    service.create_task("check json")
    path = tmp_path / "out.json"
    service.save_to_json(path)
    data = json.loads(path.read_text())
    assert "tasks" in data
    assert "next_id" in data


def test_load_from_json_restores_next_id(tmp_path) -> None:
    service = TaskService()
    service.create_task("first")
    service.create_task("second")
    path = tmp_path / "tasks.json"
    service.save_to_json(path)

    service2 = TaskService()
    service2.load_from_json(path)
    new_task = service2.create_task("third")
    assert new_task.id == 3
