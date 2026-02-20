# Research: Intelligent Recurring Tasks and Due Date Reminders

**Feature**: 003-intelligent-recurring-due  
**Date**: 2026-02-20  
**Purpose**: Resolve all technical unknowns and document decisions for implementation

---

## Technical Decisions Summary

### Decision 1: Date/Time Parsing Strategy

**Problem**: Need to parse user input for due dates in formats "YYYY-MM-DD" or "YYYY-MM-DD HH:MM"

**Decision**: Use `datetime.strptime` with two-format fallback

**Rationale**:
- Spec FR-001 requires both formats
- Standard library only (constitution constraint)
- Clean error handling with helpful messages

**Implementation Pattern**:
```python
from datetime import datetime

def parse_due_date(due_str: str) -> datetime:
    """Parse due date string with format fallback."""
    formats = ["%Y-%m-%d %H:%M", "%Y-%m-%d"]
    for fmt in formats:
        try:
            return datetime.strptime(due_str, fmt)
        except ValueError:
            continue
    raise ValueError(f"Invalid date format. Use YYYY-MM-DD [HH:MM]")
```

**Alternatives Considered**:
- `dateutil.parser`: Rejected (external dependency violates constitution)
- Manual string parsing: Rejected (error-prone, duplicates stdlib functionality)

---

### Decision 2: Recurrence Calculation Logic

**Problem**: Calculate next due date for daily, weekly, monthly, yearly patterns with edge case handling

**Decision**: Simple timedelta/replace logic with ValueError handling for month-end and leap year

**Rationale**:
- Zero dependencies (constitution constraint)
- Handles all edge cases gracefully (spec Edge Cases section)
- Readable and testable

**Implementation Pattern**:
```python
from datetime import datetime, timedelta

def calculate_next_due(current_due: datetime, pattern: str) -> datetime:
    """Calculate next due date based on recurrence pattern."""
    if pattern == "daily":
        return current_due + timedelta(days=1)
    elif pattern == "weekly":
        return current_due + timedelta(days=7)
    elif pattern == "monthly":
        # Handle month-end edge cases
        if current_due.month == 12:
            # December → January next year
            try:
                return current_due.replace(year=current_due.year + 1, month=1)
            except ValueError:
                return current_due.replace(year=current_due.year + 1, month=1, day=1) - timedelta(days=1)
        else:
            try:
                return current_due.replace(month=current_due.month + 1)
            except ValueError:
                # Day doesn't exist in next month (e.g., 31st → 30-day month)
                # Use last day of next month
                next_month = current_due.month + 2
                next_year = current_due.year
                if next_month > 12:
                    next_month = 1
                    next_year += 1
                return current_due.replace(year=next_year, month=next_month, day=1) - timedelta(days=1)
    elif pattern == "yearly":
        # Handle leap year edge case (Feb 29 → Feb 28)
        try:
            return current_due.replace(year=current_due.year + 1)
        except ValueError:
            return current_due.replace(year=current_due.year + 1, month=2, day=28)
    else:
        raise ValueError(f"Unknown recurrence pattern: {pattern}")
```

**Alternatives Considered**:
- `dateutil.rrule`: Rejected (external dependency)
- Custom calendar math module: Rejected (overcomplicated for simple needs)

---

### Decision 3: Task Indicator Display Format

**Problem**: Display overdue and upcoming indicators in console without colors/external libs

**Decision**: Text indicators `[OVERDUE]` and `[SOON]` positioned before title

**Rationale**:
- Console-only (constitution constraint)
- No ANSI colors (platform inconsistencies)
- Clear, unambiguous, works on all terminals
- Aligns with existing display format (priority [H]/[M]/[L])

**Display Format**:
```
ID [INDICATOR] Due: YYYY-MM-DD HH:MM | Recur: pattern | Title | Tags | Description
```

**Examples**:
```
1 [OVERDUE] Due: 2025-01-15 14:00 | Recur: weekly | Weekly meeting | #work | Review sprint
2 [SOON] Due: 2025-02-21 09:00 | Recur: - | Doctor appointment | #personal | -
3 Due: 2025-03-01 | Recur: monthly | Pay rent | #finance | -
4 Due: - | Recur: daily | Morning exercise | #health | -
```

**Alternatives Considered**:
- ANSI color codes (red/yellow): Rejected (platform inconsistencies, constitution guidance)
- Emoji indicators (⚠️🔴🟡): Rejected (may not render on all terminals)
- Suffix indicators: Rejected (less visible than prefix)

---

### Decision 4: Command Interface Design

**Problem**: Design CLI commands for setting due dates and recurrence patterns

**Decision**: Hybrid command style with interactive prompts for validation

**Rationale**:
- Best UX for input validation (spec FR-002)
- Keeps commands simple and discoverable
- Aligns with existing patterns (e.g., `priority <id> <level>`)
- Graceful error handling with re-prompting

**Command Syntax**:
```
due <id>                    # Prompts: "Enter due date (YYYY-MM-DD [HH:MM]): "
due <id> <date>             # Direct: "due 5 2025-12-25"
due <id> <date> <time>      # Direct: "due 5 2025-12-25 14:00"

recur <id>                  # Prompts: "Enter recurrence pattern (daily/weekly/monthly/yearly): "
recur <id> <pattern>        # Direct: "recur 5 weekly"
```

**Error Messages**:
```
Invalid date format. Use YYYY-MM-DD [HH:MM]
Unknown recurrence pattern. Use: daily, weekly, monthly, yearly
Task with ID X not found
```

**Alternatives Considered**:
- All-args commands only: Rejected (poor error handling, no validation feedback)
- Menu-driven interface: Rejected (breaks existing command flow)
- Interactive wizard: Rejected (overcomplicated for simple input)

---

### Decision 5: Recurring Task Completion Flow

**Problem**: Handle completion of recurring tasks with auto-creation of next instance

**Decision**: Enhanced `toggle_complete` with recurrence detection and new instance creation

**Rationale**:
- Spec FR-004, FR-005, FR-006 requirements
- Preserves audit trail ("Recurred from ID X")
- Copies all properties (title, description, priority, tags)
- New auto-increment ID (existing behavior)

**Implementation Pattern**:
```python
def toggle_complete(self, task_id: int) -> Optional[Task]:
    """Mark task complete; if recurring, create next instance."""
    task = self.repo.get_task_by_id(task_id)
    if not task:
        return None
    
    # Mark original as complete
    task.completed = True
    
    # If recurring, create next instance
    if task.recurrence and task.due_date:
        next_due = calculate_next_due(task.due_date, task.recurrence)
        
        # Create new task with same properties
        new_task = Task(
            id=0,  # Will be auto-assigned
            title=task.title,
            description=task.description + f" [Recurred from ID {task.id}]",
            completed=False,
            priority=task.priority,
            tags=task.tags.copy(),
            due_date=next_due,
            recurrence=task.recurrence
        )
        self.repo.add_task(new_task)
        print(f"New recurring task created: ID {new_task.id} \"{new_task.title}\" due {new_task.due_date.strftime('%Y-%m-%d %H:%M')}")
    
    return task
```

**Edge Cases Handled**:
- Recurring task without due date: Prompt user to set due date first (spec Edge Cases)
- Month-end dates: Use last day of target month
- Leap year: Use Feb 28 for non-leap years

---

### Decision 6: Reminder Alert System

**Problem**: Display passive reminders for overdue and upcoming tasks

**Decision**: `show_alerts()` function called on app launch and after `list` command

**Rationale**:
- No scheduler (constitution constraint)
- Passive alerts only (spec constraint)
- Simple print blocks (constitution: console-only)

**Implementation Pattern**:
```python
def show_alerts(self):
    """Display reminders for overdue and upcoming tasks."""
    overdue = self.repo.get_overdue_tasks()
    upcoming = self.repo.get_upcoming_tasks(hours=24)
    
    # Only show if there are tasks to remind
    if not overdue and not upcoming:
        return
    
    print("\n" + "="*40)
    print("REMINDERS")
    print("="*40)
    
    if overdue:
        print(f"OVERDUE ({len(overdue)}):")
        for task in overdue:
            print(f"  - {task.title} (ID {task.id}) - Due: {task.due_date.strftime('%Y-%m-%d %H:%M')}")
    
    if upcoming:
        print(f"DUE SOON ({len(upcoming)}):")
        for task in upcoming:
            print(f"  - {task.title} (ID {task.id}) - Due: {task.due_date.strftime('%Y-%m-%d %H:%M')}")
    
    print("="*40 + "\n")
```

**Trigger Points**:
- App startup (after welcome message)
- After `list` command execution

**Alternatives Considered**:
- Real-time scheduler: Rejected (constitution: no external libs, no background processes)
- Push notifications: Rejected (spec: CLI-only)
- Email/SMS reminders: Rejected (spec: not building)

---

### Decision 7: Backward Compatibility Strategy

**Problem**: Maintain compatibility with existing tasks (no due_date/recurrence)

**Decision**: Optional fields with `None` defaults; display "-" for missing values

**Rationale**:
- Spec FR-016 requirement
- Existing tasks continue to work unchanged
- No migration needed (in-memory only)

**Implementation**:
```python
@dataclass
class Task:
    # ... existing fields ...
    due_date: Optional[datetime] = None
    recurrence: Optional[str] = None
```

**Display Logic**:
```python
due_str = task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else "-"
recur_str = task.recurrence.capitalize() if task.recurrence else "-"
```

---

## Testing Strategy

### Unit Test Scenarios

1. **Date Parsing**:
   - Valid "YYYY-MM-DD" → datetime with 00:00 time
   - Valid "YYYY-MM-DD HH:MM" → datetime with specified time
   - Invalid format → ValueError with helpful message

2. **Recurrence Calculation**:
   - Daily: +1 day
   - Weekly: +7 days
   - Monthly: same day next month (handle 31st → 30th)
   - Yearly: same date next year (handle Feb 29 → Feb 28)

3. **Indicator Logic**:
   - Past due → `[OVERDUE]`
   - Within 24h → `[SOON]`
   - Future >24h → no indicator

4. **Recurring Completion**:
   - New instance created with correct next due date
   - All properties copied
   - Original marked complete with note

### Integration Test Scenarios

1. **Full Demo Flow**:
   - Add task → set due date → set recurrence → list → complete → verify new instance

2. **Reminders Flow**:
   - Create overdue task → create upcoming task → launch app → verify alerts

3. **Backward Compatibility**:
   - Create task without due/recurrence → list → verify "-" display
   - Complete non-recurring task → verify no new instance

---

## Implementation Order

**Recommended Sequence** (minimizes rework):

1. **models.py**: Add due_date, recurrence fields + helper methods
2. **storage.py**: Add set_due_date, set_recurrence, get_overdue/upcoming
3. **storage.py**: Enhance toggle_complete with recurrence logic
4. **commands.py**: Add set_due_command, set_recurring_command
5. **cli.py**: Integrate new commands into command loop
6. **cli.py**: Implement show_alerts() function
7. **cli.py**: Enhance list display with due/recurrence/indicators
8. **cli.py**: Call show_alerts() on startup and after list
9. **README.md**: Update with new command examples

**Rationale**: Data model first → storage logic → command handlers → CLI integration (bottom-up, testable at each layer)
