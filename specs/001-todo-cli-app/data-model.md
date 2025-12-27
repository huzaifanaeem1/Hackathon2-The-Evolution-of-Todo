# Data Model: Todo CLI Application

## Task Entity

### Attributes
- **id** (int): Unique identifier for the task
  - Auto-incremented integer
  - Required field
  - Primary identifier for operations

- **title** (str): Task title or subject
  - Required field
  - Non-empty string validation
  - Max length: 200 characters

- **description** (str): Optional detailed description
  - Optional field (can be empty)
  - Max length: 1000 characters

- **completed** (bool): Completion status
  - Boolean value
  - Default: False
  - Represents whether the task is complete or incomplete

### Validations
- Title must not be empty or None
- ID must be unique within the task collection
- ID must be a positive integer
- Description, if provided, should not exceed 1000 characters

### State Transitions
- New task: `completed = False` (default)
- Toggle operation: `completed = not completed`

## Task Collection

### Structure
- In-memory storage using Python list for ordered access
- Dictionary lookup by ID for O(1) access: `{id: task_object}`
- Auto-incrementing ID generation

### Operations
- Add: Insert new task with auto-generated unique ID
- Get by ID: Retrieve specific task by its ID
- Update: Modify title and/or description of existing task
- Delete: Remove task by ID
- List: Retrieve all tasks in insertion order
- Toggle: Change completion status by ID

### Constraints
- Maximum 1000 tasks in memory at any time
- IDs are sequential and non-repeating
- No persistent storage (in-memory only)