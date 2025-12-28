# Quickstart: TODO Console App

**Feature**: 001-todo-console-app
**Purpose**: Get started and validate functionality

## Prerequisites

- Python 3.13+ installed
- UV package manager installed

## Setup

```bash
# Install UV if not already installed (skip if you have it)
# Windows (PowerShell):
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux/macOS:
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment and install project
cd <project-root>
uv venv
uv pip install -e .
```

## Running the Application

```bash
# Activate virtual environment
# Windows:
.venv\Scripts\activate

# Linux/macOS:
source .venv/bin/activate

# Run the application
python -m todo.main
# OR
python src/todo/main.py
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

Enter choice [1-7]:
```

## Manual Test Scenario

**Objective**: Validate all 5 core features work correctly

### Step 1: Add First Task (with description)

1. Select option `2` (Add New Task)
2. Enter title: `Buy groceries`
3. Enter description: `Milk, eggs, bread`
4. **Expected**: Task created with pending status, UUID shown

### Step 2: Add Second Task (without description)

1. Select option `2` (Add New Task)
2. Enter title: `Call mom`
3. Enter description: *(press Enter to skip)*
4. **Expected**: Task created with pending status, empty description

### Step 3: View All Tasks

1. Select option `1` (View All Tasks)
2. **Expected Output**:
   ```
   ID: <uuid-1>
   [○] Buy groceries
       Description: Milk, eggs, bread
       Created: 2025-12-10 HH:MM:SS
       Updated: 2025-12-10 HH:MM:SS
   -----------------------------------
   ID: <uuid-2>
   [○] Call mom
       Description:
       Created: 2025-12-10 HH:MM:SS
       Updated: 2025-12-10 HH:MM:SS
   -----------------------------------
   ```

### Step 4: Update Task Title

1. Select option `3` (Update Task)
2. Enter task ID: `<uuid-2>` (from "Call mom" task)
3. Enter new title: `Call parents`
4. Enter new description: *(press Enter to keep empty)*
5. **Expected**: Task updated, updated_at timestamp refreshed

### Step 5: Mark Task Complete

1. Select option `5` (Mark Task Complete)
2. Enter task ID: `<uuid-1>` (from "Buy groceries" task)
3. **Expected**: Status changes to [✓], updated_at refreshed

### Step 6: View Updated Tasks

1. Select option `1` (View All Tasks)
2. **Expected Output**:
   ```
   ID: <uuid-1>
   [✓] Buy groceries          ← Status changed to completed
       Description: Milk, eggs, bread
       Created: 2025-12-10 HH:MM:SS
       Updated: 2025-12-10 HH:MM:SS  ← Timestamp updated
   -----------------------------------
   ID: <uuid-2>
   [○] Call parents           ← Title updated
       Description:
       Created: 2025-12-10 HH:MM:SS
       Updated: 2025-12-10 HH:MM:SS  ← Timestamp updated
   -----------------------------------
   ```

### Step 7: Delete Task

1. Select option `4` (Delete Task)
2. Enter task ID: `<uuid-2>` (from "Call parents" task)
3. Confirm deletion: `y` or `yes`
4. **Expected**: Task removed from system

### Step 8: View Final State

1. Select option `1` (View All Tasks)
2. **Expected Output**: Only "Buy groceries" task remains (completed status)
   ```
   ID: <uuid-1>
   [✓] Buy groceries
       Description: Milk, eggs, bread
       Created: 2025-12-10 HH:MM:SS
       Updated: 2025-12-10 HH:MM:SS
   -----------------------------------
   ```

### Step 9: Exit Application

1. Select option `7` (Exit)
2. **Expected**: Application exits cleanly

### Step 10: Verify Data Loss

1. Re-run the application
2. Select option `1` (View All Tasks)
3. **Expected**: "No tasks found" message (in-memory storage cleared)

## Validation Checklists

### Success Criteria (from spec.md)

- [ ] **SC-001**: Task creation and display completes within 3 seconds
- [ ] **SC-002**: Full test scenario completes in under 2 minutes
- [ ] **SC-003**: All 5 operations work without errors (Add, View, Update, Delete, Mark)
- [ ] **SC-004**: Clear error messages for validation failures
- [ ] **SC-005**: Menu is intuitive without external documentation
- [ ] **SC-006**: Task list displays clearly formatted
- [ ] **SC-007**: Menu selections respond within 100ms

### Error Handling Tests

Test these scenarios to verify error handling:

1. **Empty Title**:
   - Add task with empty title → Error: "Title cannot be empty"

2. **Title Too Long**:
   - Add task with 101-character title → Error: "Title must be 100 characters or less"

3. **Description Too Long**:
   - Add task with 501-character description → Error: "Description must be 500 characters or less"

4. **Invalid Task ID**:
   - Update/Delete/Mark with non-existent UUID → Error: "Task not found"

5. **Invalid Menu Choice**:
   - Enter `8` or `0` or `abc` → Error: "Invalid choice. Please enter 1-7"

6. **Empty Task List**:
   - View when no tasks exist → Message: "No tasks found. Start by adding a new task!"

## Troubleshooting

### Application won't start

- Verify Python 3.13+ installed: `python --version`
- Ensure virtual environment activated
- Check for typos in module path

### UUID not copying correctly

- Use mouse to select full UUID from terminal
- Or manually type (error message will show if incorrect)

### Tasks not persisting between runs

- **This is expected behavior** - Phase I uses in-memory storage only
- All data lost when application exits (per spec FR-016)
