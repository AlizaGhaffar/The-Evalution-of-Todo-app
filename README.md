# TODO Console App - Phase I

In-memory console TODO application built with Python 3.13+ following Spec-Driven Development principles.

## Features

- ✅ Add tasks with title and optional description
- ✅ View all tasks with status indicators
- ✅ Mark tasks complete/incomplete
- ✅ Update task title and description
- ✅ Delete tasks with confirmation
- ✅ In-memory storage (resets on exit)

## Requirements

- Python 3.13+
- UV package manager

## Setup

```bash
# Install UV if not already installed
# Windows (PowerShell):
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux/macOS:
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate

# Linux/macOS:
source .venv/bin/activate

# Install project
uv pip install -e .
```

## Usage

```bash
# Run the application
python -m todo.main

# OR use the installed command
todo
```

## Menu Options

```
=== TODO CONSOLE APP ===
1. View All Tasks
2. Add New Task
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Pending
7. Exit
```

## Architecture

- **models.py**: Task dataclass with validation
- **storage.py**: InMemoryStorage (dict-based CRUD)
- **core.py**: TodoService (business logic)
- **utils.py**: Display and input helper functions
- **main.py**: Console menu loop

## Testing

See `specs/001-todo-console-app/quickstart.md` for complete manual test scenarios.

## Phase I Constraints

- Zero external dependencies (Python stdlib only)
- In-memory storage (no persistence)
- Single-user, single-session
- Console interface only

## Documentation

- **Specification**: `specs/001-todo-console-app/spec.md`
- **Implementation Plan**: `specs/001-todo-console-app/plan.md`
- **Tasks Breakdown**: `specs/001-todo-console-app/tasks.md`
- **Quickstart Guide**: `specs/001-todo-console-app/quickstart.md`
