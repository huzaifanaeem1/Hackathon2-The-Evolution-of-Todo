"""
Main CLI interface for the Todo application.

This module provides the command-line interface for the Todo application,
allowing users to interact with their tasks through a menu-driven system.
"""
import sys
from typing import Optional
from src.services.task_service import TaskService
from src.lib.errors import TaskError
from src.lib.formatters import format_task, format_tasks_list, format_task_details


class TodoCLI:
    """
    Command-line interface for the Todo application.
    """

    def __init__(self):
        """Initialize the CLI with a task service."""
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("="*50)

    def get_user_choice(self) -> str:
        """
        Get user's menu choice.

        Returns:
            The user's choice as a string
        """
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            sys.exit(0)

    def add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Task title cannot be empty")
                return

            description = input("Enter task description (optional, press Enter to skip): ").strip()
            if not description:
                description = ""

            task = self.task_service.add_task(title, description)
            print(f"Successfully added task: '{task.title}' (ID: {task.id})")
        except TaskError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- All Tasks ---")
        try:
            tasks = self.task_service.list_tasks()
            if not tasks:
                print("No tasks found.")
                return

            formatted_output = format_tasks_list(tasks)
            print(formatted_output)
        except TaskError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def display_task(self, task_id: int):
        """Handle displaying a single task."""
        print(f"\n--- Task Details (ID: {task_id}) ---")
        try:
            task = self.task_service.get_task(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found")
                return

            formatted_output = format_task_details(task)
            print(formatted_output)
        except TaskError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def update_task(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")
        try:
            task_id_str = input("Enter task ID to update: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number")
                return

            task_id = int(task_id_str)
            task = self.task_service.get_task(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found")
                return

            print(f"Current task: '{task.title}'")
            if task.description:
                print(f"Current description: {task.description}")

            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            if not new_title:
                new_title = task.title

            new_description_input = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
            if new_description_input == "":
                # If user pressed Enter, keep the current description
                new_description = task.description
            else:
                new_description = new_description_input

            updated_task = self.task_service.update_task(task_id, new_title, new_description)
            print(f"Successfully updated task: '{updated_task.title}' (ID: {updated_task.id})")
        except TaskError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number")
                return

            task_id = int(task_id_str)
            success = self.task_service.delete_task(task_id)
            if success:
                print(f"Successfully deleted task with ID {task_id}")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except TaskError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def toggle_task_completion(self):
        """Handle toggling task completion status."""
        print("\n--- Toggle Task Completion ---")
        try:
            task_id_str = input("Enter task ID to toggle: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number")
                return

            task_id = int(task_id_str)
            task = self.task_service.get_task(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found")
                return

            updated_task = self.task_service.toggle_task_completion(task_id)
            status = "completed" if updated_task.completed else "incomplete"
            print(f"Successfully marked task '{updated_task.title}' as {status}")
        except TaskError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Todo Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_completion()
            elif choice == "6":
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")


def main():
    """Main entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()