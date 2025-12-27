# Quickstart Guide: Todo CLI Application

## Project Setup

1. **Python Environment**
   - Install Python 3.13+
   - Install UV package manager

2. **Initialize Environment**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Project Structure**
   ```
   src/
   ├── models/
   │   └── task.py
   ├── services/
   │   ├── task_service.py
   │   └── storage_service.py
   ├── cli/
   │   └── main.py
   └── lib/
       └── validators.py
   ```

## Core Components

### 1. Task Model (`src/models/task.py`)
- Defines the Task data structure
- Contains validation logic for task attributes

### 2. Task Service (`src/services/task_service.py`)
- Implements all task business logic
- Methods: add_task, get_task, list_tasks, update_task, delete_task, toggle_task_completion

### 3. Storage Service (`src/services/storage_service.py`)
- Handles in-memory storage operations
- Manages task collection and ID generation

### 4. CLI Interface (`src/cli/main.py`)
- Provides menu-driven user interface
- Handles user input and validation

## Running the Application

```bash
cd src/cli
python main.py
```

## Testing

```bash
# Run all tests
python -m pytest tests/

# Run specific test
python -m pytest tests/unit/
```

## Architecture Overview

```
┌─────────────┐    ┌──────────────┐    ┌──────────────┐
│   CLI       │───▶│  Services    │───▶│   Models     │
│  (User      │    │  (Business   │    │   (Data      │
│  Interface) │    │  Logic)      │    │   Structure) │
└─────────────┘    └──────────────┘    └──────────────┘
                         │
                         ▼
                  ┌─────────────────┐
                  │ Storage Service │
                  │ (In-Memory)     │
                  └─────────────────┘
```