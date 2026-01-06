# Tasks: In-Memory Python Console Todo App

**Feature**: In-Memory Python Console Todo App
**Date**: 2026-01-06
**Spec**: specs/1-console-todo-app/spec.md
**Plan**: specs/1-console-todo-app/plan.md

## Implementation Strategy

This implementation follows a phased approach where each user story is developed independently with clear test criteria. The MVP will initially support only the core "Add Todo" functionality, followed by incremental additions of other features.

## Dependencies

- User Story 1 (Add Todo) must be completed before User Story 2 (View Todo) can be fully tested
- User Story 2 provides foundation for User Stories 3, 4, and 5 (Update, Delete, Mark Complete/Pending)

## Parallel Execution Opportunities

- Within each user story phase, model, service, and CLI tasks can often run in parallel
- Unit tests can be developed alongside implementation components

---

## Phase 1: Setup Tasks

- [X] T001 Create project directory structure (src/models/, src/services/, cli/, tests/unit/, tests/integration/)
- [X] T002 Create main application entry point file (cli/main.py)
- [ ] T003 Set up project documentation files

## Phase 2: Foundational Tasks

- [X] T004 [P] Implement Todo data model in src/models/todo.py
- [X] T005 [P] Implement TodoService in src/services/todo_service.py
- [X] T006 [P] Create CLI helper functions in cli/helpers.py
- [X] T007 Set up basic menu structure in cli/main.py

## Phase 3: User Story 1 - Add Todo Items (Priority: P1)

**Goal**: Enable users to add new todo items to their list so that they can track tasks they need to complete.

**Independent Test**: Can be fully tested by launching the application, selecting the add option, entering a title, and verifying the todo appears in the list with a unique ID and pending status.

- [X] T008 [US1] Create Todo class with id, title, and completed attributes in src/models/todo.py
- [X] T009 [US1] Implement input validation for todo titles (non-empty) in src/models/todo.py
- [X] T010 [US1] Implement add_todo method in TodoService that creates new todos with unique IDs and pending status
- [X] T011 [US1] Implement ID generation logic in TodoService to ensure uniqueness
- [X] T012 [US1] Create add todo menu option and handler in cli/main.py
- [X] T013 [US1] Implement user input prompting for todo title in cli/main.py
- [X] T014 [US1] Display success/error messages when adding todo in cli/main.py
- [X] T015 [US1] Create unit tests for Todo model validation in tests/unit/test_todo.py
- [X] T016 [US1] Create unit tests for TodoService add_todo functionality in tests/unit/test_todo_service.py
- [X] T017 [US1] Verify acceptance scenario: add valid todo with unique ID and pending status

## Phase 4: User Story 2 - View Todo Items (Priority: P1)

**Goal**: Allow users to view all their todo items so that they can see what tasks they have to complete.

**Independent Test**: Can be fully tested by adding a few todo items and then viewing the complete list with their IDs and completion status.

- [X] T018 [US2] Implement get_all_todos method in TodoService to return all todos
- [X] T019 [US2] Implement display todos functionality in cli/main.py
- [X] T020 [US2] Format output to show ID, title, and completion status clearly
- [X] T021 [US2] Handle case where no todos exist with appropriate message
- [X] T022 [US2] Create view todos menu option and handler in cli/main.py
- [X] T023 [US2] Integrate with existing add todo functionality to verify combined behavior
- [X] T024 [US2] Create unit tests for get_all_todos method in tests/unit/test_todo_service.py
- [X] T025 [US2] Create integration tests for add and view workflows in tests/integration/test_cli.py
- [X] T026 [US2] Verify acceptance scenarios: view multiple todos and handle empty list

## Phase 5: User Story 3 - Mark Todo Items Complete/Pending (Priority: P2)

**Goal**: Enable users to mark todo items as complete or pending so that they can track their progress on tasks.

**Independent Test**: Can be fully tested by viewing todos, selecting one to mark as complete, and verifying the status change is reflected when viewing the list again.

- [X] T027 [US3] Implement toggle_todo_status method in TodoService to change completion status
- [X] T028 [US3] Implement get_todo_by_id method in TodoService for lookup functionality
- [X] T029 [US3] Create mark complete/pending menu option and handler in cli/main.py
- [X] T030 [US3] Implement user input prompting for todo ID in cli/main.py
- [X] T031 [US3] Add validation to ensure todo exists before toggling status
- [X] T032 [US3] Display status change confirmation in cli/main.py
- [X] T033 [US3] Create unit tests for toggle_todo_status functionality in tests/unit/test_todo_service.py
- [X] T034 [US3] Verify acceptance scenarios: mark pending to complete and complete to pending

## Phase 6: User Story 4 - Update Todo Items (Priority: P2)

**Goal**: Allow users to update their todo items so that they can modify titles or other details.

**Independent Test**: Can be fully tested by selecting a todo to update, changing its title, and verifying the change is reflected in the list.

- [X] T035 [US4] Implement update_todo method in TodoService to modify todo title
- [X] T036 [US4] Add validation to prevent empty titles during update in TodoService
- [X] T037 [US4] Create update todo menu option and handler in cli/main.py
- [X] T038 [US4] Implement user input prompting for todo ID and new title in cli/main.py
- [X] T039 [US4] Add validation to ensure todo exists before updating
- [X] T040 [US4] Display update confirmation in cli/main.py
- [X] T041 [US4] Create unit tests for update_todo functionality in tests/unit/test_todo_service.py
- [X] T042 [US4] Verify acceptance scenarios: update existing todo and handle invalid ID

## Phase 7: User Story 5 - Delete Todo Items (Priority: P2)

**Goal**: Enable users to delete todo items so that they can remove tasks that are no longer needed.

**Independent Test**: Can be fully tested by selecting a todo to delete and verifying it no longer appears in the list.

- [X] T043 [US5] Implement delete_todo method in TodoService to remove todo by ID
- [X] T044 [US5] Create delete todo menu option and handler in cli/main.py
- [X] T045 [US5] Implement user input prompting for todo ID to delete in cli/main.py
- [X] T046 [US5] Add validation to ensure todo exists before deleting
- [X] T047 [US5] Display deletion confirmation in cli/main.py
- [X] T048 [US5] Update get_all_todos to ensure deleted items don't appear
- [X] T049 [US5] Create unit tests for delete_todo functionality in tests/unit/test_todo_service.py
- [X] T050 [US5] Verify acceptance scenarios: delete existing todo and handle invalid ID

## Phase 8: Polish & Cross-Cutting Concerns

- [X] T051 Implement continuous loop until user explicitly exits in cli/main.py
- [X] T052 Add comprehensive error handling and user-friendly error messages
- [X] T053 Implement input validation for all user inputs across the application
- [X] T054 Handle edge case: invalid menu options with appropriate error messages
- [X] T055 Ensure special characters in todo titles are handled properly
- [X] T056 Add inline comments explaining logic in all Python files
- [X] T057 Add docstrings to all functions and classes
- [X] T058 Create integration tests for full user workflows in tests/integration/test_cli.py
- [X] T059 Verify all functional requirements (FR-001 through FR-012) are met
- [X] T060 Run complete application test with all features working together
- [X] T061 Ensure application runs with `python main.py` as required
- [X] T062 Perform final code review for simplicity and readability