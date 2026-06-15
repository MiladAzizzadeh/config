"""Simple Todo CLI — run with python -m todo_cli.cli."""

import argparse

from todo_cli.tasks import add_task, delete_task, list_tasks, mark_done


def main() -> None:
    """Parse CLI arguments and run add, list, done, or delete commands."""
    parser = argparse.ArgumentParser(description="Todo CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    add_parser = sub.add_parser("add", help="افزودن تسک")
    add_parser.add_argument("title", help="عنوان تسک")

    sub.add_parser("list", help="لیست تسک‌ها")

    done_parser = sub.add_parser("done", help="علامت‌زدن تسک به done")
    done_parser.add_argument("task_id", type=int, help="شناسه تسک")

    delete_parser = sub.add_parser("delete", help="حذف تسک")
    delete_parser.add_argument("task_id", type=int, help="شناسه تسک")

    args = parser.parse_args()

    if args.command == "add":
        try:
            task = add_task(args.title)
        except ValueError as exc:
            print(f"خطا: {exc}")
            return
        print(f"اضافه شد: [{task['id']}] {task['title']}")
    elif args.command == "list":
        tasks = list_tasks()
        if not tasks:
            print("تسکی نیست.")
            return
        for task in tasks:
            status = "✓" if task["done"] else " "
            print(f"[{task['id']}] {status} {task['title']}")
    elif args.command == "done":
        if mark_done(args.task_id):
            print(f"تسک {args.task_id} انجام شد.")
        else:
            print(f"تسک {args.task_id} پیدا نشد.")
    elif args.command == "delete":
        if delete_task(args.task_id):
            print(f"تسک {args.task_id} حذف شد.")
        else:
            print(f"تسک {args.task_id} پیدا نشد.")


if __name__ == "__main__":
    main()
