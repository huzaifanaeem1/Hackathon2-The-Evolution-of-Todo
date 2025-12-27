"""
Formatting utilities for the Todo CLI application.

This module provides functions for formatting task data
for display in the CLI interface.
"""
from typing import List
from src.models.task import Task


def format_task(task: Task) -> str:
    """
    Format a single task for display.

    Args:
        task: The task to format

    Returns:
        A formatted string representation of the task
    """
    status = "✓" if task.completed else "○"
    formatted = f"[{status}] ID: {task.id} | Title: {task.title}"

    if task.description:
        formatted += f"\n    Description: {task.description}"

    return formatted


def format_tasks_list(tasks: List[Task]) -> str:
    """
    Format a list of tasks for display.

    Args:
        tasks: The list of tasks to format

    Returns:
        A formatted string with all tasks
    """
    if not tasks:
        return "No tasks found."

    formatted_tasks = []
    for task in tasks:
        formatted_tasks.append(format_task(task))

    return "\n".join(formatted_tasks)


def format_task_brief(task: Task) -> str:
    """
    Format a brief representation of a task.

    Args:
        task: The task to format

    Returns:
        A brief formatted string representation of the task
    """
    status = "✓" if task.completed else "○"
    return f"[{status}] {task.title} (ID: {task.id})"


def format_task_details(task: Task) -> str:
    """
    Format detailed information about a task.

    Args:
        task: The task to format

    Returns:
        A detailed formatted string representation of the task
    """
    status = "Completed" if task.completed else "Incomplete"
    formatted = f"ID: {task.id}\n"
    formatted += f"Title: {task.title}\n"
    formatted += f"Status: {status}\n"

    if task.description:
        formatted += f"Description: {task.description}\n"
    else:
        formatted += "Description: None\n"

    return formatted