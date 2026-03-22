from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from .models import Task


class TaskService:
    """Application service for task workflows.

    This class is intentionally simple and incomplete by design, so it can be
    extended by contributors/agents over time.
    """

    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id = 1

    def create_task(self, title: str, tags: list[str] | None = None) -> Task:
        title = title.strip()
        if not title:
            raise ValueError("title cannot be empty")

        task = Task(id=self._next_id, title=title, tags=tags or [])
        self._tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self, status: str = "all") -> list[Task]:
        if status not in {"all", "open", "done"}:
            raise ValueError("status must be one of: all, open, done")

        if status == "all":
            return list(self._tasks)
        if status == "open":
            return [task for task in self._tasks if not task.done]
        return [task for task in self._tasks if task.done]

    def complete_task(self, task_id: int) -> Task:
        task = self._find_by_id(task_id)
        if task is None:
            raise KeyError(f"task {task_id} not found")
        task.mark_done()
        return task

    def stats(self) -> dict[str, int]:
        total = len(self._tasks)
        done = sum(1 for t in self._tasks if t.done)
        open_count = total - done
        return {"total": total, "open": open_count, "done": done}

    # ---- intentionally unfinished API surface ----

    def delete_task(self, task_id: int) -> None:
        """Delete a task by ID (future feature)."""
        raise NotImplementedError("delete_task() will be implemented later")

    def update_task_title(self, task_id: int, new_title: str) -> Task:
        """Update task title (future feature)."""
        raise NotImplementedError("update_task_title() will be implemented later")

    def save_to_json(self, path: str | Path) -> None:
        """Persist task data to JSON (future feature)."""
        raise NotImplementedError("save_to_json() will be implemented later")

    def load_from_json(self, path: str | Path) -> None:
        """Load task data from JSON (future feature)."""
        raise NotImplementedError("load_from_json() will be implemented later")

    # ---- internal helpers ----

    def _find_by_id(self, task_id: int) -> Task | None:
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def _debug_dump(self) -> list[dict]:
        """Debug helper that can be used by future tooling."""
        return [asdict(t) for t in self._tasks]
