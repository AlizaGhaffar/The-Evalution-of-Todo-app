# Research: TODO Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-10
**Purpose**: Resolve technical decisions for in-memory Python console TODO app

## Decisions

### Decision 1: Data Structure for Task Storage

**Chosen**: Python dictionary with UUID keys mapping to Task dataclass instances

**Rationale**:
- O(1) lookup by UUID for update/delete/status operations
- Native Python type (no dependencies)
- Simple iteration for view all tasks
- Dataclass provides clean validation and immutability where needed

**Alternatives Considered**:
- List of Task objects: O(n) lookups, slower for ID-based operations
- Task instances only without dict wrapper: No centralized storage abstraction

### Decision 2: Task Identifiers

**Chosen**: Python uuid.uuid4() for unique task IDs

**Rationale**:
- Guaranteed uniqueness without counter management
- Standard library (uuid module)
- Industry-standard format
- No collision risk even with rapid task creation

**Alternatives Considered**:
- Sequential integers: Requires counter state management, gaps after deletion
- Shortened IDs: Adds complexity for minimal benefit in console app

### Decision 3: Input Validation Strategy

**Chosen**: Validation in TodoService business logic layer

**Rationale**:
- Centralized error handling
- Reusable validation logic
- Clear separation: models define rules, service enforces them
- Easy to add custom error messages

**Alternatives Considered**:
- Validation in models only: Harder to customize error messages for UX
- Validation in UI layer: Duplicates logic if multiple interfaces added later

### Decision 4: Menu Loop Architecture

**Chosen**: Infinite while loop with match/case statement (Python 3.10+ feature)

**Rationale**:
- Clean, readable menu dispatch
- Modern Python idiom (pattern matching)
- Easy to extend with new menu options
- Natural exit condition (break on choice 7)

**Alternatives Considered**:
- Dictionary dispatch: More compact but less readable for simple menu
- If/elif chain: Works but match/case is more Pythonic for Python 3.13+

### Decision 5: Console Display Format

**Chosen**: Multi-line formatted string with status symbols [✓] [○]

**Rationale**:
- Clear visual distinction between completed/pending
- Readable in all console environments
- No color dependencies (stays simple)
- Matches spec requirements exactly

**Alternatives Considered**:
- Single-line per task: Too cramped for description + timestamps
- Color-coded status: Requires colorama or similar (violates zero-dependency rule)

### Decision 6: Timestamp Management

**Chosen**: datetime.datetime.now() at creation/update time

**Rationale**:
- Standard library (datetime module)
- Automatic precision (microseconds)
- Easy formatting for display (strftime)
- No timezone complexity needed for single-user console app

**Alternatives Considered**:
- Unix timestamps (seconds since epoch): Less human-readable
- ISO 8601 strings: Extra conversion overhead for comparison operations

## Best Practices Applied

### Python 3.13+ Features
- Type hints on all functions (PEP 484)
- Dataclasses for Task model (PEP 557)
- Match/case for menu dispatch (PEP 634)
- Union types with `|` operator (PEP 604)

### Clean Code Principles
- Single Responsibility: Each class has one clear purpose
- Dependency Injection: TodoService receives storage instance
- Tell, Don't Ask: Service methods encapsulate task operations
- Error Handling: Explicit Result types or exceptions with clear messages

### Console UX Patterns
- Clear menu with numbered options
- Confirmation prompts for destructive actions (delete)
- Error messages that explain what went wrong and how to fix it
- Consistent formatting across all output
- Empty state handling ("No tasks found" message)

## Technology Stack Summary

| Component | Technology | Justification |
|-----------|------------|---------------|
| Language | Python 3.13+ | Spec requirement, modern features |
| Task Model | dataclasses | Clean data validation, type safety |
| Storage | dict[str, Task] | O(1) lookups, standard library |
| IDs | uuid.uuid4() | Uniqueness guarantee, standard library |
| Timestamps | datetime.datetime | Standard library, sufficient precision |
| Menu | match/case | Modern Python, readable dispatch |
| Validation | Service layer | Centralized, reusable logic |
| Project Tool | UV | Spec requirement for venv management |

## Open Questions

None - all technical decisions resolved for Phase I implementation.
