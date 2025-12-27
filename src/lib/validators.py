"""
Validation utilities for the Todo CLI application.

This module provides validation functions for various inputs
as required by the application.
"""
from typing import Optional
from src.models.task import Task


def validate_task_title(title: str) -> bool:
    """
    Validate a task title.

    Args:
        title: The title to validate

    Returns:
        True if valid, False otherwise
    """
    if not title or not title.strip():
        return False
    if len(title.strip()) > 200:
        return False
    return True


def validate_non_empty_string(value: str, max_length: int = None) -> bool:
    """
    Validate a non-empty string with optional length constraint.

    Args:
        value: The string to validate
        max_length: Maximum allowed length (optional)

    Returns:
        True if valid, False otherwise
    """
    if not value or not value.strip():
        return False
    if max_length and len(value.strip()) > max_length:
        return False
    return True


def validate_task_description(description: Optional[str]) -> bool:
    """
    Validate a task description.

    Args:
        description: The description to validate

    Returns:
        True if valid, False otherwise
    """
    if description is None:
        return True
    if len(description) > 1000:
        return False
    return True


def validate_task_id(task_id: int) -> bool:
    """
    Validate a task ID.

    Args:
        task_id: The ID to validate

    Returns:
        True if valid, False otherwise
    """
    if not isinstance(task_id, int):
        return False
    if task_id <= 0:
        return False
    return True


def validate_task(task: Task) -> bool:
    """
    Validate a complete Task object.

    Args:
        task: The task to validate

    Returns:
        True if valid, False otherwise
    """
    if not validate_task_id(task.id):
        return False
    if not validate_task_title(task.title):
        return False
    if not validate_task_description(task.description):
        return False
    return True


def validate_task_update_fields(title: Optional[str] = None,
                              description: Optional[str] = None) -> bool:
    """
    Validate fields for a task update operation.

    Args:
        title: New title if provided
        description: New description if provided

    Returns:
        True if valid, False otherwise
    """
    if title is not None and not validate_task_title(title):
        return False
    if description is not None and not validate_task_description(description):
        return False
    return True


def validate_task_id_exists(task_id: int, storage_service) -> bool:
    """
    Validate that a task with the given ID exists in storage.

    Args:
        task_id: The ID to check
        storage_service: The storage service to check against

    Returns:
        True if the task exists, False otherwise
    """
    if not validate_task_id(task_id):
        return False
    return storage_service.task_exists(task_id)


def validate_task_exists(task_id: int, task_service) -> bool:
    """
    Validate that a task with the given ID exists using the task service.

    Args:
        task_id: The ID to check
        task_service: The task service to check against

    Returns:
        True if the task exists, False otherwise
    """
    if not validate_task_id(task_id):
        return False
    return task_service.get_task(task_id) is not None


def validate_positive_integer(value: int) -> bool:
    """
    Validate that a value is a positive integer.

    Args:
        value: The value to validate

    Returns:
        True if the value is a positive integer, False otherwise
    """
    return isinstance(value, int) and value > 0


def validate_string_not_empty(value: str, max_length: int = None) -> bool:
    """
    Validate that a string is not empty and optionally within length limits.

    Args:
        value: The string to validate
        max_length: Optional maximum length constraint

    Returns:
        True if the string is valid, False otherwise
    """
    if not value or not value.strip():
        return False
    if max_length and len(value.strip()) > max_length:
        return False
    return True


def validate_optional_string(value: str, max_length: int = None) -> bool:
    """
    Validate an optional string (can be None or empty).

    Args:
        value: The string to validate
        max_length: Optional maximum length constraint

    Returns:
        True if the string is valid, False otherwise
    """
    if value is None:
        return True
    if not value:
        return True
    if max_length and len(value) > max_length:
        return False
    return True