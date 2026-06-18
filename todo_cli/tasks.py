"""In-memory task management logic."""

from __future__ import annotations

from typing import Literal, TypedDict

Priority = Literal[1, 2, 3, 4, 5]
TaskStatus = Literal["all", "pending", "done"]
DEFAULT_PRIORITY: Priority = 3
MIN_PRIORITY = 1
MAX_PRIORITY = 5


class Task(TypedDict):
    """A single todo item."""

    id: int
    title: str
    done: bool
    priority: Priority


_tasks: list[Task] = []
_next_id = 1


def _validate_priority(priority: int) -> Priority:
    """Return priority if it is between 1 and 5; otherwise raise ValueError."""
    if not MIN_PRIORITY <= priority <= MAX_PRIORITY:
        raise ValueError(f"priority must be between {MIN_PRIORITY} and {MAX_PRIORITY}")
    return priority  # type: ignore[return-value]


def add_task(title: str, priority: int = DEFAULT_PRIORITY) -> Task:
    """Add a new task with the given title and priority and return it."""
    global _next_id
    cleaned_title = title.strip()
    if not cleaned_title:
        raise ValueError("title must not be empty")
    validated_priority = _validate_priority(priority)
    task: Task = {
        "id": _next_id,
        "title": cleaned_title,
        "done": False,
        "priority": validated_priority,
    }
    _tasks.append(task)
    _next_id += 1
    return task


def list_tasks(*, status: TaskStatus = "all") -> list[Task]:
    """Return tasks filtered by status, sorted by priority (high to low), then by id."""
    if status == "pending":
        filtered = [task for task in _tasks if not task["done"]]
    elif status == "done":
        filtered = [task for task in _tasks if task["done"]]
    else:
        filtered = _tasks
    sorted_tasks = sorted(filtered, key=lambda task: (-task["priority"], task["id"]))
    return [task.copy() for task in sorted_tasks]


def mark_done(task_id: int) -> bool:
    """Mark the task with the given id as done; return False if not found."""
    for task in _tasks:
        if task["id"] == task_id:
            task["done"] = True
            return True
    return False


def set_priority(task_id: int, priority: int) -> bool:
    """Update the priority of the task with the given id; return False if not found."""
    validated_priority = _validate_priority(priority)
    for task in _tasks:
        if task["id"] == task_id:
            task["priority"] = validated_priority
            return True
    return False


def rename_task(task_id: int, title: str) -> bool:
    """Update the title of the task with the given id; return False if not found."""
    cleaned_title = title.strip()
    if not cleaned_title:
        raise ValueError("title must not be empty")
    for task in _tasks:
        if task["id"] == task_id:
            task["title"] = cleaned_title
            return True
    return False


def delete_task(task_id: int) -> bool:
    """Remove the task with the given id; return False if not found."""
    for index, task in enumerate(_tasks):
        if task["id"] == task_id:
            del _tasks[index]
            return True
    return False


def reset_tasks() -> None:
    """Clear all tasks and reset the id counter (for tests)."""
    global _next_id
    _tasks.clear()
    _next_id = 1
