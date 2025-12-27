# API Contract: Task Service

## Task Service Interface

### add_task(title: str, description: str = None) -> dict
**Purpose**: Add a new task to the collection
**Input**:
- title (str): Required task title
- description (str, optional): Optional task description

**Output**:
- dict: Task object with all attributes including generated ID

**Success Response**:
```
{
  "id": 1,
  "title": "Sample task",
  "description": "Sample description",
  "completed": false
}
```

**Error Cases**:
- If title is empty: return error message

---

### get_task(task_id: int) -> dict
**Purpose**: Retrieve a specific task by ID
**Input**:
- task_id (int): Unique identifier of the task

**Output**:
- dict: Task object with all attributes

**Error Cases**:
- If task_id doesn't exist: return error message

---

### list_tasks() -> list
**Purpose**: Retrieve all tasks in the collection
**Input**: None
**Output**:
- list: Array of all task objects

---

### update_task(task_id: int, title: str = None, description: str = None) -> dict
**Purpose**: Update task title and/or description
**Input**:
- task_id (int): Unique identifier of the task to update
- title (str, optional): New title if provided
- description (str, optional): New description if provided

**Output**:
- dict: Updated task object

**Error Cases**:
- If task_id doesn't exist: return error message

---

### delete_task(task_id: int) -> bool
**Purpose**: Remove a task from the collection
**Input**:
- task_id (int): Unique identifier of the task to delete

**Output**:
- bool: True if deletion was successful

**Error Cases**:
- If task_id doesn't exist: return error message

---

### toggle_task_completion(task_id: int) -> dict
**Purpose**: Toggle the completion status of a task
**Input**:
- task_id (int): Unique identifier of the task

**Output**:
- dict: Updated task object with toggled completion status

**Error Cases**:
- If task_id doesn't exist: return error message