"""
Integration tests for the todo application user stories.
"""
import unittest
from src.services.task_service import TaskService


class TestTaskIntegration(unittest.TestCase):
    """Integration tests for user journey scenarios."""

    def setUp(self):
        """Set up a fresh task service for each test."""
        self.service = TaskService()

    def test_user_story_1_add_task(self):
        """Integration test for adding a task (User Story 1)."""
        # User adds a new task
        task = self.service.add_task("Buy groceries", "Milk, bread, eggs")

        # Verify task was added correctly
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "Milk, bread, eggs")
        self.assertFalse(task.completed)
        self.assertEqual(task.id, 1)

        # Verify task can be retrieved
        retrieved_task = self.service.get_task(task.id)
        self.assertEqual(retrieved_task.id, task.id)

    def test_user_story_2_view_all_tasks(self):
        """Integration test for viewing all tasks (User Story 2)."""
        # Add multiple tasks
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2", "Description for task 2")
        task3 = self.service.add_task("Task 3")

        # Mark one as complete
        self.service.toggle_task_completion(task2.id)

        # Retrieve all tasks
        all_tasks = self.service.list_tasks()

        # Verify all tasks are returned
        self.assertEqual(len(all_tasks), 3)
        self.assertIn(task1, all_tasks)
        self.assertIn(task2, all_tasks)
        self.assertIn(task3, all_tasks)

    def test_user_story_3_toggle_completion(self):
        """Integration test for toggling task completion (User Story 3)."""
        # Add a task
        task = self.service.add_task("Complete project")

        # Verify initial state
        self.assertFalse(task.completed)

        # Toggle completion
        updated_task = self.service.toggle_task_completion(task.id)
        self.assertTrue(updated_task.completed)

        # Toggle back to incomplete
        updated_task = self.service.toggle_task_completion(task.id)
        self.assertFalse(updated_task.completed)

    def test_user_story_4_update_task(self):
        """Integration test for updating task details (User Story 4)."""
        # Add a task
        task = self.service.add_task("Original title", "Original description")

        # Update the task
        updated_task = self.service.update_task(task.id, title="Updated title", description="Updated description")

        # Verify updates
        self.assertEqual(updated_task.title, "Updated title")
        self.assertEqual(updated_task.description, "Updated description")

    def test_user_story_5_delete_task(self):
        """Integration test for deleting tasks (User Story 5)."""
        # Add tasks
        task1 = self.service.add_task("Task to delete")
        task2 = self.service.add_task("Task to keep")

        # Verify both tasks exist
        all_tasks = self.service.list_tasks()
        self.assertEqual(len(all_tasks), 2)

        # Delete one task
        success = self.service.delete_task(task1.id)
        self.assertTrue(success)

        # Verify only one task remains
        remaining_tasks = self.service.list_tasks()
        self.assertEqual(len(remaining_tasks), 1)
        self.assertEqual(remaining_tasks[0].id, task2.id)

    def test_complete_user_workflow(self):
        """Integration test for a complete user workflow."""
        # Add multiple tasks
        task1 = self.service.add_task("Setup development environment")
        task2 = self.service.add_task("Write documentation", "Create user guide")
        task3 = self.service.add_task("Test application")

        # View all tasks
        all_tasks = self.service.list_tasks()
        self.assertEqual(len(all_tasks), 3)

        # Update a task
        updated_task = self.service.update_task(task2.id, title="Update documentation")
        self.assertEqual(updated_task.title, "Update documentation")

        # Mark a task as complete
        completed_task = self.service.toggle_task_completion(task1.id)
        self.assertTrue(completed_task.completed)

        # Delete a task
        success = self.service.delete_task(task3.id)
        self.assertTrue(success)

        # Verify final state
        final_tasks = self.service.list_tasks()
        self.assertEqual(len(final_tasks), 2)  # Two tasks remaining


if __name__ == '__main__':
    unittest.main()