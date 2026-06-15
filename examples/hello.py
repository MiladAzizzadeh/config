"""فاز ۱ — تمرین Tab و Ctrl+K."""


def greet(name: str) -> str:
    """برای نام داده‌شده یک سلام فارسی برمی‌گرداند."""
    return f"سلام, {name}!"


def add(a: int, b: int) -> int:
    """جمع دو عدد صحیح را برمی‌گرداند."""
    return a + b


def subtract(a: int, b: int) -> int:
    """تفاضل دو عدد صحیح را برمی‌گرداند."""
    return a - b


def multiply(a: int, b: int) -> int:
    """حاصل‌ضرب دو عدد صحیح را برمی‌گرداند."""
    return a * b


def divide(a: int, b: int) -> float:
    """نتیجهٔ تقسیم دو عدد صحیح را برمی‌گرداند."""
    return a / b


if __name__ == "__main__":
    print(greet("میلاد"))
