"""
Task model representing a single todo item.

This module defines the Task class which represents a single todo item
with attributes like id, title, description, and completion status.
"""
from typing import Optional
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique identifier for the task
        title: Task title or subject (required)
        description: Optional detailed description
        completed: Boolean indicating completion status
    """
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool = False

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if len(self.title) > 200:
            raise ValueError("Task title cannot exceed 200 characters")
        if self.description and len(self.description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")
        if self.id <= 0:
            raise ValueError("Task ID must be a positive integer")

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            A dictionary with task attributes
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """
        Create a Task instance from a dictionary.

        Args:
            data: Dictionary containing task attributes

        Returns:
            A new Task instance
        """
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )

    def __str__(self) -> str:
        """
        String representation of the task.

        Returns:
            A formatted string representation of the task
        """
        status = "✓" if self.completed else "○"
        return f"[{status}] ID: {self.id} | Title: {self.title}"