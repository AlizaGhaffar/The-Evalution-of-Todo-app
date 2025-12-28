# Service Contract

**Module**: `src/todo/core.py`
**Purpose**: Business logic for task operations

## Class: TodoService

### Constructor

#### `__init__(storage: InMemoryStorage)`
**Purpose**: Initialize service with storage backend

**Parameters**:
- `storage`: InMemoryStorage instance

---

### Methods

#### `create_task(title: str, description: str = "") -> Task`
**Purpose**: Create and store a new task

**Validation**:
- Title: non-empty, ≤ 100 characters
- Description: ≤ 500 characters

**Returns**:
- Newly created Task instance

**Errors**:
- Raises `ValueError` with message if validation fails

**Side Effects**:
- Task stored in storage
- UUID and timestamps auto-generated

---

#### `get_task(task_id: str) -> Task`
**Purpose**: Retrieve task by ID

**Returns**:
- Task instance

**Errors**:
- Raises `ValueError("Task not found")` if ID doesn't exist

---

#### `get_all_tasks() -> list[Task]`
**Purpose**: Retrieve all tasks

**Returns**:
- List of Task instances (may be empty)

**Errors**: None

---

#### `update_task(task_id: str, title: str | None = None, description: str | None = None) -> Task`
**Purpose**: Update task title and/or description

**Validation**:
- Task ID must exist
- If title provided: non-empty, ≤ 100 characters
- If description provided: ≤ 500 characters

**Returns**:
- Updated Task instance

**Errors**:
- Raises `ValueError` with message if validation fails or task not found

**Side Effects**:
- Task updated_at timestamp refreshed
- Changes persisted to storage

---

#### `delete_task(task_id: str) -> bool`
**Purpose**: Delete task by ID

**Returns**:
- `True` if deleted
- `False` if task_id not found

**Errors**: None

---

#### `mark_complete(task_id: str) -> Task`
**Purpose**: Change task status to "completed"

**Returns**:
- Updated Task instance

**Errors**:
- Raises `ValueError("Task not found")` if ID doesn't exist

**Side Effects**:
- Task status set to "completed"
- Task updated_at timestamp refreshed

---

#### `mark_pending(task_id: str) -> Task`
**Purpose**: Change task status to "pending"

**Returns**:
- Updated Task instance

**Errors**:
- Raises `ValueError("Task not found")` if ID doesn't exist

**Side Effects**:
- Task status set to "pending"
- Task updated_at timestamp refreshed
