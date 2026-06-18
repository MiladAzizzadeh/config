"""Interactive Todo CLI with a text menu."""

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
    """Run the interactive add/list/done/delete/priority/rename/exit menu loop."""
    while True:
        print("1. افزودن تسک")
        print("2. لیست تسک‌ها")
        print("3. علامت‌زدن تسک به انجام‌شده")
        print("4. حذف تسک")
        print("5. تغییر اولویت تسک")
        print("6. تغییر نام تسک")
        print("7. خروج")
        choice = input("انتخاب کنید: ")
        if choice == "1":
            try:
                title = input("عنوان تسک: ")
                priority_input = input(
                    f"اولویت ({MIN_PRIORITY} کم — {MAX_PRIORITY} زیاد، Enter برای 3): "
                )
                priority = int(priority_input) if priority_input.strip() else 3
                add_task(title, priority=priority)
            except ValueError as exc:
                print(f"خطا: {exc}")
        elif choice == "2":
            print("1. همه")
            print("2. فقط باز")
            print("3. فقط انجام‌شده")
            filter_choice = input("فیلتر لیست: ")
            if filter_choice == "2":
                status = "pending"
            elif filter_choice == "3":
                status = "done"
            else:
                status = "all"
            tasks = list_tasks(status=status)
            if not tasks:
                print("تسکی نیست.")
            else:
                for task in tasks:
                    status = "✓" if task["done"] else " "
                    print(f"[{task['id']}] P{task['priority']} {status} {task['title']}")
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
            try:
                task_id = int(input("شناسه تسک: "))
                priority = int(input(f"اولویت جدید ({MIN_PRIORITY}-{MAX_PRIORITY}): "))
                if set_priority(task_id, priority):
                    print(f"اولویت تسک {task_id} به {priority} تغییر کرد.")
                else:
                    print(f"تسک {task_id} پیدا نشد.")
            except ValueError as exc:
                if str(exc).startswith("priority must be"):
                    print(f"خطا: {exc}")
                else:
                    print("ورودی نامعتبر است.")
        elif choice == "6":
            try:
                task_id = int(input("شناسه تسک: "))
                title = input("عنوان جدید: ")
                if rename_task(task_id, title):
                    print(f"نام تسک {task_id} تغییر کرد.")
                else:
                    print(f"تسک {task_id} پیدا نشد.")
            except ValueError as exc:
                if str(exc).startswith("title must not"):
                    print(f"خطا: {exc}")
                else:
                    print("ورودی نامعتبر است.")
        elif choice == "7":
            break
        else:
            print("انتخاب نامعتبر است.")


if __name__ == "__main__":
    main()
