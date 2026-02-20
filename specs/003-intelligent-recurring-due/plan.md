# Implementation Plan: Intelligent Recurring Tasks and Due Date Reminders

**Branch**: `003-intelligent-recurring-due` | **Date**: 2026-02-20 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/003-intelligent-recurring-due/spec.md`

## Summary

Add intelligent automation features to the in-memory todo console app: (1) due dates with visual indicators ([OVERDUE], [SOON]) and passive reminders on app launch/list, and (2) recurring tasks (daily/weekly/monthly/yearly) that auto-create new instances on completion. All changes maintain backward compatibility with Phase I and Intermediate Level features.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (datetime, dataclasses, typing)
**Storage**: In-memory only (InMemoryTaskRepository with List[Task])
**Testing**: pytest (for verification, not part of runtime)
**Target Platform**: Console/terminal (cross-platform: Windows, Linux, macOS)
**Project Type**: Single project (CLI console application)
**Performance Goals**: List 100 tasks in under 2 seconds; new instance creation within 1 second
**Constraints**: Zero external dependencies; built-in modules only; no persistence; no real-time scheduler; console-only I/O
**Scale/Scope**: Single-user session; runtime-only data; ~10-12 new/modified functions across 4 files

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

✅ **Spec-Driven Development**: Plan derived directly from spec.md with traceable requirements
✅ **No Manual Coding**: All code will be qwen-generated; no manual edits
✅ **Clean Code Adherence**: Type hints, docstrings, PEP 8, modular structure mandated
✅ **Technology Stack Compliance**: Python 3.13+, UV, standard library only (datetime, no external libs)
✅ **Functional Boundaries**: Additive features only; Phase I + Intermediate features preserved
✅ **Project DNA**: CLI-first, in-memory, backward compatible
✅ **Data Model Evolution**: New optional fields (due_date, recurrence) with defaults; no field removal
✅ **CLI & UX Principles**: Simple text commands; input validation; enhanced display with indicators
✅ **Code Quality**: Separation of concerns maintained; functions <30 lines; error handling

**Gate Status**: PASSED - All constitution principles satisfied

## Project Structure

### Documentation (this feature)

```text
specs/003-intelligent-recurring-due/
├── plan.md              # This file
├── research.md          # Phase 0 output (created below)
├── data-model.md        # Phase 1 output (created below)
├── quickstart.md        # Phase 1 output (created below)
├── contracts/           # Phase 1 output (created below)
└── tasks.md             # Phase 2 output (NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py              # Extended with due_date, recurrence fields + helper methods
├── storage/
│   └── in_memory_repo.py    # New methods: set_due_date, set_recurrence, enhanced toggle_complete, get_overdue/upcoming
├── commands/
│   └── task_commands.py     # New command handlers: set_due_command, set_recurring_command, show_alerts
└── cli/
    └── interface.py         # New commands integration, enhanced list display, alerts on startup/list
```

**Structure Decision**: Single project structure (Option 1) - CLI console application with layered architecture (models → storage → commands → cli)

## Complexity Tracking

No violations requiring justification. All complexity is appropriate for the feature scope.

## Phase 0: Research & Technical Decisions

### Research Summary

All technical decisions resolved based on spec constraints and constitution requirements:

#### Decision 1: Date/Time Parsing Strategy
- **Decision**: Use `datetime.strptime` with two-format fallback
- **Rationale**: Supports both "YYYY-MM-DD" (midnight default) and "YYYY-MM-DD HH:MM" per spec FR-001, FR-002
- **Alternatives Considered**: 
  - `dateutil.parser` (rejected: external dependency)
  - Manual parsing (rejected: error-prone, reinvents wheel)
- **Implementation**:
  ```python
  def parse_due_date(due_str: str) -> datetime:
      formats = ["%Y-%m-%d %H:%M", "%Y-%m-%d"]
      for fmt in formats:
          try:
              return datetime.strptime(due_str, fmt)
          except ValueError:
              continue
      raise ValueError(f"Invalid date format. Use YYYY-MM-DD [HH:MM]")
  ```

#### Decision 2: Recurrence Calculation Logic
- **Decision**: Simple timedelta/replace logic per pattern
- **Rationale**: Zero dependencies, handles edge cases (month-end, leap year) gracefully
- **Alternatives Considered**:
  - `dateutil.rrule` (rejected: external dependency)
  - Custom calendar math (rejected: overcomplicated)
- **Implementation**:
  ```python
  def calculate_next_due(current_due: datetime, pattern: str) -> datetime:
      if pattern == "daily":
          return current_due + timedelta(days=1)
      elif pattern == "weekly":
          return current_due + timedelta(days=7)
      elif pattern == "monthly":
          try:
              return current_due.replace(month=current_due.month + 1)
          except ValueError:  # Day doesn't exist in next month
              # Handle month-end: use last day of next month
              if current_due.month == 12:
                  return current_due.replace(year=current_due.year + 1, month=1, day=1) - timedelta(days=1)
              else:
                  return (current_due.replace(month=current_due.month + 2, day=1) - timedelta(days=1))
      elif pattern == "yearly":
          try:
              return current_due.replace(year=current_due.year + 1)
          except ValueError:  # Feb 29 in non-leap year
              return current_due.replace(year=current_due.year + 1, month=2, day=28)
  ```

#### Decision 3: Task Indicator Display Format
- **Decision**: Text indicators `[OVERDUE]` and `[SOON]` before title
- **Rationale**: Console-only, no colors/ansi (constitution), clear and unambiguous
- **Alternatives Considered**:
  - ANSI color codes (rejected: platform inconsistencies, constitution guidance)
  - Emoji indicators (rejected: may not render on all terminals)
- **Implementation**: Display format: `ID [OVERDUE] Due: 2025-01-15 14:00 | Recur: weekly Title...`

#### Decision 4: Command Interface Design
- **Decision**: Hybrid command style with interactive prompts for validation
- **Rationale**: Best UX for validation while keeping commands simple; aligns with existing patterns
- **Alternatives Considered**:
  - All-args commands (rejected: poor error handling)
  - Menu-driven (rejected: breaks existing flow)
- **Implementation**:
  - `due <id>` → prompts for date
  - `recur <id>` → prompts for pattern
  - `list` → enhanced display + alerts

#### Decision 5: Recurring Task Note Format
- **Decision**: Store recurrence note in description field
- **Rationale**: No separate notes field in model; description preserves history
- **Alternatives Considered**:
  - Separate `recurred_from_id` field (rejected: schema change, low value)
  - No note (rejected: loses audit trail)
- **Implementation**: Append " [Recurred from ID X]" to description on completion

## Phase 1: Design & Contracts

### Data Model Updates

See [data-model.md](./data-model.md) for full details.

**Key Changes**:
- Add `due_date: Optional[datetime] = None`
- Add `recurrence: Optional[str] = None` (values: "daily", "weekly", "monthly", "yearly")
- Add helper methods: `is_overdue()`, `is_upcoming(hours=24)`

### API Contracts

See [contracts/](./contracts/) for full details.

**New Command Handlers**:
- `set_due_date(task_id: int, due_str: str) -> Task`
- `set_recurrence(task_id: int, pattern: str) -> Task`
- `get_overdue_tasks() -> List[Task]`
- `get_upcoming_tasks(hours: int = 24) -> List[Task]`
- `show_alerts() -> None` (prints reminders section)

**Enhanced Methods**:
- `toggle_complete(task_id: int) -> Task` (now handles recurrence logic)
- `list_tasks()` (now displays due date, recurrence, indicators)

### Quick Start Guide

See [quickstart.md](./quickstart.md) for full details.

**Demo Flow**:
```bash
# 1. Add a recurring task
> due 1 2025-02-25 10:00
> recur 1 weekly

# 2. List tasks (see indicators)
> list
--- All Tasks ---
1 [SOON] Due: 2025-02-25 10:00 | Recur: weekly Weekly meeting

# 3. Mark complete (auto-creates next instance)
> mark 1 c
Task 1 marked as complete.
New recurring task created: ID 2 "Weekly meeting" due 2025-03-04

# 4. See reminders on list
> list
=== REMINDERS ===
Overdue (0): None
Due Soon (1): Weekly meeting (ID 2)
===============
```

### Agent Context Update

**Status**: ✅ COMPLETED

Ran `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`

**Updates Applied**:
- Language: Python 3.13+
- Framework: Standard library only (datetime, dataclasses, typing)
- Database: In-memory only (InMemoryTaskRepository with List[Task])
- Context file updated: `QWEN.md`

---

## Phase 1 Artifacts Generated

✅ **research.md** - All technical decisions documented with rationale and implementation patterns
✅ **data-model.md** - Extended Task entity with due_date, recurrence fields, helper methods, validation rules
✅ **contracts/commands.md** - Command interface contracts for all new functionality
✅ **quickstart.md** - Practical examples and full demo flow

---

## Constitution Re-Check (Post-Design)

*Re-evaluating after Phase 1 design completion*

✅ **All principles remain satisfied** - No violations introduced during design
✅ **Zero external dependencies** - All solutions use standard library only
✅ **Backward compatibility preserved** - Optional fields with None defaults
✅ **Clean code mandates** - Type hints, docstrings, modular structure documented

**Gate Status**: PASSED - Ready for /sp.tasks phase

---

## Implementation Readiness

**Status**: READY FOR TASKS BREAKDOWN

**Prerequisites Complete**:
- [x] Specification written and validated
- [x] Technical decisions documented (research.md)
- [x] Data model defined (data-model.md)
- [x] Command contracts specified (contracts/commands.md)
- [x] Quick start guide created (quickstart.md)
- [x] Agent context updated (QWEN.md)
- [x] Constitution check passed

**Next Command**: `/sp.tasks` - Break implementation into atomic tasks

---

## File-by-File Implementation Summary

### models.py (src/models/task.py)
**Changes**: 
- Add `due_date: Optional[datetime] = None`
- Add `recurrence: Optional[str] = None`
- Add `is_overdue() -> bool` helper method
- Add `is_upcoming(hours=24) -> bool` helper method

**Estimated Lines**: +25

### storage.py (src/storage/in_memory_repo.py)
**Changes**:
- Add `set_due_date(task_id, due_str) -> Task`
- Add `set_recurrence(task_id, pattern) -> Task`
- Add `get_overdue_tasks() -> List[Task]`
- Add `get_upcoming_tasks(hours=24) -> List[Task]`
- Enhance `toggle_complete(task_id)` with recurrence logic
- Add `calculate_next_due()` helper function

**Estimated Lines**: +80

### commands.py (src/commands/task_commands.py)
**Changes**:
- Add `set_due_date_command(task_id, due_str)`
- Add `set_recurrence_command(task_id, pattern)`
- Add `show_alerts()` for reminders display
- Update `toggle_complete_command(task_id)` to handle recurrence output

**Estimated Lines**: +50

### cli.py (src/cli/interface.py)
**Changes**:
- Add `handle_set_due_date(command)` handler
- Add `handle_set_recurrence(command)` handler
- Enhance `handle_list_tasks()` with due/recurrence/indicators display
- Call `show_alerts()` on app startup and after list
- Update menu display with new commands

**Estimated Lines**: +70

### README.md (root)
**Changes**:
- Add new commands section
- Add due date examples
- Add recurrence examples
- Add reminders screenshot (text-based)

**Estimated Lines**: +40

**Total Estimated Changes**: ~265 lines across 5 files
