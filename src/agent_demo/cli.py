from __future__ import annotations

import argparse

from .service import TaskService


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agent-demo", description="Tiny task CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Create a new task")
    add.add_argument("title", help="Task title")

    list_cmd = sub.add_parser("list", help="List tasks")
    list_cmd.add_argument("--status", choices=["all", "open", "done"], default="all")

    done = sub.add_parser("done", help="Mark task as done")
    done.add_argument("task_id", type=int)

    sub.add_parser("stats", help="Show task stats")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    service = TaskService()

    if args.command == "add":
        task = service.create_task(args.title)
        print(f"created #{task.id}: {task.title}")
        return 0

    if args.command == "list":
        tasks = service.list_tasks(args.status)
        for t in tasks:
            mark = "x" if t.done else " "
            print(f"[{mark}] #{t.id} {t.title}")
        return 0

    if args.command == "done":
        try:
            task = service.complete_task(args.task_id)
        except KeyError as exc:
            print(str(exc))
            return 1
        print(f"done #{task.id}: {task.title}")
        return 0

    if args.command == "stats":
        stats = service.stats()
        print(f"total={stats['total']} open={stats['open']} done={stats['done']}")
        return 0

    return 1
