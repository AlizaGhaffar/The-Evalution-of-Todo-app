# Feature Specification: TODO Console App

**Feature Branch**: `001-todo-console-app`
**Created**: 2025-12-10
**Status**: Draft
**Input**: User description: "Build command-line todo application with in-memory storage - 5 features: Add, Delete, Update, View, Mark Complete/Incomplete"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add and View Tasks (Priority: P1)

Users can add new tasks with titles and optional descriptions, then view all their tasks in a formatted list.

**Why this priority**: Core functionality - without adding and viewing tasks, the app has no value. This is the minimum viable product.

**Independent Test**: Can be fully tested by launching the app, adding 2-3 tasks (some with descriptions, some without), and viewing the complete list with status indicators.

**Acceptance Scenarios**:

1. **Given** app is running, **When** user selects "Add New Task" and enters title "Buy groceries" with description "Milk, eggs", **Then** task is created with pending status and displayed with ID
2. **Given** app is running, **When** user selects "Add New Task" and enters title "Call mom" with no description, **Then** task is created with pending status and empty description
3. **Given** tasks exist in system, **When** user selects "View All Tasks", **Then** all tasks are displayed with status indicators [○] for pending, ID, title, description, and timestamps

---

### User Story 2 - Mark Tasks Complete/Incomplete (Priority: P2)

Users can toggle task status between pending and completed to track progress.

**Why this priority**: Essential for task management - users need to mark tasks as done. Builds on P1 by adding state management.

**Independent Test**: Can be fully tested by adding a task, marking it complete (status changes to [✓]), marking it pending again (status changes to [○]), and viewing the updated status.

**Acceptance Scenarios**:

1. **Given** task "Buy groceries" exists with pending status, **When** user selects "Mark Task Complete" and enters task ID, **Then** task status changes to completed [✓] and updated_at timestamp refreshes
2. **Given** task "Buy groceries" exists with completed status, **When** user selects "Mark Task Pending" and enters task ID, **Then** task status changes to pending [○] and updated_at timestamp refreshes

---

### User Story 3 - Update Tasks (Priority: P3)

Users can modify existing task titles and descriptions to correct mistakes or update information.

**Why this priority**: Nice-to-have for task management - users can work around by deleting and recreating tasks, but updating is more convenient.

**Independent Test**: Can be fully tested by adding a task, updating its title from "Call mom" to "Call parents" and/or description, then viewing the updated task details.

**Acceptance Scenarios**:

1. **Given** task "Call mom" exists, **When** user selects "Update Task", enters task ID, and provides new title "Call parents", **Then** task title is updated and updated_at timestamp refreshes
2. **Given** task exists with description, **When** user selects "Update Task", enters task ID, and provides new description, **Then** task description is updated and updated_at timestamp refreshes

---

### User Story 4 - Delete Tasks (Priority: P4)

Users can remove tasks they no longer need.

**Why this priority**: Important for task list maintenance but not essential for basic task tracking. Users can work around by ignoring tasks.

**Independent Test**: Can be fully tested by adding a task, deleting it by ID with confirmation, and verifying it no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** task "Call parents" exists, **When** user selects "Delete Task", enters task ID, and confirms deletion, **Then** task is removed from system and no longer appears in view
2. **Given** user selects "Delete Task" and enters task ID, **When** user cancels confirmation prompt, **Then** task is NOT deleted and remains in system

---

### Edge Cases

- What happens when user enters invalid task ID for update/delete/status change? System displays error message "Task not found" and returns to menu
- What happens when user enters empty title when adding task? System displays error message "Title cannot be empty" and prompts again
- What happens when user enters title longer than 100 characters? System displays error message "Title must be 100 characters or less" and prompts again
- What happens when user enters description longer than 500 characters? System displays error message "Description must be 500 characters or less" and prompts again
- What happens when user enters invalid menu choice (e.g., 8, 0, or letters)? System displays error message "Invalid choice. Please enter 1-7" and shows menu again
- What happens when there are no tasks and user selects "View All Tasks"? System displays "No tasks found. Start by adding a new task!"

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to add new tasks with required title (1-100 characters) and optional description (max 500 characters)
- **FR-002**: System MUST auto-generate unique UUID for each task upon creation
- **FR-003**: System MUST auto-generate created_at timestamp when task is created
- **FR-004**: System MUST auto-update updated_at timestamp whenever task is modified
- **FR-005**: System MUST set default status as "pending" for newly created tasks
- **FR-006**: System MUST display all tasks with status indicators ([✓] for completed, [○] for pending)
- **FR-007**: System MUST allow users to update task title and/or description by task ID
- **FR-008**: System MUST allow users to delete tasks by task ID with confirmation prompt
- **FR-009**: System MUST allow users to toggle task status between "pending" and "completed" by task ID
- **FR-010**: System MUST validate title is non-empty and max 100 characters
- **FR-011**: System MUST validate description is max 500 characters (optional field)
- **FR-012**: System MUST validate task ID exists before performing update/delete/status change operations
- **FR-013**: System MUST validate status is only "pending" or "completed"
- **FR-014**: System MUST display error messages for invalid inputs and return to menu
- **FR-015**: System MUST provide numbered menu with 7 options (View, Add, Update, Delete, Mark Complete, Mark Pending, Exit)
- **FR-016**: System MUST store tasks in-memory (data lost on app restart)
- **FR-017**: System MUST format task display with ID, status indicator, title, description, created_at, and updated_at timestamps
- **FR-018**: System MUST allow users to exit the application cleanly

### Key Entities

- **Task**: Represents a single todo item with unique identifier (UUID), title (string, 1-100 chars), description (string, optional, max 500 chars), status (enum: pending or completed), created_at timestamp (datetime, auto-generated), and updated_at timestamp (datetime, auto-updated on changes)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task and see it in the list within 3 seconds
- **SC-002**: Users can complete the test scenario (add 2 tasks, view, update 1, mark 1 complete, delete 1, view final result) in under 2 minutes
- **SC-003**: All 5 core operations (Add, View, Update, Delete, Mark Complete/Pending) work without errors when given valid input
- **SC-004**: System provides clear, actionable error messages for all validation failures (empty title, invalid ID, exceeding character limits)
- **SC-005**: Menu interaction is intuitive - users can navigate all features without instructions beyond the menu display
- **SC-006**: Task list displays all information clearly formatted and readable in console output
- **SC-007**: Application responds to all menu selections within 100 milliseconds

## Assumptions

- Users run the application from command line with Python 3.13+ installed
- Users interact with one task at a time (no bulk operations needed in Phase I)
- Task IDs are displayed to users in full UUID format (no shortened display needed)
- Timestamps display in standard datetime format (YYYY-MM-DD HH:MM:SS)
- Application runs as single-user, single-session (no concurrent access)
- In-memory storage is acceptable for Phase I demo purposes
- Users understand data will be lost when application closes

## Out of Scope

- Data persistence to files or databases
- Task search, filtering, or sorting capabilities
- Task categories, tags, or labels
- Task priorities or due dates
- Recurring tasks
- Task notes or comments beyond single description field
- Multi-user support or authentication
- Task sharing or collaboration features
- Undo/redo functionality
- Task import/export
- Configuration or settings
