"""Tests for tasks.py."""

import pytest

from todo_cli.tasks import (
    add_task,
    delete_task,
    list_tasks,
    mark_done,
    rename_task,
    reset_tasks,
    set_priority,
)


@pytest.fixture(autouse=True)
def _clean_state():
    """Reset task state before and after each test."""
    reset_tasks()
    yield
    reset_tasks()


def test_add_task():
    """New tasks have id, title, done=False, and default priority 3."""
    task = add_task("buy milk")
    assert task == {"id": 1, "title": "buy milk", "done": False, "priority": 3}


def test_add_task_with_priority():
    """add_task stores the given priority when valid."""
    task = add_task("urgent work", priority=5)
    assert task["priority"] == 5


def test_add_task_rejects_invalid_priority():
    """add_task raises ValueError for priority outside 1-5."""
    with pytest.raises(ValueError, match="priority must be between 1 and 5"):
        add_task("work", priority=0)
    with pytest.raises(ValueError, match="priority must be between 1 and 5"):
        add_task("work", priority=6)


def test_list_tasks():
    """list_tasks returns all added tasks sorted by priority descending."""
    add_task("first", priority=1)
    add_task("second", priority=3)
    tasks = list_tasks()
    assert len(tasks) == 2
    assert tasks[0]["title"] == "second"
    assert tasks[1]["title"] == "first"


def test_list_tasks_sorts_by_priority():
    """list_tasks orders tasks by priority high to low, then by id."""
    add_task("low", priority=1)
    add_task("high", priority=5)
    add_task("medium", priority=3)
    titles = [task["title"] for task in list_tasks()]
    assert titles == ["high", "medium", "low"]


def test_list_tasks_same_priority_sorted_by_id():
    """Tasks with equal priority are ordered by id ascending."""
    add_task("first", priority=2)
    add_task("second", priority=2)
    titles = [task["title"] for task in list_tasks()]
    assert titles == ["first", "second"]


def test_set_priority_valid():
    """set_priority updates priority for an existing task."""
    add_task("work")
    assert set_priority(1, 4) is True
    assert list_tasks()[0]["priority"] == 4


def test_set_priority_invalid_id():
    """set_priority returns False when the id does not exist."""
    add_task("work")
    assert set_priority(999, 4) is False


def test_set_priority_rejects_invalid_value():
    """set_priority raises ValueError for priority outside 1-5."""
    add_task("work")
    with pytest.raises(ValueError, match="priority must be between 1 and 5"):
        set_priority(1, 10)


def test_rename_task_valid():
    """rename_task updates the title for an existing task."""
    add_task("old title")
    assert rename_task(1, "new title") is True
    assert list_tasks()[0]["title"] == "new title"


def test_rename_task_preserves_done_and_priority():
    """rename_task leaves done and priority unchanged."""
    add_task("work", priority=5)
    mark_done(1)
    assert rename_task(1, "updated work") is True
    task = list_tasks()[0]
    assert task["title"] == "updated work"
    assert task["done"] is True
    assert task["priority"] == 5


def test_rename_task_strips_title():
    """rename_task strips leading and trailing whitespace from the title."""
    add_task("work")
    assert rename_task(1, "  updated  ") is True
    assert list_tasks()[0]["title"] == "updated"


def test_rename_task_invalid_id():
    """rename_task returns False when the id does not exist."""
    add_task("work")
    assert rename_task(999, "new title") is False


def test_rename_task_rejects_empty_title():
    """rename_task raises ValueError for blank titles."""
    add_task("work")
    with pytest.raises(ValueError, match="title must not be empty"):
        rename_task(1, "   ")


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


def test_list_tasks_pending_filter():
    """list_tasks with status=pending returns only open tasks."""
    add_task("open", priority=5)
    add_task("closed", priority=1)
    mark_done(2)
    titles = [task["title"] for task in list_tasks(status="pending")]
    assert titles == ["open"]


def test_list_tasks_done_filter():
    """list_tasks with status=done returns only completed tasks."""
    add_task("open")
    add_task("closed", priority=5)
    mark_done(2)
    titles = [task["title"] for task in list_tasks(status="done")]
    assert titles == ["closed"]


def test_list_tasks_all_is_default():
    """list_tasks without status returns every task."""
    add_task("open")
    add_task("closed")
    mark_done(2)
    assert len(list_tasks()) == 2
    assert len(list_tasks(status="all")) == 2


def test_list_tasks_filter_preserves_priority_sort():
    """Filtered list_tasks keeps priority descending order."""
    add_task("low open", priority=1)
    add_task("high open", priority=5)
    add_task("medium done", priority=3)
    mark_done(3)
    titles = [task["title"] for task in list_tasks(status="pending")]
    assert titles == ["high open", "low open"]
