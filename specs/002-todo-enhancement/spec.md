# Feature Specification: Todo Enhancement - Organization & Usability Features

**Feature Branch**: `002-todo-enhancement`
**Created**: 2026-02-16
**Status**: Draft
**Input**: User description: "Intermediate Level: Organization & Usability Features for The Evolution of Todo App Reference: Build strictly upon the completed Phase I specification (\"Phase I: Todo In-Memory Python Console App\"). Do NOT remove, break, or reinterpret any existing basic features (Add, Delete, Update, View, Mark Complete). All new features are additive and must integrate seamlessly without disrupting previous functionality. Existing tasks must remain fully compatible (new fields get sensible defaults). Objective: Enhance the in-memory console todo application with organization and usability features to make it more polished, practical, and scalable for real-world use, while keeping everything in-memory, CLI-only, and Python-native. Target audience: Hackathon judges evaluating progressive feature addition, clean code evolution, thoughtful UX in console, and strict adherence to agentic dev process (no manual coding, qwen-generated only). Focus: Implement these 3 intermediate features only: 1. Priorities & Tags/Categories - Assign priority levels: high, medium, low (default: medium) - Assign multiple tags/labels: free-text (e.g., work, home, urgent, shopping) 2. Search & Filter - Keyword search: in title or description (case-insensitive substring match) - Filter by: status (completed/pending), priority (high/medium/low), tag (exact match, any task with that tag) 3. Sort Tasks - Reorder displayed list by: priority (high > medium > low), alphabetically by title, or creation order (default/fallback) Success criteria: - All 3 features fully implemented and accessible via CLI commands. - View/List command shows enhanced output: ID | Priority | Status | Title | Tags | Description preview (aligned/ readable formatting, e.g., simple text table or padded prints). - Priorities displayed as [H], [M], [L] or similar emoji/text indicators. - Tags displayed comma-separated. - New commands integrate into existing CLI loop/menu (e.g., \"priority 5 high\", \"tag 3 work project\", \"search meeting\", \"filter priority high\", \"filter tag work\", \"sort priority\", \"sort alpha\"). - Backward compatibility: Existing tasks (without priority/tags) get defaults (medium priority, empty tags list) and work with all new operations. - Search/Filter/Sort apply only to display (do NOT permanently reorder storage unless user explicitly saves a sorted order — but no need for persistent sort in this phase). - Input validation & UX: Case-insensitive where sensible, helpful prompts/errors (e.g., \"Invalid priority: choose high/medium/low\", \"No tasks match filter\"), graceful handling of no results. - Clean code maintained: Update models, storage, commands, and CLI accordingly. Constraints: - Technology stack remains: UV, Python 3.13+, qwen + Spec-Kit Plus. - In-memory storage ONLY (list of dataclasses or dicts) — no files, no DB. - Console-only: Use built-in input/print — no external libs (no rich, click, colorama, etc.). - Data model extension: Add to Task: - priority: str (or Enum) — \"high\", \"medium\", \"low\" (default \"medium\") - tags: list[str] (default []) - No new dependencies. - No due dates, recurring, reminders, or advanced features (those are Advanced Level). - No colors/ANSI unless zero-cost built-in (avoid for simplicity). - All code generation via qwen only — this spec guides plan/tasks/implementation. Not building: - Persistent sorting or saved views. - Due dates / date-based filter (even though mentioned in original progression — stick to priority/tag/status only for filter). - GUI, web, notifications, multi-user. - Complex tag management (e.g., tag colors, hierarchies). - Automatic priority sorting on every view (user-triggered sort only). Deliverables expectation (for this phase): - Updated constitution.md (if needed, but reference existing). - New/updated specs in history folder. - Updated /src files via qwen: models.py (enhanced Task), storage.py (updated methods), commands.py (new functions for priority/tag/set, search, filter, sort), cli.py (new command handlers). - README.md updated with new commands/examples. - Working demo showing basic + intermediate features in console. Generate this specification now as the authoritative document for Intermediate Level development."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Enhanced Task Organization (Priority: P1)

As a user of the todo app, I want to assign priority levels and tags to my tasks so that I can better organize and manage my workload. I should be able to set tasks as high, medium, or low priority and assign multiple tags like "work", "personal", "urgent", etc.

**Why this priority**: This is the core enhancement that makes the todo app more practical for real-world use by allowing users to prioritize and categorize their tasks.

**Independent Test**: Can be fully tested by adding priority and tags to tasks and verifying they are stored and displayed correctly. Delivers immediate value by making task management more organized.

**Acceptance Scenarios**:

1. **Given** I have a task in the system, **When** I assign a priority level (high/medium/low) to it, **Then** the task displays with the appropriate priority indicator ([H], [M], [L]).
2. **Given** I have a task in the system, **When** I assign tags to it, **Then** the task displays with the assigned tags comma-separated.

---

### User Story 2 - Search and Filter Tasks (Priority: P2)

As a user with many tasks, I want to search for specific tasks by keyword and filter my task list by priority, status, or tags so that I can quickly find what I'm looking for.

**Why this priority**: This enhances usability by allowing users to efficiently navigate through potentially large numbers of tasks.

**Independent Test**: Can be fully tested by performing searches and applying filters to see filtered results. Delivers value by improving navigation efficiency.

**Acceptance Scenarios**:

1. **Given** I have multiple tasks in the system, **When** I search for a keyword that appears in titles or descriptions, **Then** only tasks containing that keyword are displayed.
2. **Given** I have tasks with different priorities/statuses/tags, **When** I apply a filter (by priority, status, or tag), **Then** only tasks matching the filter criteria are displayed.

---

### User Story 3 - Sort Task Display (Priority: P3)

As a user who wants to view tasks in a specific order, I want to sort my task list by priority, alphabetically by title, or by creation order so that I can better manage my workflow.

**Why this priority**: This provides flexibility in how users view their tasks, allowing them to organize the display based on their current needs.

**Independent Test**: Can be fully tested by applying different sorting options and verifying the display order changes appropriately. Delivers value by allowing customizable task organization.

**Acceptance Scenarios**:

1. **Given** I have multiple tasks in the system, **When** I sort by priority, **Then** tasks are displayed with high priority first, then medium, then low.
2. **Given** I have multiple tasks in the system, **When** I sort alphabetically by title, **Then** tasks are displayed in alphabetical order by title.

---

### Edge Cases

- What happens when a user tries to assign an invalid priority level (not high/medium/low)?
- How does the system handle searching for a keyword that doesn't match any tasks?
- What happens when a user tries to sort an empty task list?
- How does the system handle tasks with no priority or tags when applying filters?
- What happens when a user enters invalid command syntax for priority/tag assignment?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to assign priority levels (high, medium, low) to tasks with a default of medium priority
- **FR-002**: System MUST allow users to assign multiple tags to tasks with a default of an empty tags list
- **FR-003**: System MUST provide a search function that finds tasks by keyword in title or description (case-insensitive)
- **FR-004**: System MUST provide filter functions to display tasks by status (completed/pending), priority (high/medium/low), or tag (exact match)
- **FR-005**: System MUST provide sort functions to order tasks by priority (high > medium > low), alphabetically by title, or by creation order
- **FR-006**: System MUST display tasks with enhanced information: ID | Priority | Status | Title | Tags | Description preview
- **FR-007**: System MUST maintain backward compatibility with existing tasks that don't have priority/tags by assigning defaults
- **FR-008**: System MUST integrate new commands seamlessly into the existing CLI loop/menu without disrupting previous functionality
- **FR-009**: System MUST provide helpful error messages for invalid inputs (e.g., "Invalid priority: choose high/medium/low")
- **FR-010**: System MUST handle gracefully when search/filter operations yield no results (e.g., "No tasks match filter")

### Key Entities

- **Task**: Represents a todo item with id (int), title (str), description (str), completed (bool), priority (str with values "high"/"medium"/"low", default "medium"), tags (list[str], default [])
- **User Command**: Represents CLI input that triggers operations like priority assignment, tagging, searching, filtering, or sorting

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All 3 intermediate features (priorities/tags, search/filter, sort) are fully implemented and accessible via CLI commands
- **SC-002**: View/List command shows enhanced output with ID | Priority | Status | Title | Tags | Description preview in aligned, readable formatting
- **SC-003**: Priorities are displayed as [H], [M], [L] or similar text indicators, and tags are displayed comma-separated
- **SC-004**: New commands integrate into existing CLI loop/menu (e.g., "priority 5 high", "tag 3 work project", "search meeting", "filter priority high", "filter tag work", "sort priority", "sort alpha")
- **SC-005**: Existing tasks without priority/tags receive defaults (medium priority, empty tags list) and work with all new operations
- **SC-006**: Search/Filter/Sort apply only to display without permanently reordering storage
- **SC-007**: Input validation handles case-insensitive inputs where sensible and provides helpful error messages
- **SC-008**: The system gracefully handles scenarios with no results (e.g., "No tasks match filter")