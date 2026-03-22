from __future__ import annotations

import argparse
from pathlib import Path

from .service import TaskService


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agent-demo", description="Tiny task CLI")
    parser.add_argument("--data-file", metavar="FILE", help="JSON file for persistent storage")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Create a new task")
    add.add_argument("title", help="Task title")

    list_cmd = sub.add_parser("list", help="List tasks")
    list_cmd.add_argument("--status", choices=["all", "open", "done"], default="all")

    done = sub.add_parser("done", help="Mark task as done")
    done.add_argument("task_id", type=int)

    sub.add_parser("stats", help="Show task stats")

    delete = sub.add_parser("delete", help="Delete a task")
    delete.add_argument("task_id", type=int)

    rename = sub.add_parser("rename", help="Rename a task")
    rename.add_argument("task_id", type=int)
    rename.add_argument("title", help="New task title")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    service = TaskService()

    data_file = Path(args.data_file) if args.data_file else None
    if data_file and data_file.exists():
        service.load_from_json(data_file)

    if args.command == "add":
        task = service.create_task(args.title)
        print(f"created #{task.id}: {task.title}")

    elif args.command == "list":
        tasks = service.list_tasks(args.status)
        for t in tasks:
            mark = "x" if t.done else " "
            print(f"[{mark}] #{t.id} {t.title}")

    elif args.command == "done":
        try:
            task = service.complete_task(args.task_id)
        except KeyError as exc:
            print(str(exc))
            return 1
        print(f"done #{task.id}: {task.title}")

    elif args.command == "stats":
        stats = service.stats()
        print(f"total={stats['total']} open={stats['open']} done={stats['done']}")

    elif args.command == "delete":
        try:
            service.delete_task(args.task_id)
        except KeyError as exc:
            print(str(exc))
            return 1
        print(f"deleted #{args.task_id}")

    elif args.command == "rename":
        try:
            task = service.update_task_title(args.task_id, args.title)
        except (KeyError, ValueError) as exc:
            print(str(exc))
            return 1
        print(f"renamed #{task.id}: {task.title}")

    else:
        return 1

    if data_file:
        service.save_to_json(data_file)

    return 0
