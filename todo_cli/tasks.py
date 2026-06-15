"""In-memory task management logic."""

from __future__ import annotations

from typing import TypedDict


class Task(TypedDict):
    """A single todo item."""

    id: int
    title: str
    done: bool


_tasks: list[Task] = []
_next_id = 1


def add_task(title: str) -> Task:
    """Add a new task with the given title and return it."""
    global _next_id
    cleaned_title = title.strip()
    if not cleaned_title:
        raise ValueError("title must not be empty")
    task: Task = {"id": _next_id, "title": cleaned_title, "done": False}
    _tasks.append(task)
    _next_id += 1
    return task


def list_tasks() -> list[Task]:
    """Return a shallow copy of each task so callers cannot mutate internal state."""
    return [task.copy() for task in _tasks]


def mark_done(task_id: int) -> bool:
    """Mark the task with the given id as done; return False if not found."""
    for task in _tasks:
        if task["id"] == task_id:
            task["done"] = True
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
