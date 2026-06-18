"""Tests for todo_cli MCP server message helpers."""

import json

import pytest

from todo_cli.mcp_server import (
    add_task_message,
    delete_task_message,
    list_tasks_message,
    mark_done_message,
    rename_task_message,
    serialize_task,
    set_priority_message,
    task_stats_message,
)
from todo_cli.tasks import add_task, reset_tasks


@pytest.fixture(autouse=True)
def _clean_state() -> None:
    """Reset task state before and after each test."""
    reset_tasks()
    yield
    reset_tasks()


def test_serialize_task() -> None:
    """serialize_task returns a plain dict with task fields."""
    task = add_task("buy milk", priority=4)
    assert serialize_task(task) == {
        "id": 1,
        "title": "buy milk",
        "done": False,
        "priority": 4,
    }


def test_add_task_message_success() -> None:
    """add_task_message returns JSON for the created task."""
    result = add_task_message("write docs", priority=2)
    payload = json.loads(result)
    assert payload == {
        "id": 1,
        "title": "write docs",
        "done": False,
        "priority": 2,
    }


def test_add_task_message_rejects_empty_title() -> None:
    """add_task_message surfaces validation errors as plain text."""
    assert add_task_message("   ") == "Error: title must not be empty"


def test_list_tasks_message_empty() -> None:
    """list_tasks_message returns an empty JSON array when there are no tasks."""
    assert list_tasks_message() == "[]"


def test_list_tasks_message_sorted() -> None:
    """list_tasks_message returns tasks sorted by priority then id."""
    add_task("low", priority=1)
    add_task("high", priority=5)
    payload = json.loads(list_tasks_message())
    assert [task["title"] for task in payload] == ["high", "low"]


def test_list_tasks_message_pending_filter() -> None:
    """list_tasks_message with status=pending returns only open tasks."""
    add_task("open")
    add_task("closed")
    mark_done_message(2)
    payload = json.loads(list_tasks_message("pending"))
    assert [task["title"] for task in payload] == ["open"]


def test_list_tasks_message_done_filter() -> None:
    """list_tasks_message with status=done returns only completed tasks."""
    add_task("open")
    add_task("closed")
    mark_done_message(2)
    payload = json.loads(list_tasks_message("done"))
    assert [task["title"] for task in payload] == ["closed"]


def test_task_stats_message_empty() -> None:
    """task_stats_message reports zero counts when there are no tasks."""
    assert json.loads(task_stats_message()) == {
        "done": 0,
        "pending": 0,
        "total": 0,
    }


def test_task_stats_message_counts() -> None:
    """task_stats_message separates done and pending tasks."""
    add_task("open")
    add_task("closed")
    mark_done_message(2)
    assert json.loads(task_stats_message()) == {
        "done": 1,
        "pending": 1,
        "total": 2,
    }


def test_mark_done_message() -> None:
    """mark_done_message reports success and missing ids."""
    add_task("work")
    assert mark_done_message(1) == "Task 1 marked as done."
    assert mark_done_message(99) == "Task 99 not found."


def test_set_priority_message() -> None:
    """set_priority_message updates priority or reports errors."""
    add_task("work")
    assert set_priority_message(1, 5) == "Task 1 priority set to 5."
    assert set_priority_message(99, 5) == "Task 99 not found."
    assert set_priority_message(1, 9) == "Error: priority must be between 1 and 5"


def test_rename_task_message() -> None:
    """rename_task_message updates title or reports errors."""
    add_task("old")
    assert rename_task_message(1, "new") == "Task 1 renamed."
    assert rename_task_message(99, "new") == "Task 99 not found."
    assert rename_task_message(1, "  ") == "Error: title must not be empty"


def test_delete_task_message() -> None:
    """delete_task_message removes a task or reports a missing id."""
    add_task("temp")
    assert delete_task_message(1) == "Task 1 deleted."
    assert delete_task_message(1) == "Task 1 not found."
