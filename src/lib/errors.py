"""
Custom error classes for the Todo CLI application.

This module defines custom exception classes for various error conditions
in the application.
"""


class TaskError(Exception):
    """
    Base exception class for task-related errors.
    """
    pass


class TaskNotFoundError(TaskError):
    """
    Raised when a task with a specified ID is not found.
    """
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskDataError(TaskError):
    """
    Raised when task data is invalid.
    """
    def __init__(self, message: str):
        super().__init__(message)


class DuplicateTaskError(TaskError):
    """
    Raised when trying to add a task with an ID that already exists.
    """
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} already exists")


class ValidationError(TaskError):
    """
    Raised when input validation fails.
    """
    def __init__(self, message: str):
        super().__init__(message)


class InvalidInputError(TaskError):
    """
    Raised when user provides invalid input.
    """
    def __init__(self, field_name: str, message: str):
        self.field_name = field_name
        super().__init__(f"Invalid {field_name}: {message}")


class TaskOperationError(TaskError):
    """
    Raised when a task operation fails.
    """
    def __init__(self, operation: str, task_id: int = None, message: str = None):
        self.operation = operation
        self.task_id = task_id
        if message:
            super().__init__(message)
        elif task_id is not None:
            super().__init__(f"Failed to {operation} task with ID {task_id}")
        else:
            super().__init__(f"Failed to {operation} task")


class ApplicationError(Exception):
    """
    General application error.
    """
    def __init__(self, message: str):
        super().__init__(message)