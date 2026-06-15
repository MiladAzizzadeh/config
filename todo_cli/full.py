"""Interactive Todo CLI with a text menu."""

from todo_cli.tasks import add_task, delete_task, list_tasks, mark_done


def main() -> None:
    """Run the interactive add/list/done/delete/exit menu loop."""
    while True:
        print("1. افزودن تسک")
        print("2. لیست تسک‌ها")
        print("3. علامت‌زدن تسک به انجام‌شده")
        print("4. حذف تسک")
        print("5. خروج")
        choice = input("انتخاب کنید: ")
        if choice == "1":
            try:
                add_task(input("عنوان تسک: "))
            except ValueError as exc:
                print(f"خطا: {exc}")
        elif choice == "2":
            tasks = list_tasks()
            if not tasks:
                print("تسکی نیست.")
            else:
                for task in tasks:
                    status = "✓" if task["done"] else " "
                    print(f"[{task['id']}] {status} {task['title']}")
        elif choice == "3":
            try:
                task_id = int(input("شناسه تسک: "))
                if mark_done(task_id):
                    print(f"تسک {task_id} انجام شد.")
                else:
                    print(f"تسک {task_id} پیدا نشد.")
            except ValueError:
                print("شناسه نامعتبر است.")
        elif choice == "4":
            try:
                task_id = int(input("شناسه تسک: "))
                if delete_task(task_id):
                    print(f"تسک {task_id} حذف شد.")
                else:
                    print(f"تسک {task_id} پیدا نشد.")
            except ValueError:
                print("شناسه نامعتبر است.")
        elif choice == "5":
            break
        else:
            print("انتخاب نامعتبر است.")


if __name__ == "__main__":
    main()
