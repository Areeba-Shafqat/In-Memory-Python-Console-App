# Data Model: Intelligent Recurring Tasks

**Feature**: 003-intelligent-recurring-due  
**Date**: 2026-02-20  
**Purpose**: Define extended Task entity with due date and recurrence support

---

## Entity: Task

### Overview

Core entity representing a todo item, extended with optional due date and recurrence pattern attributes for intelligent automation features.

### Fields

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | int | Yes | Auto-increment | Unique identifier |
| `title` | str | Yes | - | Task title (non-empty) |
| `description` | str | No | "" | Task description |
| `completed` | bool | Yes | False | Completion status |
| `priority` | str | Yes | "medium" | Priority level: "high", "medium", "low" |
| `tags` | List[str] | Yes | [] | List of tags (e.g., ["work", "urgent"]) |
| `created_at` | Optional[datetime] | No | datetime.now() | Creation timestamp |
| **`due_date`** | **Optional[datetime]** | **No** | **None** | **Due date with optional time (NEW)** |
| **`recurrence`** | **Optional[str]** | **No** | **None** | **Recurrence pattern: "daily", "weekly", "monthly", "yearly" (NEW)** |

### Validation Rules

1. **Title**: Must be non-empty string (existing rule preserved)
2. **Priority**: Must be one of "high", "medium", "low" (existing rule preserved)
3. **Due Date** (NEW):
   - If provided, must be valid datetime
   - Past dates allowed (user may be backdating)
   - No time component defaults to 00:00 (midnight)
4. **Recurrence** (NEW):
   - If provided, must be one of: "daily", "weekly", "monthly", "yearly"
   - Case-insensitive input, stored lowercase
   - Requires due_date to be set (spec Edge Cases)

### Helper Methods (NEW)

```python
def is_overdue(self) -> bool:
    """
    Check if task is overdue (past due date and not completed).
    
    Returns:
        True if due_date is in the past and completed is False
        False if no due_date, completed, or due_date in future
    """
    if not self.due_date or self.completed:
        return False
    return datetime.now() > self.due_date


def is_upcoming(self, hours: int = 24) -> bool:
    """
    Check if task is due within specified hours (not overdue, not completed).
    
    Args:
        hours: Number of hours to look ahead (default 24)
    
    Returns:
        True if due_date is in future but within hours threshold
        False if no due_date, completed, overdue, or beyond threshold
    """
    if not self.due_date or self.completed:
        return False
    
    now = datetime.now()
    if now > self.due_date:  # Already overdue
        return False
    
    threshold = now + timedelta(hours=hours)
    return self.due_date <= threshold
```

### State Transitions

```
┌─────────────────────────────────────────────────────────────┐
│                    Task Lifecycle                            │
└─────────────────────────────────────────────────────────────┘

[Created] ────────────────────────────────────────────────────┐
    │                                                         │
    │ (optional) set_due_date                                 │
    ▼                                                         │
[Has Due Date] ───────────────────────────────────────────┐   │
    │                                                      │   │
    │ (optional) set_recurrence                            │   │
    ▼                                                      │   │
[Recurring] ───────────────────────────────────────────┐   │   │
    │                                                   │   │   │
    │ mark_complete                                     │   │   │
    ▼                                                   │   │   │
[Completed]                                             │   │   │
    │                                                   │   │   │
    │ (if recurring) auto-create next instance          │   │   │
    └───────────────────────────────────────────────────┘   │   │
        │                                                   │   │
        │ New task added to repo                            │   │
        ▼                                                   │   │
    [Created] (new instance with next due date)             │   │
                                                            │   │
    (optional) mark_incomplete                              │   │
    │                                                       │   │
    ▼                                                       │   │
[Pending] ←─────────────────────────────────────────────────┘   │
                                                                │
    (optional) delete                                           │
    │                                                           │
    ▼                                                           │
[Removed] ←─────────────────────────────────────────────────────┘
```

### Recurrence Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│              Recurring Task Completion Flow                      │
└─────────────────────────────────────────────────────────────────┘

User: "mark 5 complete"
         │
         ▼
┌─────────────────────────┐
│ toggle_complete(5)      │
│ - task.completed = True │
│ - if recurrence:        │
└───────────┬─────────────┘
            │
            │ Has recurrence?
            ├──────────────NO──────────────┐
            │                              │
            ▼                              ▼
    ┌──────────────────┐          ┌──────────────┐
    │ Calculate next   │          │ Return task  │
    │ due date         │          │ (done)       │
    └────────┬─────────┘          └──────────────┘
             │
             ▼
    ┌──────────────────────────────┐
    │ Create new Task instance:    │
    │ - title = same               │
    │ - description += note        │
    │ - priority = same            │
    │ - tags = same                │
    │ - due_date = next_due        │
    │ - recurrence = same          │
    │ - completed = False          │
    └────────┬─────────────────────┘
             │
             ▼
    ┌──────────────────────────────┐
    │ repo.add_task(new_task)      │
    │ - assigns new ID             │
    │ - adds to task list          │
    └────────┬─────────────────────┘
             │
             ▼
    ┌──────────────────────────────┐
    │ Print confirmation:          │
    │ "New recurring task created: │
    │  ID X 'Title' due YYYY-MM-DD"│
    └──────────────────────────────┘
```

### Example Instances

**Example 1: Simple Task (Backward Compatible)**
```python
Task(
    id=1,
    title="Buy groceries",
    description="Milk, eggs, bread",
    completed=False,
    priority="medium",
    tags=["personal"],
    created_at=datetime(2025, 2, 15, 10, 30),
    due_date=None,          # No due date
    recurrence=None         # Not recurring
)
# Display: "1 [M] ❌ Buy groceries         #personal - -"
```

**Example 2: Task with Due Date**
```python
Task(
    id=2,
    title="Submit report",
    description="Q1 financial report",
    completed=False,
    priority="high",
    tags=["work", "urgent"],
    created_at=datetime(2025, 2, 10, 9, 0),
    due_date=datetime(2025, 2, 25, 17, 0),  # Due Feb 25, 5 PM
    recurrence=None
)
# Display: "2 [H] ❌ Submit report       #work #urgent Due: 2025-02-25 17:00 | Recur: -"
# If overdue: "2 [H] ❌ [OVERDUE] Submit report ..."
```

**Example 3: Recurring Task**
```python
Task(
    id=3,
    title="Weekly team meeting",
    description="Sprint sync with team",
    completed=False,
    priority="medium",
    tags=["work", "recurring"],
    created_at=datetime(2025, 2, 1, 8, 0),
    due_date=datetime(2025, 2, 21, 10, 0),  # Next due: Feb 21, 10 AM
    recurrence="weekly"
)
# Display: "3 [M] ❌ [SOON] Weekly team meeting ... Due: 2025-02-21 10:00 | Recur: Weekly"
```

**Example 4: Completed Recurring Task (History)**
```python
Task(
    id=3,
    title="Weekly team meeting",
    description="Sprint sync with team [Recurred from ID 3]",
    completed=True,
    priority="medium",
    tags=["work", "recurring"],
    created_at=datetime(2025, 2, 1, 8, 0),
    due_date=datetime(2025, 2, 21, 10, 0),
    recurrence="weekly"
)
# This is the original task after completion
# New task (ID 4) created with due_date = 2025-02-28 10:00
```

---

## Repository Interface Extensions

### New Methods

```python
class InMemoryTaskRepository:
    # ... existing methods ...
    
    def set_due_date(self, task_id: int, due_str: str) -> Optional[Task]:
        """
        Set due date for a task.
        
        Args:
            task_id: ID of task to update
            due_str: Due date string in "YYYY-MM-DD" or "YYYY-MM-DD HH:MM" format
        
        Returns:
            Updated task or None if not found
        
        Raises:
            ValueError: If due_str format is invalid
        """
        pass
    
    def set_recurrence(self, task_id: int, pattern: str) -> Optional[Task]:
        """
        Set recurrence pattern for a task.
        
        Args:
            task_id: ID of task to update
            pattern: Recurrence pattern ("daily", "weekly", "monthly", "yearly")
        
        Returns:
            Updated task or None if not found
        
        Raises:
            ValueError: If pattern is invalid or due_date not set
        """
        pass
    
    def get_overdue_tasks(self) -> List[Task]:
        """
        Get all overdue tasks (past due date, not completed).
        
        Returns:
            List of overdue tasks
        """
        pass
    
    def get_upcoming_tasks(self, hours: int = 24) -> List[Task]:
        """
        Get tasks due within specified hours (not overdue, not completed).
        
        Args:
            hours: Hours threshold (default 24)
        
        Returns:
            List of upcoming tasks
        """
        pass
    
    def toggle_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark task as complete/incomplete. If recurring, create next instance.
        
        Args:
            task_id: ID of task to toggle
        
        Returns:
            Updated task or None if not found
        """
        pass
```

---

## Validation Rules Summary

| Rule | Validation | Error Message |
|------|------------|---------------|
| Due date format | Must match "YYYY-MM-DD" or "YYYY-MM-DD HH:MM" | "Invalid date format. Use YYYY-MM-DD [HH:MM]" |
| Recurrence pattern | Must be one of: daily, weekly, monthly, yearly | "Unknown recurrence pattern. Use: daily, weekly, monthly, yearly" |
| Recurrence requires due date | due_date must be set before recurrence | "Please set a due date before setting recurrence" |
| Month-end handling | Use last day of target month | (Handled automatically) |
| Leap year handling | Use Feb 28 for non-leap years | (Handled automatically) |
