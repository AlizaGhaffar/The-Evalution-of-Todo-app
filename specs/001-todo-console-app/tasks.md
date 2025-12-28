# Tasks: TODO Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Not requested in specification - focusing on working implementation with manual testing via quickstart.md

**Organization**: Tasks grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Paths shown below use single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure (src/todo/, specs/, history/)
- [X] T002 [P] Initialize pyproject.toml with Python 3.13+ requirement and UV configuration
- [X] T003 [P] Create README.md with project overview and setup instructions
- [X] T004 [P] Create src/todo/__init__.py package marker file

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 [P] Create Task dataclass in src/todo/models.py with all 6 attributes (id, title, description, status, created_at, updated_at) and validation methods
- [X] T006 [P] Implement InMemoryStorage class in src/todo/storage.py with dict-based CRUD operations (add, get, get_all, update, delete, exists)
- [X] T007 Create TodoService class in src/todo/core.py with storage injection and validation logic stub
- [X] T008 [P] Implement display formatting functions in src/todo/utils.py (display_task, display_tasks_list, format_timestamp)
- [X] T009 [P] Implement input helper functions in src/todo/utils.py (get_input, get_optional_input, confirm_action)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks with titles and optional descriptions, then view all their tasks in a formatted list

**Independent Test**: Launch app, add 2-3 tasks (some with descriptions, some without), view complete list with status indicators

### Implementation for User Story 1

- [X] T010 [US1] Implement create_task method in src/todo/core.py with title/description validation (FR-001, FR-010, FR-011)
- [X] T011 [US1] Implement get_all_tasks method in src/todo/core.py returning all tasks from storage
- [X] T012 [US1] Create main menu loop structure in src/todo/main.py with 7 numbered options and match/case dispatch
- [X] T013 [US1] Implement "Add New Task" menu handler in src/todo/main.py (option 2) calling create_task
- [X] T014 [US1] Implement "View All Tasks" menu handler in src/todo/main.py (option 1) with formatted display and empty state handling

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently (MVP complete!)

---

## Phase 4: User Story 2 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task status between pending and completed to track progress

**Independent Test**: Add a task, mark it complete (status → [✓]), mark it pending again (status → [○]), view updated status

### Implementation for User Story 2

- [X] T015 [US2] Implement mark_complete method in src/todo/core.py updating status to "completed" and refreshing updated_at timestamp
- [X] T016 [US2] Implement mark_pending method in src/todo/core.py updating status to "pending" and refreshing updated_at timestamp
- [X] T017 [US2] Implement "Mark Task Complete" menu handler in src/todo/main.py (option 5) with ID input and error handling
- [X] T018 [US2] Implement "Mark Task Pending" menu handler in src/todo/main.py (option 6) with ID input and error handling

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Tasks (Priority: P3)

**Goal**: Users can modify existing task titles and descriptions to correct mistakes or update information

**Independent Test**: Add a task, update its title from "Call mom" to "Call parents" and/or description, view updated task details

### Implementation for User Story 3

- [X] T019 [US3] Implement update_task method in src/todo/core.py allowing title and/or description updates with validation and timestamp refresh
- [X] T020 [US3] Implement "Update Task" menu handler in src/todo/main.py (option 3) with ID input, optional title/description prompts, and error handling

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Users can remove tasks they no longer need

**Independent Test**: Add a task, delete it by ID with confirmation, verify it no longer appears in task list

### Implementation for User Story 4

- [X] T021 [US4] Implement delete_task method in src/todo/core.py removing task from storage
- [X] T022 [US4] Implement "Delete Task" menu handler in src/todo/main.py (option 4) with ID input, confirmation prompt, and error handling

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T023 [P] Add comprehensive docstrings to all public functions and classes in src/todo/ modules
- [X] T024 [P] Add type hints to all function signatures across src/todo/ modules (Python 3.13+ syntax)
- [X] T025 Implement "Exit" menu handler in src/todo/main.py (option 7) with clean shutdown
- [X] T026 Add error handling for invalid menu choices with clear error messages
- [X] T027 Add __main__ entry point to src/todo/main.py for `python -m todo.main` execution
- [X] T028 Validate all error messages match spec requirements (FR-014: empty title, long title, long description, invalid ID, invalid choice)
- [ ] T029 Run manual test scenario from specs/001-todo-console-app/quickstart.md and verify all acceptance criteria

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories (MVP!)
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Independent, builds on foundation only
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Independent, builds on foundation only
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Independent, builds on foundation only

### Within Each User Story

- Models/storage in Foundational phase before all stories
- Service methods before menu handlers
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (T005, T006, T008, T009)
- Once Foundational phase completes, all 4 user stories can start in parallel (if team capacity allows)
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: After Foundational Phase

```bash
# Once Phase 2 complete, launch all user stories together (if desired):
Task: "Implement create_task + get_all_tasks + menu handlers for Add/View" (US1)
Task: "Implement mark_complete + mark_pending + menu handlers" (US2)
Task: "Implement update_task + menu handler" (US3)
Task: "Implement delete_task + menu handler" (US4)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add & View Tasks)
4. **STOP and VALIDATE**: Test User Story 1 independently using quickstart.md
5. Demo/validate MVP is working

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (MVP!)
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (T010-T014)
   - Developer B: User Story 2 (T015-T018)
   - Developer C: User Story 3 (T019-T020)
   - Developer D: User Story 4 (T021-T022)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No automated tests requested - manual validation via quickstart.md
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Summary

**Total Tasks**: 29
- Setup: 4 tasks
- Foundational: 5 tasks (blocking)
- User Story 1 (P1 - MVP): 5 tasks
- User Story 2 (P2): 4 tasks
- User Story 3 (P3): 2 tasks
- User Story 4 (P4): 2 tasks
- Polish: 7 tasks

**Parallel Opportunities**: 14 tasks can run in parallel (marked with [P])

**Critical Path**: Setup (4) → Foundational (5) → Any User Story → Polish

**MVP Scope**: User Story 1 only (Add & View Tasks) = 14 total tasks (Setup + Foundational + US1)
