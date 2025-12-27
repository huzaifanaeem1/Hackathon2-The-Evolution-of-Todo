# Todo CLI Application

A command-line interface (CLI) application for managing todo tasks. This application allows users to add, view, update, delete, and mark tasks as complete/incomplete.

## Features

1. **Add New Tasks**: Create new tasks with a title and optional description
2. **View All Tasks**: Display all tasks with their IDs, titles, descriptions, and completion status
3. **Mark Tasks Complete/Incomplete**: Toggle the completion status of any task by its unique ID
4. **Update Task Details**: Modify task titles and descriptions by task ID
5. **Delete Tasks**: Remove any task by its unique ID

## Requirements

- Python 3.13 or higher

## Setup

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed

## How to Run

To run the application, execute the following command from the project root directory:

```bash
python -m src.cli.main
```

Or if you're in the src/cli directory:

```bash
python main.py
```

## Usage

The application provides a menu-driven interface:

1. **Add Task**: Enter a title and optional description for a new task
2. **View All Tasks**: See a list of all tasks with their status (✓ for complete, ○ for incomplete)
3. **Update Task**: Modify an existing task by its ID
4. **Delete Task**: Remove a task by its ID
5. **Mark Task Complete/Incomplete**: Toggle the completion status of a task
6. **Exit**: Quit the application

## Architecture

The application follows clean architecture principles:

- **Models** (`src/models/`): Task data model
- **Services** (`src/services/`): Business logic (TaskService, StorageService)
- **CLI** (`src/cli/`): User interface layer
- **Lib** (`src/lib/`): Utilities (validators, errors, formatters)

## Data Storage

Tasks are stored in memory using Python lists and dictionaries. No persistent storage is used, so tasks will be lost when the application exits.

## Project Structure

```
src/
├── models/
│   └── task.py           # Task data model
├── services/
│   ├── task_service.py   # Business logic for task operations
│   └── storage_service.py # In-memory storage implementation
├── cli/
│   └── main.py          # Command-line interface
└── lib/
    ├── validators.py    # Input validation functions
    ├── errors.py        # Custom exception classes
    └── formatters.py    # Formatting utilities
```