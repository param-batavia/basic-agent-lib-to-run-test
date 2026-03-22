from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime, UTC
from pathlib import Path

from .models import Task


class TaskService:
    """Application service for task workflows."""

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

    def delete_task(self, task_id: int) -> None:
        """Delete a task by ID."""
        task = self._find_by_id(task_id)
        if task is None:
            raise KeyError(f"task {task_id} not found")
        self._tasks.remove(task)

    def update_task_title(self, task_id: int, new_title: str) -> Task:
        """Update the title of an existing task."""
        new_title = new_title.strip()
        if not new_title:
            raise ValueError("title cannot be empty")
        task = self._find_by_id(task_id)
        if task is None:
            raise KeyError(f"task {task_id} not found")
        task.title = new_title
        return task

    def save_to_json(self, path: str | Path) -> None:
        """Persist task data to a JSON file."""
        data = {
            "next_id": self._next_id,
            "tasks": [
                {**asdict(t), "created_at": t.created_at.isoformat()}
                for t in self._tasks
            ],
        }
        Path(path).write_text(json.dumps(data, indent=2))

    def load_from_json(self, path: str | Path) -> None:
        """Load task data from a JSON file, replacing current state."""
        raw = json.loads(Path(path).read_text())
        self._tasks = [
            Task(
                id=t["id"],
                title=t["title"],
                done=t["done"],
                tags=t["tags"],
                created_at=datetime.fromisoformat(t["created_at"]),
            )
            for t in raw["tasks"]
        ]
        self._next_id = raw["next_id"]

    # ---- internal helpers ----

    def _find_by_id(self, task_id: int) -> Task | None:
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def _debug_dump(self) -> list[dict]:
        """Debug helper that can be used by future tooling."""
        return [asdict(t) for t in self._tasks]
