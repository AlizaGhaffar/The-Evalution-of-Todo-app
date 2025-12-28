# Storage Contract

**Module**: `src/todo/storage.py`
**Purpose**: Abstract in-memory task storage

## Class: InMemoryStorage

### Methods

#### `add(task: Task) -> None`
**Purpose**: Store a new task

**Preconditions**:
- `task.id` is unique (not already in storage)

**Postconditions**:
- Task is stored and retrievable by ID

**Errors**:
- Raises `ValueError` if task with same ID already exists

---

#### `get(task_id: str) -> Task | None`
**Purpose**: Retrieve task by ID

**Returns**:
- `Task` instance if found
- `None` if task_id not in storage

**Errors**: None (returns None for missing IDs)

---

#### `get_all() -> list[Task]`
**Purpose**: Retrieve all tasks

**Returns**:
- List of all Task instances (may be empty)

**Errors**: None

---

#### `update(task: Task) -> None`
**Purpose**: Update existing task

**Preconditions**:
- Task with `task.id` exists in storage

**Postconditions**:
- Task data is replaced with new instance

**Errors**:
- Raises `KeyError` if task_id not found

---

#### `delete(task_id: str) -> bool`
**Purpose**: Remove task from storage

**Returns**:
- `True` if task was deleted
- `False` if task_id not found

**Errors**: None (returns False for missing IDs)

---

#### `exists(task_id: str) -> bool`
**Purpose**: Check if task ID exists

**Returns**:
- `True` if task exists
- `False` otherwise

**Errors**: None
