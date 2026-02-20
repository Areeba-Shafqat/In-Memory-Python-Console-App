# Feature Specification: Intelligent Recurring Tasks and Due Date Reminders

**Feature Branch**: `003-intelligent-recurring-due`
**Created**: 2026-02-20
**Status**: Draft
**Input**: User description: "Advanced Level: Intelligent Features for The Evolution of Todo App - recurring tasks (auto-reschedule on completion) and due dates with time-based reminders (visual indicators + basic console alerts)"

## User Scenarios & Testing

### User Story 1 - Set Due Date for Task (Priority: P1)

As a user, I want to assign a due date (and optionally time) to any existing task so that I can track when it needs to be completed and receive visual reminders.

**Why this priority**: This is foundational functionality that enables all time-based features. Without due dates, reminders and overdue detection cannot exist. It's independently testable by setting a due date and verifying it displays correctly.

**Independent Test**: Can be fully tested by setting a due date on a task via command and verifying it appears in the task view with proper formatting.

**Acceptance Scenarios**:

1. **Given** a task exists with ID 5, **When** I set due date "2025-12-25 14:00", **Then** the task displays "Due: 2025-12-25 14:00"
2. **Given** a task exists, **When** I set due date "2025-12-25" (no time), **Then** the task displays "Due: 2025-12-25 00:00" (default midnight)
3. **Given** a task exists, **When** I enter an invalid date format like "25-12-2025", **Then** the system shows "Invalid date format — use YYYY-MM-DD [HH:MM]" and prompts again
4. **Given** a task with no due date, **When** I list tasks, **Then** it shows "Due: -" or "No due date"

---

### User Story 2 - Set Recurring Pattern for Task (Priority: P1)

As a user, I want to mark a task as recurring with patterns (daily, weekly, monthly, yearly) so that it automatically creates a new instance when I complete the current one.

**Why this priority**: This is the second core feature enabling automation. It's independently testable by setting a recurrence pattern, completing the task, and verifying a new instance appears.

**Independent Test**: Can be fully tested by setting a task as "weekly", marking it complete, and verifying a new task with the same properties appears with the next week's date.

**Acceptance Scenarios**:

1. **Given** a task with ID 3 has due date 2025-01-01, **When** I set recurrence to "weekly" and mark it complete, **Then** a new task is created with due date 2025-01-08 and same title/description/priority/tags
2. **Given** a recurring task is completed, **When** I view tasks, **Then** the completed task shows note "Recurred from ID X" and the new instance appears in the list
3. **Given** a task exists, **When** I set recurrence to "daily", **Then** completing it creates a new instance with due date +1 day
4. **Given** a task exists, **When** I set recurrence to "monthly", **Then** completing it creates a new instance with same day next month
5. **Given** a task exists, **When** I set recurrence to "yearly", **Then** completing it creates a new instance with same date next year
6. **Given** a task with no recurrence, **When** I list tasks, **Then** it shows "Recur: -" or "No recurrence"

---

### User Story 3 - View Tasks with Due Date Indicators (Priority: P2)

As a user, I want to see visual indicators in the task list showing which tasks are overdue, due soon (within 24 hours), or future-dated, so I can prioritize my work effectively.

**Why this priority**: This provides immediate visual value and awareness. It depends on due dates being set (P1) but is independently testable as a display feature.

**Independent Test**: Can be fully tested by creating tasks with various due dates (past, within 24h, future) and verifying the list view shows appropriate indicators ([OVERDUE], [SOON], or none).

**Acceptance Scenarios**:

1. **Given** a task has due date in the past (e.g., yesterday), **When** I list tasks, **Then** it shows "[OVERDUE]" indicator with the due date
2. **Given** a task has due date within 24 hours from now, **When** I list tasks, **Then** it shows "[SOON]" indicator with the due date
3. **Given** a task has due date more than 24 hours in the future, **When** I list tasks, **Then** it shows the due date without an indicator
4. **Given** tasks with various due dates, **When** I list tasks, **Then** each shows "Due: YYYY-MM-DD HH:MM | Recur: pattern | [INDICATOR if applicable]"

---

### User Story 4 - Display Reminders on App Launch and List (Priority: P2)

As a user, I want to see a highlighted alert section when I start the app or run the list command showing overdue and upcoming tasks, so I'm immediately aware of urgent items.

**Why this priority**: This provides proactive awareness without requiring me to scan the entire list. It depends on due dates and indicators but is independently testable as an alert display feature.

**Independent Test**: Can be fully tested by launching the app or running list with tasks that have overdue/upcoming dates and verifying a "Reminders" or "Alerts" section appears at the top.

**Acceptance Scenarios**:

1. **Given** there are 2 overdue tasks and 1 task due within 24 hours, **When** I launch the app or run list, **Then** a "Reminders" section appears showing "OVERDUE (2): [task titles]" and "DUE SOON (1): [task titles]"
2. **Given** no tasks are overdue or due soon, **When** I launch the app or run list, **Then** no reminders section is displayed
3. **Given** there are overdue tasks, **When** I view the list, **Then** the reminders section appears before the main task list

---

### User Story 5 - Complete Recurring Task and Verify Auto-Create (Priority: P3)

As a user, I want to mark a recurring task as complete and see the new instance automatically appear, so I can track the next occurrence without manual intervention.

**Why this priority**: This demonstrates the full automation value of recurring tasks. It depends on both due dates and recurrence being set, making it P3.

**Independent Test**: Can be fully tested by creating a weekly recurring task, marking it complete, and verifying the new task appears with correct next date and all properties copied.

**Acceptance Scenarios**:

1. **Given** a task with ID 10 has title "Water plants", due date 2025-01-01, recurrence "weekly", **When** I mark it complete, **Then** task 10 is marked complete with note "Recurred from ID 10" and a new task ID 11 appears with title "Water plants", due date 2025-01-08, recurrence "weekly"
2. **Given** a recurring task with priority "high" and tags ["home", "daily"], **When** I complete it, **Then** the new instance has the same priority "high" and tags ["home", "daily"]
3. **Given** a recurring task is completed, **When** I list all tasks including completed, **Then** I see both the completed original and the new instance

---

### Edge Cases

- What happens when a monthly recurring task is set on the 31st and the next month has only 30 days (or 28/29 for February)? **System should handle gracefully by using the last day of the target month**.
- What happens when a yearly recurring task is set on February 29 (leap year) and the next year is not a leap year? **System should use February 28 for non-leap years**.
- How does the system handle tasks with due dates but no recurrence when marked complete? **They are simply marked complete with no new instance created (existing behavior preserved)**.
- What happens when user enters a due date in the past? **System accepts it (user may be backdating) and immediately shows [OVERDUE] indicator**.
- How are old tasks (created before this feature) displayed? **They show "Due: -" and "Recur: -" with no indicators, maintaining backward compatibility**.
- What happens when completing a recurring task that has no due date set? **System should prompt user to set a due date first, or use current date as the base for recurrence calculation**.

## Requirements

### Functional Requirements

- **FR-001**: System MUST allow users to set a due date on any existing task using text input in format YYYY-MM-DD or YYYY-MM-DD HH:MM
- **FR-002**: System MUST validate due date input and display helpful error messages for invalid formats (e.g., "Invalid date format — use YYYY-MM-DD")
- **FR-003**: System MUST allow users to set recurrence patterns on tasks: "daily", "weekly", "monthly", "yearly"
- **FR-004**: System MUST automatically create a new task instance when a recurring task is marked complete, with the next occurrence date calculated based on the recurrence pattern
- **FR-005**: System MUST copy all properties (title, description, priority, tags) from the completed recurring task to the new instance
- **FR-006**: System MUST mark the original recurring task as complete with a note indicating "Recurred from ID X" where X is the original task ID
- **FR-007**: System MUST display due date information in list view for all tasks (showing "Due: YYYY-MM-DD HH:MM" or "Due: -" for tasks without due dates)
- **FR-008**: System MUST display recurrence pattern in list view for all tasks (showing "Recur: pattern" or "Recur: -" for non-recurring tasks)
- **FR-009**: System MUST display [OVERDUE] indicator for tasks with due dates in the past
- **FR-010**: System MUST display [SOON] indicator for tasks with due dates within 24 hours from current time
- **FR-011**: System MUST display a reminders/alerts section on app launch and list command showing counts and titles of overdue and upcoming tasks
- **FR-012**: System MUST calculate next occurrence for daily recurrence as current due date + 1 day
- **FR-013**: System MUST calculate next occurrence for weekly recurrence as current due date + 7 days
- **FR-014**: System MUST calculate next occurrence for monthly recurrence as same day in the next month (handling month-end edge cases)
- **FR-015**: System MUST calculate next occurrence for yearly recurrence as same date in the next year (handling leap year edge cases)
- **FR-016**: System MUST maintain backward compatibility: tasks without due dates or recurrence must continue to function as before
- **FR-017**: System MUST use datetime module only for all date/time operations (no external libraries)

*Example of marking unclear requirements:*

- None - all requirements are clear and testable based on the detailed user description provided.

### Key Entities

- **Task**: Core entity representing a todo item, now extended with optional due date and recurrence pattern attributes
- **Due Date**: Optional datetime attribute on Task indicating when the task is due
- **Recurrence Pattern**: Optional string attribute on Task indicating the repeat frequency (daily, weekly, monthly, yearly)
- **Task Instance**: A specific occurrence of a recurring task; each completion creates a new instance with updated due date

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can set a due date on a task in under 30 seconds using text input
- **SC-002**: Users can set a recurrence pattern on a task in under 30 seconds using text input
- **SC-003**: When a recurring task is marked complete, the new instance appears immediately in the task list (within 1 second)
- **SC-004**: All tasks in list view display due date and recurrence information without performance degradation (list of 100 tasks renders in under 2 seconds)
- **SC-005**: Reminders section accurately reflects overdue and upcoming tasks with 100% accuracy (no false positives/negatives)
- **SC-006**: Users can complete the full demo flow (add recurring task → set due date → complete → see new instance) in under 2 minutes
- **SC-007**: All existing Phase I and Intermediate Level features continue to work unchanged (backward compatibility verified)
- **SC-008**: Invalid date inputs are rejected with helpful error messages 100% of the time
- **SC-009**: Edge cases (month-end, leap year) are handled correctly without errors or crashes
