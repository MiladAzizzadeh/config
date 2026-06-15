"""تست‌های hello.py."""

import pytest

from hello import add, divide, greet, multiply, subtract


def test_greet():
    """greet سلام فارسی با نام داده‌شده برمی‌گرداند."""
    assert greet("میلاد") == "سلام, میلاد!"


def test_add_positive():
    """add دو عدد مثبت را جمع می‌کند."""
    assert add(2, 3) == 5


def test_add_negative_and_zero():
    """add با اعداد منفی و صفر درست کار می‌کند."""
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract_positive():
    """subtract تفاضل دو عدد مثبت را برمی‌گرداند."""
    assert subtract(5, 3) == 2


def test_subtract_negative_and_zero():
    """subtract با نتیجهٔ منفی و صفر درست کار می‌کند."""
    assert subtract(1, 3) == -2
    assert subtract(0, 0) == 0


def test_multiply_positive():
    """multiply حاصل‌ضرب دو عدد مثبت را برمی‌گرداند."""
    assert multiply(3, 4) == 12


def test_multiply_negative_and_zero():
    """multiply با اعداد منفی و صفر درست کار می‌کند."""
    assert multiply(-2, 3) == -6
    assert multiply(0, 5) == 0


def test_divide_positive():
    """تقسیم خارج‌قسمت اعشاری را برمی‌گرداند."""
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_negative_and_zero():
    """تقسیم با صورت منفی و صورت صفر درست کار می‌کند."""
    assert divide(-6, 3) == -2.0
    assert divide(0, 5) == 0.0


def test_divide_by_zero():
    """تقسیم بر صفر ZeroDivisionError می‌دهد."""
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
