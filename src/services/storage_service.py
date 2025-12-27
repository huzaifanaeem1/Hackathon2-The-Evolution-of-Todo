"""
In-memory storage service for tasks.

This module provides an in-memory storage implementation for tasks,
using Python lists and dictionaries as specified in the requirements.
"""
from typing import Dict, List, Optional
from src.models.task import Task


class StorageService:
    """
    In-memory storage service for managing tasks.

    This service manages tasks in memory using both a list for ordered access
    and a dictionary for O(1) lookup by ID as specified in the data model.
    """

    def __init__(self):
        """Initialize the storage service with empty collections."""
        self._tasks_list: List[Task] = []  # Maintains insertion order
        self._tasks_dict: Dict[int, Task] = {}  # Provides O(1) access by ID
        self._next_id: int = 1  # Auto-increment ID generator

    def add_task(self, task: Task) -> Task:
        """
        Add a new task to the storage.

        Args:
            task: The task to add

        Returns:
            The added task with assigned ID
        """
        if task.id in self._tasks_dict:
            raise ValueError(f"Task with ID {task.id} already exists")

        # Add to both collections
        self._tasks_list.append(task)
        self._tasks_dict[task.id] = task

        # Update next ID if necessary
        if task.id >= self._next_id:
            self._next_id = task.id + 1

        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self._tasks_dict.get(task_id)

    def list_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in insertion order.

        Returns:
            List of all tasks in insertion order
        """
        return self._tasks_list.copy()

    def update_task(self, task_id: int, **kwargs) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task_id: The ID of the task to update
            **kwargs: Fields to update (title, description, completed)

        Returns:
            The updated task if found, None otherwise
        """
        if task_id not in self._tasks_dict:
            return None

        task = self._tasks_dict[task_id]

        # Update specified fields
        if 'title' in kwargs:
            task.title = kwargs['title']
        if 'description' in kwargs:
            task.description = kwargs['description']
        if 'completed' in kwargs:
            task.completed = kwargs['completed']

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if not found
        """
        if task_id not in self._tasks_dict:
            return False

        task = self._tasks_dict[task_id]

        # Remove from both collections
        self._tasks_list.remove(task)
        del self._tasks_dict[task_id]

        return True

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            The next available ID
        """
        next_id = self._next_id
        self._next_id += 1
        return next_id

    def task_exists(self, task_id: int) -> bool:
        """
        Check if a task with the given ID exists.

        Args:
            task_id: The ID to check

        Returns:
            True if the task exists, False otherwise
        """
        return task_id in self._tasks_dict