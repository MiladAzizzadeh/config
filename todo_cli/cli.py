"""Simple Todo CLI — run with python -m todo_cli.cli."""

import argparse

from todo_cli.tasks import (
    MAX_PRIORITY,
    MIN_PRIORITY,
    add_task,
    delete_task,
    list_tasks,
    mark_done,
    rename_task,
    set_priority,
)


def main() -> None:
    """Parse CLI arguments and run add, list, done, delete, priority, or rename commands."""
    parser = argparse.ArgumentParser(description="Todo CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    add_parser = sub.add_parser("add", help="افزودن تسک")
    add_parser.add_argument("title", help="عنوان تسک")
    add_parser.add_argument(
        "--priority",
        "-p",
        type=int,
        default=3,
        help=f"اولویت تسک ({MIN_PRIORITY} کم — {MAX_PRIORITY} زیاد)",
    )

    list_parser = sub.add_parser("list", help="لیست تسک‌ها")
    list_filter = list_parser.add_mutually_exclusive_group()
    list_filter.add_argument("--pending", action="store_true", help="فقط تسک‌های باز")
    list_filter.add_argument("--done", action="store_true", help="فقط تسک‌های انجام‌شده")

    done_parser = sub.add_parser("done", help="علامت‌زدن تسک به done")
    done_parser.add_argument("task_id", type=int, help="شناسه تسک")

    priority_parser = sub.add_parser("priority", help="تغییر اولویت تسک")
    priority_parser.add_argument("task_id", type=int, help="شناسه تسک")
    priority_parser.add_argument(
        "priority",
        type=int,
        help=f"اولویت جدید ({MIN_PRIORITY} کم — {MAX_PRIORITY} زیاد)",
    )

    delete_parser = sub.add_parser("delete", help="حذف تسک")
    delete_parser.add_argument("task_id", type=int, help="شناسه تسک")

    rename_parser = sub.add_parser("rename", help="تغییر نام تسک")
    rename_parser.add_argument("task_id", type=int, help="شناسه تسک")
    rename_parser.add_argument("title", help="عنوان جدید")

    args = parser.parse_args()

    if args.command == "add":
        try:
            task = add_task(args.title, priority=args.priority)
        except ValueError as exc:
            print(f"خطا: {exc}")
            return
        print(f"اضافه شد: [{task['id']}] P{task['priority']} {task['title']}")
    elif args.command == "list":
        if args.pending:
            status = "pending"
        elif args.done:
            status = "done"
        else:
            status = "all"
        tasks = list_tasks(status=status)
        if not tasks:
            print("تسکی نیست.")
            return
        for task in tasks:
            status = "✓" if task["done"] else " "
            print(f"[{task['id']}] P{task['priority']} {status} {task['title']}")
    elif args.command == "done":
        if mark_done(args.task_id):
            print(f"تسک {args.task_id} انجام شد.")
        else:
            print(f"تسک {args.task_id} پیدا نشد.")
    elif args.command == "priority":
        try:
            updated = set_priority(args.task_id, args.priority)
        except ValueError as exc:
            print(f"خطا: {exc}")
            return
        if updated:
            print(f"اولویت تسک {args.task_id} به {args.priority} تغییر کرد.")
        else:
            print(f"تسک {args.task_id} پیدا نشد.")
    elif args.command == "delete":
        if delete_task(args.task_id):
            print(f"تسک {args.task_id} حذف شد.")
        else:
            print(f"تسک {args.task_id} پیدا نشد.")
    elif args.command == "rename":
        try:
            updated = rename_task(args.task_id, args.title)
        except ValueError as exc:
            print(f"خطا: {exc}")
            return
        if updated:
            print(f"نام تسک {args.task_id} تغییر کرد.")
        else:
            print(f"تسک {args.task_id} پیدا نشد.")


if __name__ == "__main__":
    main()
