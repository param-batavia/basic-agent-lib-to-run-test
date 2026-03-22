from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, UTC


@dataclass(slots=True)
class Task:
    """Represents a single task in the system."""

    id: int
    title: str
    done: bool = False
    tags: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def mark_done(self) -> None:
        self.done = True
