# خلاصه جلسه — ۱۷ ژوئن ۲۰۲۶

## ۱. بررسی `todo_cli/`

**وضعیت کلی:** پکیج برای merge آماده است. منطق اصلی در `tasks.py` تمیز، تایپ‌شده و با ۳۰ تست پوشش داده شده است.

**نقاط قوت:**
- لایه دامنه (`tasks.py`) با validation، sort بر اساس priority، و copy دفاعی
- جداسازی تمیز بین CLI، منوی تعاملی، و MCP server
- docstring انگلیسی و type hint در فایل‌های اصلی

**یافته‌های review (بدون blocker):**
- فرمت پاسخ MCP ناهمگون (JSON برای add/list، متن ساده برای بقیه)
- نبود تست CLI
- exit code صفر در خطاهای `cli.py`
- تشخیص خطا در `full.py` با `str(exc).startswith(...)` شکننده است

**تست‌ها:** `.venv/bin/pytest todo_cli/ -v` — **۳۰ passed**

---

## ۲. ۵ کامیت آخر `master` — [MiladAzizzadeh/Batman](https://github.com/MiladAzizzadeh/Batman)

| SHA (کوتاه) | تاریخ | پیام |
|-------------|-------|------|
| `1f4a5fd` | 2023-01-28 | Create build.yml |
| `4001b48` | 2021-09-22 | update README.md |
| `cf82eae` | 2021-09-22 | add README.md |
| `6fa3e80` | 2021-09-22 | implement detail feature |
| `0bdc26c` | 2021-09-22 | implement main feature |

---

## ۳. تسک‌های SQLite (`data/todos.db`)

**قبل از تغییر:**

| id | title | done | priority |
|----|-------|------|----------|
| 1 | خرید مواد غذایی | خیر | 4 |
| 2 | تماس با دکتر | خیر | 5 |
| 3 | پاسخ به ایمیل‌ها | بله | 2 |

**تسک اضافه‌شده:** `نوشتن گزارش sandbox` (id: 4, priority: 3, done: خیر)

**لیست نهایی (مرتب‌شده):**

| id | title | done | priority |
|----|-------|------|----------|
| 2 | تماس با دکتر | خیر | 5 |
| 1 | خرید مواد غذایی | خیر | 4 |
| 4 | نوشتن گزارش sandbox | خیر | 3 |
| 3 | پاسخ به ایمیل‌ها | بله | 2 |

---

## ۴. تسک‌های حافظه (MCP `todo`)

**قبل از تغییر:** لیست خالی `[]`

**تسک اضافه‌شده:** `بررسی todo_cli و تهیه خلاصه` (id: 1, priority: 3, done: false)

**لیست نهایی:**

| id | title | done | priority |
|----|-------|------|----------|
| 1 | بررسی todo_cli و تهیه خلاصه | false | 3 |

---

## ۵. اقدامات انجام‌شده

- [x] Review `todo_cli/` با todo-reviewer
- [x] دریافت ۵ کامیت آخر Batman از GitHub MCP
- [x] لیست و افزودن تسک در SQLite
- [x] لیست و افزودن تسک در حافظه (MCP)
- [x] اجرای همه تست‌های `todo_cli/` (۳۰ passed)
- [x] تهیه این خلاصه در `sandbox/`
