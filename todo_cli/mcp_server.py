"""MCP server exposing todo_cli task operations over stdio."""

from __future__ import annotations

import json

from mcp.server.fastmcp import FastMCP

from todo_cli.tasks import (
    DEFAULT_PRIORITY,
    Task,
    TaskStatus,
    add_task,
    delete_task,
    list_tasks,
    mark_done,
    rename_task,
    set_priority,
)

mcp = FastMCP("todo-cli")


def serialize_task(task: Task) -> dict[str, int | str | bool]:
    """Return a JSON-serializable copy of a task."""
    return {
        "id": task["id"],
        "title": task["title"],
        "done": task["done"],
        "priority": task["priority"],
    }


def serialize_tasks(tasks: list[Task]) -> str:
    """Serialize tasks to a JSON array string."""
    return json.dumps([serialize_task(task) for task in tasks], ensure_ascii=False)


def add_task_message(title: str, priority: int = DEFAULT_PRIORITY) -> str:
    """Add a task and return JSON for the created task or an error message."""
    try:
        task = add_task(title, priority=priority)
    except ValueError as exc:
        return f"Error: {exc}"
    return json.dumps(serialize_task(task), ensure_ascii=False)


def list_tasks_message(status: TaskStatus = "all") -> str:
    """Return tasks as a JSON array string, optionally filtered by status."""
    return serialize_tasks(list_tasks(status=status))


def task_stats_message() -> str:
    """Return done vs pending counts as a JSON object string."""
    tasks = list_tasks()
    done = sum(1 for task in tasks if task["done"])
    pending = len(tasks) - done
    return json.dumps({"done": done, "pending": pending, "total": len(tasks)})


def mark_done_message(task_id: int) -> str:
    """Mark a task done and return a status message."""
    if mark_done(task_id):
        return f"Task {task_id} marked as done."
    return f"Task {task_id} not found."


def set_priority_message(task_id: int, priority: int) -> str:
    """Update task priority and return a status message."""
    try:
        updated = set_priority(task_id, priority)
    except ValueError as exc:
        return f"Error: {exc}"
    if updated:
        return f"Task {task_id} priority set to {priority}."
    return f"Task {task_id} not found."


def rename_task_message(task_id: int, title: str) -> str:
    """Rename a task and return a status message."""
    try:
        updated = rename_task(task_id, title)
    except ValueError as exc:
        return f"Error: {exc}"
    if updated:
        return f"Task {task_id} renamed."
    return f"Task {task_id} not found."


def delete_task_message(task_id: int) -> str:
    """Delete a task and return a status message."""
    if delete_task(task_id):
        return f"Task {task_id} deleted."
    return f"Task {task_id} not found."


@mcp.tool()
def todo_add(title: str, priority: int = DEFAULT_PRIORITY) -> str:
    """Add a new todo task.

    Args:
        title: Task title (must not be empty after trimming).
        priority: Priority from 1 (low) to 5 (high). Defaults to 3.
    """
    return add_task_message(title, priority)


@mcp.tool()
def todo_list(status: TaskStatus = "all") -> str:
    """List todo tasks sorted by priority (high to low), then by id.

    Args:
        status: Filter by task status: all, pending, or done. Defaults to all.
    """
    return list_tasks_message(status)


@mcp.tool()
def todo_stats() -> str:
    """Return counts of done vs pending tasks."""
    return task_stats_message()


@mcp.tool()
def todo_mark_done(task_id: int) -> str:
    """Mark a todo task as done by id."""
    return mark_done_message(task_id)


@mcp.tool()
def todo_set_priority(task_id: int, priority: int) -> str:
    """Change a todo task priority by id.

    Args:
        task_id: Existing task id.
        priority: New priority from 1 (low) to 5 (high).
    """
    return set_priority_message(task_id, priority)


@mcp.tool()
def todo_rename(task_id: int, title: str) -> str:
    """Rename a todo task by id."""
    return rename_task_message(task_id, title)


@mcp.tool()
def todo_delete(task_id: int) -> str:
    """Delete a todo task by id."""
    return delete_task_message(task_id)


def main() -> None:
    """Run the MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
