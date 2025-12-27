"""
Unit tests for the task service functionality.
"""
import unittest
from src.services.task_service import TaskService
from src.models.task import Task


class TestTaskService(unittest.TestCase):
    """Test cases for the TaskService class."""

    def setUp(self):
        """Set up a fresh task service for each test."""
        self.service = TaskService()

    def test_add_task(self):
        """Test adding a new task."""
        task = self.service.add_task("Test title", "Test description")
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)
        self.assertEqual(task.id, 1)

    def test_get_task(self):
        """Test retrieving a task by ID."""
        task = self.service.add_task("Test title")
        retrieved_task = self.service.get_task(task.id)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, task.id)
        self.assertEqual(retrieved_task.title, task.title)

    def test_list_tasks(self):
        """Test listing all tasks."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        tasks = self.service.list_tasks()

        self.assertEqual(len(tasks), 2)
        self.assertIn(task1, tasks)
        self.assertIn(task2, tasks)

    def test_update_task(self):
        """Test updating a task."""
        task = self.service.add_task("Original title", "Original description")

        updated_task = self.service.update_task(task.id, title="New title", description="New description")

        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "New description")

    def test_delete_task(self):
        """Test deleting a task."""
        task = self.service.add_task("Test title")
        success = self.service.delete_task(task.id)

        self.assertTrue(success)
        self.assertIsNone(self.service.get_task(task.id))

    def test_toggle_task_completion(self):
        """Test toggling task completion status."""
        task = self.service.add_task("Test title")

        # Initially should be incomplete
        self.assertFalse(task.completed)

        # Toggle to complete
        updated_task = self.service.toggle_task_completion(task.id)
        self.assertTrue(updated_task.completed)

        # Toggle back to incomplete
        updated_task = self.service.toggle_task_completion(task.id)
        self.assertFalse(updated_task.completed)


if __name__ == '__main__':
    unittest.main()