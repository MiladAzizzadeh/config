"""Tests for tasks.py."""

import pytest

from todo_cli.tasks import add_task, delete_task, list_tasks, mark_done, reset_tasks


@pytest.fixture(autouse=True)
def _clean_state():
    """Reset task state before and after each test."""
    reset_tasks()
    yield
    reset_tasks()


def test_add_task():
    """New tasks have id, title, and done=False."""
    task = add_task("buy milk")
    assert task == {"id": 1, "title": "buy milk", "done": False}


def test_list_tasks():
    """list_tasks returns all added tasks in order."""
    add_task("first")
    add_task("second")
    tasks = list_tasks()
    assert len(tasks) == 2
    assert tasks[0]["title"] == "first"
    assert tasks[1]["title"] == "second"


def test_mark_done_valid():
    """mark_done sets done=True for an existing id."""
    add_task("work")
    assert mark_done(1) is True
    assert list_tasks()[0]["done"] is True


def test_mark_done_invalid_id():
    """mark_done returns False when the id does not exist."""
    add_task("work")
    assert mark_done(999) is False


def test_delete_task_valid():
    """delete_task removes the task and returns True."""
    add_task("first")
    add_task("second")
    assert delete_task(1) is True
    tasks = list_tasks()
    assert len(tasks) == 1
    assert tasks[0]["id"] == 2
    assert tasks[0]["title"] == "second"


def test_delete_task_invalid_id():
    """delete_task returns False when the id does not exist."""
    add_task("work")
    assert delete_task(999) is False
    assert len(list_tasks()) == 1


def test_add_task_strips_title():
    """add_task strips leading and trailing whitespace from the title."""
    task = add_task("  buy milk  ")
    assert task["title"] == "buy milk"


def test_add_task_rejects_empty_title():
    """add_task raises ValueError for blank titles."""
    with pytest.raises(ValueError, match="title must not be empty"):
        add_task("   ")


def test_list_tasks_returns_independent_copies():
    """Mutating a returned task does not change stored tasks."""
    add_task("work")
    tasks = list_tasks()
    tasks[0]["title"] = "changed"
    assert list_tasks()[0]["title"] == "work"
