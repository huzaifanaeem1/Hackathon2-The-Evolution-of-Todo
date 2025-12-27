"""
Task service for business logic operations.

This module provides the business logic layer for task operations,
including adding, updating, deleting, and querying tasks.
"""
from typing import List, Optional
from src.models.task import Task
from src.services.storage_service import StorageService
from src.lib.validators import validate_task_title, validate_task_description, validate_task_id
from src.lib.errors import TaskNotFoundError, InvalidTaskDataError, ValidationError


class TaskService:
    """
    Service class that handles business logic for task operations.
    """

    def __init__(self):
        """Initialize the task service with a storage service."""
        self.storage = StorageService()

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task.

        Args:
            title: The task title
            description: The task description (optional)

        Returns:
            The created task with a unique ID

        Raises:
            ValidationError: If the title is invalid
        """
        # Validate inputs
        if not validate_task_title(title):
            raise ValidationError("Task title cannot be empty and must be 200 characters or less")

        if not validate_task_description(description):
            raise ValidationError("Task description must be 1000 characters or less")

        # Generate a new ID
        task_id = self.storage.get_next_id()

        # Create and store the task
        task = Task(id=task_id, title=title, description=description, completed=False)
        return self.storage.add_task(task)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        if not validate_task_id(task_id):
            raise ValidationError("Task ID must be a positive integer")

        return self.storage.get_task(task_id)

    def list_tasks(self) -> List[Task]:
        """
        List all tasks.

        Returns:
            A list of all tasks
        """
        return self.storage.list_tasks()

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """
        Update a task.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated task if found, None otherwise

        Raises:
            ValidationError: If the provided data is invalid
        """
        if not validate_task_id(task_id):
            raise ValidationError("Task ID must be a positive integer")

        # Validate new values if provided
        if title is not None and not validate_task_title(title):
            raise ValidationError("Task title cannot be empty and must be 200 characters or less")

        if description is not None and not validate_task_description(description):
            raise ValidationError("Task description must be 1000 characters or less")

        # Prepare update data
        update_data = {}
        if title is not None:
            update_data['title'] = title
        if description is not None:
            update_data['description'] = description

        # Update the task
        return self.storage.update_task(task_id, **update_data)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if not found
        """
        if not validate_task_id(task_id):
            raise ValidationError("Task ID must be a positive integer")

        return self.storage.delete_task(task_id)

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            The updated task if found, None otherwise
        """
        if not validate_task_id(task_id):
            raise ValidationError("Task ID must be a positive integer")

        task = self.storage.get_task(task_id)
        if task is None:
            return None

        # Toggle completion status
        task.completed = not task.completed

        # Update the task in storage
        return self.storage.update_task(task_id, completed=task.completed)