"""تمرین Inline Edit (Ctrl+K) — متن را انتخاب کن و Ctrl+K بزن."""

from typing import Iterable


def total_sum(items: Iterable[float]) -> float:
    """جمع همهٔ اعداد را برمی‌گرداند."""
    return sum(items)


def is_even(n: int) -> bool:
    """اگر n زوج باشد True برمی‌گرداند."""
    return n % 2 == 0


# ── تمرین‌های Ctrl+K ─────────────────────────────────────────
#
# ۱. تابع total_sum را انتخاب کن → Ctrl+K → بنویس:
#    "با sum() بازنویسی کن"
#
# ۲. تابع is_even را انتخاب کن → Ctrl+K → بنویس:
#    "به یک خط تبدیل کن: return n % 2 == 0"
#
# ۳. کل فایل را انتخاب کن → Ctrl+K → بنویس:
#    "type hints اضافه کن"
