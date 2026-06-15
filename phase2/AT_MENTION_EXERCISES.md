# فاز ۲ — تمرین @-mention

پروژه `todo_cli/` را بسازید و این تمرین‌ها را **به ترتیب** در Chat/Agent انجام دهید.

## قانون طلایی

هرچه زمینه دقیق‌تر باشد، خروجی بهتر است.

- ضعیف: «باگ را درست کن»
- قوی: «در `@todo_cli/tasks.py` تابع `list_tasks` خروجی اشتباه می‌دهد، درستش کن»

---

## تمرین‌ها

| # | نوع mention | prompt |
|---|-------------|--------|
| 1 | `@todo_cli/tasks.py` | تابع add_task چه کاری می‌کند؟ فایل را تغییر نده. |
| 2 | `@todo_cli/tests/` | چند تست داریم و چه چیزی را تست می‌کنند؟ |
| 3 | `@codebase` | ساختار todo_cli چیست؟ |
| 4 | بدون mention | همان سوال تمرین ۳ — تفاوت پاسخ را مقایسه کن. |
| 5 | `@codebase` + `@todo_cli/tasks.py` | باگ mark_done را پیدا کن (تست fail می‌دهد). |

---

## تمرین Agent پیشرفته

### Queue
در حین کار Agent روی تست‌ها:
1. پیام بعدی را تایپ کن → `Enter` (صف)
2. یا `Ctrl+Enter` (فوری — interrupt)

**مثال صف:** «بعد از سبز شدن تست‌ها، docstring به tasks.py اضافه کن»

### Checkpoints
1. Agent تغییرات می‌دهد → checkpoint در timeline چت
2. روی checkpoint کلیک → preview
3. Restore Checkpoint → undo بدون Git

**تمرین:** بعد از fix تست‌ها، یک checkpoint قدیمی را restore کن.

### تست سبز کردن
```
@todo_cli/tests/ تست‌های fail را سبز کن
```

### اجرای CLI
```
.venv/bin/python -m todo_cli.cli add "خرید"
.venv/bin/python -m todo_cli.cli list
.venv/bin/python -m todo_cli.cli done 1
```

---

## چک‌لیست

- [ ] `@file`، `@folder`، `@codebase` را امتحان کردم
- [ ] تفاوت prompt با/بدون mention را دیدم
- [ ] Queue (`Enter` vs `Ctrl+Enter`) را امتحان کردم
- [ ] یک Checkpoint را restore کردم
- [ ] `@todo_cli/tests/` را mention کردم و تست‌ها سبز شدند
- [ ] CLI را از ترمینال اجرا کردم
