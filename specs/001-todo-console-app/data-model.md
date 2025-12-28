# Data Model: TODO Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-10

## Entity: Task

**Purpose**: Represents a single TODO item with metadata and status tracking

### Attributes

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| id | str (UUID) | Required, unique, immutable | uuid4() | Unique identifier for task |
| title | str | Required, 1-100 chars | None | Task title/name |
| description | str | Optional, max 500 chars | "" | Additional task details |
| status | Literal["pending", "completed"] | Required, enum only | "pending" | Task completion status |
| created_at | datetime | Required, immutable | datetime.now() | Task creation timestamp |
| updated_at | datetime | Required, auto-updated | datetime.now() | Last modification timestamp |

### Validation Rules

From spec requirements FR-010, FR-011, FR-013:

- **Title Validation**:
  - MUST NOT be empty string
  - MUST be ≤ 100 characters
  - Error: "Title cannot be empty" or "Title must be 100 characters or less"

- **Description Validation**:
  - MAY be empty (optional field)
  - MUST be ≤ 500 characters
  - Error: "Description must be 500 characters or less"

- **Status Validation**:
  - MUST be exactly "pending" or "completed"
  - No other values permitted
  - Default to "pending" on creation

### State Transitions

```
[New Task] → pending
           ↓
       pending ⇄ completed
           ↑        ↓
    (Mark Pending) (Mark Complete)
```

- **pending → completed**: User marks task complete (FR-009)
- **completed → pending**: User marks task pending again (FR-009)
- **updated_at** refreshes on every state transition

### Relationships

None - Task is a standalone entity in Phase I (no categories, tags, or user ownership)

## Storage Model

**Structure**: In-memory dictionary

```python
# Conceptual storage structure
tasks: dict[str, Task] = {
    "abc-123-uuid": Task(id="abc-123-uuid", title="Buy groceries", ...),
    "def-456-uuid": Task(id="def-456-uuid", title="Call mom", ...),
}
```

**Key**: Task UUID (string)
**Value**: Task dataclass instance

**Operations**:
- Create: `tasks[new_id] = new_task`
- Read: `tasks[task_id]` or `tasks.get(task_id)`
- Update: `tasks[task_id] = updated_task`
- Delete: `del tasks[task_id]`
- List: `tasks.values()`

**Lifecycle**: Data persists only during application runtime. All tasks lost on exit (FR-016).

## Display Format

From spec FR-017:

```
ID: abc-123-uuid
[✓] Buy groceries
    Description: Milk, eggs, bread
    Created: 2025-12-10 10:30:00
    Updated: 2025-12-10 14:25:00
-----------------------------------
```

**Status Indicators**:
- `[○]` = pending status
- `[✓]` = completed status

**Timestamp Format**: `YYYY-MM-DD HH:MM:SS` (strftime: "%Y-%m-%d %H:%M:%S")

## Invariants

1. **ID Uniqueness**: No two tasks can share the same UUID
2. **Title Required**: Every task MUST have a non-empty title
3. **Timestamps Ordered**: created_at ≤ updated_at always
4. **Status Binary**: Status is only "pending" or "completed", never null/other
5. **Immutable ID**: Task ID never changes after creation
6. **Immutable created_at**: Creation timestamp never changes
