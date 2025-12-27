---
description: "Task list for Todo CLI Application implementation"
---

# Tasks: Todo CLI Application

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure with src/, tests/ directories
- [X] T002 Initialize Python project with proper configuration
- [X] T003 [P] Create src/models/, src/services/, src/cli/, src/lib/ directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task model in src/models/task.py based on data model specification
- [X] T005 [P] Create in-memory storage service in src/services/storage_service.py
- [X] T006 Create validators module in src/lib/validators.py for input validation
- [X] T007 [P] Setup basic CLI framework in src/cli/main.py
- [X] T008 Configure error handling utilities in src/lib/errors.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks with title, description, and auto-generated unique ID with incomplete status

**Independent Test**: Can be fully tested by running the application and using the add command to create tasks, which then appear in the task list with unique IDs and proper status.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Contract test for add_task function in tests/contract/test_task_service.py
- [ ] T010 [P] [US1] Integration test for add task user journey in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T011 [P] [US1] Create Task model with validation in src/models/task.py (refine from T004)
- [X] T012 [US1] Implement add_task service in src/services/task_service.py
- [X] T013 [US1] Add task creation functionality to CLI interface in src/cli/main.py
- [X] T014 [US1] Add validation for task title in src/lib/validators.py (refine from T006)
- [X] T015 [US1] Add error handling for invalid inputs in src/lib/errors.py (refine from T008)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Display all tasks with their IDs, titles, descriptions, and completion status in a clear, readable format

**Independent Test**: Can be fully tested by adding tasks and then viewing them to verify they appear correctly with proper formatting and status indicators.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T016 [P] [US2] Contract test for list_tasks function in tests/contract/test_task_service.py
- [ ] T017 [P] [US2] Contract test for get_task function in tests/contract/test_task_service.py

### Implementation for User Story 2

- [X] T018 [P] [US2] Implement list_tasks service in src/services/task_service.py (add to existing file)
- [X] T019 [US2] Implement get_task service in src/services/task_service.py (add to existing file)
- [X] T020 [US2] Add view tasks functionality to CLI interface in src/cli/main.py
- [X] T021 [US2] Add formatting utilities for task display in src/lib/formatters.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Allow users to toggle the completion status of any task by its unique ID

**Independent Test**: Can be fully tested by marking tasks as complete/incomplete and verifying the status changes are reflected when viewing the task list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US3] Contract test for toggle_task_completion function in tests/contract/test_task_service.py

### Implementation for User Story 3

- [X] T023 [US3] Implement toggle_task_completion service in src/services/task_service.py (add to existing file)
- [X] T024 [US3] Add toggle functionality to CLI interface in src/cli/main.py
- [X] T025 [US3] Add validation for task ID existence in src/lib/validators.py (refine existing)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Allow users to update task titles and descriptions by task ID

**Independent Test**: Can be fully tested by updating task details and verifying the changes are reflected when viewing the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US4] Contract test for update_task function in tests/contract/test_task_service.py

### Implementation for User Story 4

- [X] T027 [US4] Implement update_task service in src/services/task_service.py (add to existing file)
- [X] T028 [US4] Add update functionality to CLI interface in src/cli/main.py
- [X] T029 [US4] Add validation for update inputs in src/lib/validators.py (refine existing)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Allow users to remove any task by its unique ID

**Independent Test**: Can be fully tested by deleting tasks and verifying they no longer appear in the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US5] Contract test for delete_task function in tests/contract/test_task_service.py

### Implementation for User Story 5

- [X] T031 [US5] Implement delete_task service in src/services/task_service.py (add to existing file)
- [X] T032 [US5] Add delete functionality to CLI interface in src/cli/main.py
- [X] T033 [US5] Add validation for delete operations in src/lib/validators.py (refine existing)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T034 [P] Complete CLI menu interface with all 5 operations in src/cli/main.py
- [X] T035 Add comprehensive error handling for all edge cases in src/lib/errors.py
- [X] T036 [P] Add comprehensive input validation in src/lib/validators.py
- [X] T037 [P] Add unit tests for all services in tests/unit/
- [X] T038 Add integration tests for all user stories in tests/integration/
- [X] T039 Run full application validation and user experience testing

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with other stories but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for add_task function in tests/contract/test_task_service.py"
Task: "Integration test for add task user journey in tests/integration/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Create Task model with validation in src/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence