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


@pytest.mark.parametrize("method_name", ["delete_task", "update_task_title", "save_to_json", "load_from_json"])
def test_unfinished_methods_raise_not_implemented(method_name: str) -> None:
    service = TaskService()
    method = getattr(service, method_name)

    with pytest.raises(NotImplementedError):
        if method_name in {"delete_task", "load_from_json", "save_to_json"}:
            method(1 if method_name == "delete_task" else "tasks.json")
        else:
            method(1, "updated")
