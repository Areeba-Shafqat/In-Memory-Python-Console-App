# Tasks: Intelligent Recurring Tasks and Due Date Reminders

**Input**: Design documents from `/specs/003-intelligent-recurring-due/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are OPTIONAL - only include them if explicitly requested in the feature specification or if TDD approach is desired. This feature spec does not explicitly request tests, so they are NOT included.

**Organization**: Tasks are organized by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown assume single project structure as per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Verify project structure exists (src/models/, src/storage/, src/commands/, src/cli/)
- [X] T002 Verify Python 3.13+ and UV environment configured
- [X] T003 [P] Verify existing tests pass (test_workflow.py)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Add due_date field to Task model in src/models/task.py
- [X] T005 [P] Add recurrence field to Task model in src/models/task.py
- [X] T006 [P] Add is_overdue() helper method to Task in src/models/task.py
- [X] T007 [P] Add is_upcoming(hours=24) helper method to Task in src/models/task.py
- [X] T008 Add calculate_next_due() function in src/storage/in_memory_repo.py
- [X] T009 Update Task __post_init__ validation for new fields in src/models/task.py
- [X] T010 [P] [US1] Add set_due_date() method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [X] T011 [P] [US1] Add set_recurrence() method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [X] T012 [P] [US1] Add get_overdue_tasks() method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [X] T013 [P] [US1] Add get_upcoming_tasks() method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [X] T014 [US1] Add toggle_complete() with recurrence logic in src/storage/in_memory_repo.py
- [X] T015 [P] [US1] Add set_due_date_command() to TaskCommands in src/commands/task_commands.py
- [X] T016 [P] [US1] Add set_recurrence_command() to TaskCommands in src/commands/task_commands.py
- [X] T017 [US1] Add toggle_complete_command() to TaskCommands in src/commands/task_commands.py
- [X] T018 [US1] Add show_alerts() to TaskCommands in src/commands/task_commands.py
- [X] T019 [US1] Add handle_set_due_date() handler in src/cli/interface.py
- [X] T020 [US1] Add handle_set_recurrence() handler in src/cli/interface.py
- [X] T021 [US1] Integrate 'due <id>' and 'recur <id>' commands into CLI in src/cli/interface.py
- [X] T022 [US1] Update list display with due/recurrence/indicators in src/cli/interface.py
- [X] T023 [US1] Add show_alerts() call on startup and after list in src/cli/interface.py
- [X] T024 [US1] Update menu display to show new commands in src/cli/interface.py
- [X] T025 [US1] Enhance handle_mark_task() for recurring tasks in src/cli/interface.py

---

## Phase 4: User Story 2 - Set Recurring Pattern for Task (Priority: P1)

**Goal**: Allow users to mark tasks as recurring (daily/weekly/monthly/yearly) and display recurrence in list view

**Independent Test**: Set recurrence pattern on a task and verify it displays correctly in list view

### Implementation for User Story 2

- [ ] T018 [P] [US2] Add set_recurrence() method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [ ] T019 [P] [US2] Add set_recurrence_command() to TaskCommands in src/commands/task_commands.py
- [ ] T020 [US2] Add handle_set_recurrence() handler in src/cli/interface.py
- [ ] T021 [US2] Integrate 'recur <id>' command into CLI command loop in src/cli/interface.py
- [ ] T022 [US2] Update list display to show "Recur: pattern" or "Recur: -" in src/cli/interface.py
- [ ] T023 [US2] Add recurrence pattern validation in src/storage/in_memory_repo.py
- [ ] T024 [US2] Add error handling for missing due_date before setting recurrence in src/storage/in_memory_repo.py
- [ ] T025 [US2] Update menu display to show 'recur' command in src/cli/interface.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - View Tasks with Due Date Indicators (Priority: P2)

**Goal**: Display visual indicators ([OVERDUE], [SOON]) in task list based on due date status

**Independent Test**: Create tasks with various due dates and verify appropriate indicators appear in list view

### Implementation for User Story 3

- [ ] T026 [P] [US3] Add get_overdue_tasks() method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [ ] T027 [P] [US3] Add get_upcoming_tasks(hours=24) method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [ ] T028 [US3] Add indicator logic to list display in src/cli/interface.py
- [ ] T029 [US3] Display [OVERDUE] for past-due incomplete tasks in src/cli/interface.py
- [ ] T030 [US3] Display [SOON] for tasks due within 24 hours in src/cli/interface.py
- [ ] T031 [US3] Update task display format to include indicators before title in src/cli/interface.py
- [ ] T032 [US3] Test indicator logic with edge cases (exactly 24h, midnight boundary) in src/cli/interface.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Display Reminders on App Launch and List (Priority: P2)

**Goal**: Show highlighted alerts section on app startup and after list command with overdue/upcoming task summaries

**Independent Test**: Launch app or run list with overdue/upcoming tasks and verify reminders section appears

### Implementation for User Story 4

- [ ] T033 [P] [US4] Add show_alerts() method to InMemoryTaskRepository in src/storage/in_memory_repo.py
- [ ] T034 [P] [US4] Add show_alerts_command() to TaskCommands in src/commands/task_commands.py
- [ ] T035 [US4] Call show_alerts() on app startup in src/cli/interface.py start() method
- [ ] T036 [US4] Call show_alerts() after list command in src/cli/interface.py handle_list_tasks()
- [ ] T037 [US4] Format reminders section with OVERDUE and DUE SOON counts in src/cli/interface.py
- [ ] T038 [US4] Display task titles and IDs in reminders output in src/cli/interface.py
- [ ] T039 [US4] Hide reminders section when no overdue/upcoming tasks in src/cli/interface.py

**Checkpoint**: All P1 and P2 stories should now be independently functional

---

## Phase 7: User Story 5 - Complete Recurring Task and Verify Auto-Create (Priority: P3)

**Goal**: Automatically create new task instance when marking a recurring task complete, preserving all properties

**Independent Test**: Create recurring task, mark complete, verify new instance appears with correct next due date

### Implementation for User Story 5

- [ ] T040 [P] [US5] Enhance toggle_complete() in InMemoryTaskRepository with recurrence logic in src/storage/in_memory_repo.py
- [ ] T041 [P] [US5] Add new task creation with next due date in src/storage/in_memory_repo.py
- [ ] T042 [US5] Copy all properties (title, priority, tags) to new instance in src/storage/in_memory_repo.py
- [ ] T043 [US5] Append "[Recurred from ID X]" note to completed task description in src/storage/in_memory_repo.py
- [ ] T044 [US5] Print confirmation message with new task details in src/commands/task_commands.py
- [ ] T045 [US5] Handle month-end edge cases in calculate_next_due() in src/storage/in_memory_repo.py
- [ ] T046 [US5] Handle leap year edge cases in calculate_next_due() in src/storage/in_memory_repo.py
- [ ] T047 [US5] Test recurring completion with daily pattern in src/storage/in_memory_repo.py
- [ ] T048 [US5] Test recurring completion with weekly pattern in src/storage/in_memory_repo.py
- [ ] T049 [US5] Test recurring completion with monthly pattern in src/storage/in_memory_repo.py
- [ ] T050 [US5] Test recurring completion with yearly pattern in src/storage/in_memory_repo.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T051 [P] Update README.md with new command examples (due, recur)
- [ ] T052 [P] Add quickstart demo flow to README.md
- [ ] T053 [P] Verify backward compatibility with existing tasks (no due_date/recurrence)
- [ ] T054 Run quickstart.md validation scenarios
- [ ] T055 Code cleanup and refactoring (ensure functions <30 lines)
- [ ] T056 Verify type hints on all new functions
- [ ] T057 Verify docstrings on all public functions
- [ ] T058 Test edge cases from spec (month-end, leap year, past dates)
- [ ] T059 Verify all error messages are helpful and user-friendly
- [ ] T060 [P] Run existing test suite to ensure no regressions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 - Set Due Date (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 - Set Recurrence (P1)**: Can start after Foundational (Phase 2) - Independent of US1
- **User Story 3 - Indicators (P2)**: Can start after Foundational (Phase 2) - Depends on US1 (due dates must exist)
- **User Story 4 - Reminders (P2)**: Can start after Foundational (Phase 2) - Depends on US3 (indicators logic)
- **User Story 5 - Recurring Completion (P3)**: Can start after Foundational (Phase 2) - Depends on US2 (recurrence must exist)

### Within Each User Story

- Models before services
- Services before endpoints/handlers
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

**Phase 1 (Setup)**:
- T003 can run in parallel with T001-T002

**Phase 2 (Foundational)**:
- T004, T005, T006, T007 can all run in parallel (different methods in same file)
- T008 depends on T004-T007 completion (uses Task fields)

**Phase 3 (US1)**:
- T010, T011 can run in parallel (different files)
- T012-T017 must follow sequentially (CLI integration depends on commands)

**Phase 4 (US2)**:
- T018, T019 can run in parallel (different files)
- T020-T025 must follow sequentially

**Phase 5 (US3)**:
- T026, T027 can run in parallel (different methods in same file)
- T028-T032 must follow sequentially

**Phase 6 (US4)**:
- T033, T034 can run in parallel (different files)
- T035-T039 must follow sequentially

**Phase 7 (US5)**:
- T040, T041 can run in parallel (same method, different logic blocks)
- T042-T046 can run in parallel (edge case handling)
- T047-T050 can run in parallel (different test scenarios)

**Phase 8 (Polish)**:
- T051, T052, T053, T060 can all run in parallel (different files)

---

## Parallel Example: User Story 1

```bash
# Launch all repository and command tasks for User Story 1 together:
Task: "Add set_due_date() method to InMemoryTaskRepository in src/storage/in_memory_repo.py"
Task: "Add set_due_date_command() to TaskCommands in src/commands/task_commands.py"

# After T010-T011 complete, launch CLI integration:
Task: "Add handle_set_due_date() handler in src/cli/interface.py"
Task: "Update list display to show due dates in src/cli/interface.py"
```

---

## Parallel Example: User Story 5 (Recurring Completion)

```bash
# Launch all test scenarios in parallel after implementation:
Task: "Test recurring completion with daily pattern"
Task: "Test recurring completion with weekly pattern"
Task: "Test recurring completion with monthly pattern"
Task: "Test recurring completion with yearly pattern"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test due date setting and display independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (due dates) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (recurrence) → Test independently → Deploy/Demo
4. Add User Story 3 (indicators) → Test independently → Deploy/Demo
5. Add User Story 4 (reminders) → Test independently → Deploy/Demo
6. Add User Story 5 (auto-create) → Test independently → Deploy/Demo (Full Feature!)
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (due dates)
   - Developer B: User Story 2 (recurrence)
   - Developer C: User Story 3 (indicators) - after US1 complete
3. After US1-US3 complete:
   - Developer A: User Story 4 (reminders)
   - Developer B: User Story 5 (recurring completion)
4. Stories complete and integrate independently

---

## Task Summary

| Phase | User Story | Task Count | Priority |
|-------|-----------|------------|----------|
| Phase 1 | Setup | 3 | - |
| Phase 2 | Foundational | 5 | - |
| Phase 3 | US1: Set Due Date | 8 | P1 |
| Phase 4 | US2: Set Recurrence | 8 | P1 |
| Phase 5 | US3: Indicators | 7 | P2 |
| Phase 6 | US4: Reminders | 7 | P2 |
| Phase 7 | US5: Auto-Create | 11 | P3 |
| Phase 8 | Polish | 10 | - |
| **Total** | **All** | **59** | **- |

**MVP Scope**: Phases 1-3 (16 tasks) - Due date functionality only
**Full Feature**: All phases (59 tasks) - Complete intelligent automation

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All code must follow constitution: type hints, docstrings, PEP 8, functions <30 lines
- Backward compatibility mandatory: existing tasks must work unchanged
