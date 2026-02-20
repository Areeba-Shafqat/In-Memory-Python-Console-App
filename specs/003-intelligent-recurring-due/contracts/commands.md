# Command Contracts: Intelligent Recurring Tasks

**Feature**: 003-intelligent-recurring-due  
**Date**: 2026-02-20  
**Purpose**: Define command interface contracts for new functionality

---

## Command: Set Due Date

### Syntax
```
due <task_id> [date] [time]
```

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `task_id` | int | Yes | ID of task to update |
| `date` | str | No | Due date in YYYY-MM-DD format (prompts if missing) |
| `time` | str | No | Time in HH:MM format (optional, defaults to 00:00) |

### Examples
```bash
# Interactive mode
due 5
> Enter due date (YYYY-MM-DD [HH:MM]): 2025-12-25 14:00
Task 5 due date set to 2025-12-25 14:00

# Direct mode (date only)
due 5 2025-12-25
Task 5 due date set to 2025-12-25 00:00

# Direct mode (date and time)
due 5 2025-12-25 14:00
Task 5 due date set to 2025-12-25 14:00
```

### Error Responses
```
Error: Task with ID 5 not found.
Error: Invalid date format. Use YYYY-MM-DD [HH:MM]
Error: Invalid task ID. Please enter a number.
```

### Success Response
```
Task {id} due date set to {YYYY-MM-DD HH:MM}
```

---

## Command: Set Recurrence

### Syntax
```
recur <task_id> [pattern]
```

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `task_id` | int | Yes | ID of task to update |
| `pattern` | str | No | Recurrence pattern (prompts if missing) |

### Valid Patterns
- `daily` - Repeats every day
- `weekly` - Repeats every week (7 days)
- `monthly` - Repeats every month (same day)
- `yearly` - Repeats every year (same date)

### Examples
```bash
# Interactive mode
recur 3
> Enter recurrence pattern (daily/weekly/monthly/yearly): weekly
Task 3 recurrence set to weekly

# Direct mode
recur 3 weekly
Task 3 recurrence set to weekly
```

### Error Responses
```
Error: Task with ID 3 not found.
Error: Unknown recurrence pattern. Use: daily, weekly, monthly, yearly
Error: Please set a due date before setting recurrence.
Error: Invalid task ID. Please enter a number.
```

### Success Response
```
Task {id} recurrence set to {pattern}
```

---

## Command: Mark Complete (Enhanced)

### Syntax
```
mark <task_id> <status>
```

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `task_id` | int | Yes | ID of task to mark |
| `status` | str | Yes | `c` for complete, `i` for incomplete |

### Behavior
- **Non-recurring task**: Standard toggle behavior
- **Recurring task with due date**: 
  1. Mark original as complete
  2. Create new instance with next due date
  3. Copy all properties (title, description, priority, tags)
  4. Append "[Recurred from ID X]" to description
  5. Print confirmation with new task details

### Examples
```bash
# Non-recurring task
mark 5 c
Task 5 marked as complete.

# Recurring task
mark 3 c
Task 3 marked as complete.
New recurring task created: ID 6 "Weekly meeting" due 2025-02-28 10:00
```

---

## Command: List Tasks (Enhanced)

### Syntax
```
list
```

### Display Format
```
ID [PRIORITY] [STATUS] [INDICATOR] Due: YYYY-MM-DD HH:MM | Recur: pattern | Title | Tags | Description
```

### Indicator Rules
| Condition | Indicator |
|-----------|-----------|
| Due date in past, not completed | `[OVERDUE]` |
| Due date within 24 hours, not completed | `[SOON]` |
| Due date in future (>24 hours) | (none) |
| No due date | (none) |

### Display Examples
```
--- All Tasks ---
1 [H] ❌ [OVERDUE] Due: 2025-01-15 14:00 | Recur: weekly | Urgent report | #work | Submit Q1
2 [M] ⏳ [SOON] Due: 2025-02-21 09:00 | Recur: - | Doctor appointment | #personal | -
3 [L] ❌ Due: 2025-03-01 | Recur: monthly | Pay rent | #finance | -
4 [M] ✅ Due: - | Recur: daily | Morning exercise | #health | -
5 [H] ❌ Due: - | Recur: - | Critical bug fix | #work #urgent | -
```

### Reminders Section (Precedes Task List)
```
========================================
REMINDERS
========================================
OVERDUE (2):
  - Urgent report (ID 1) - Due: 2025-01-15 14:00
  - Team presentation (ID 7) - Due: 2025-02-18 15:00
DUE SOON (1):
  - Doctor appointment (ID 2) - Due: 2025-02-21 09:00
========================================

--- All Tasks ---
...
```

---

## Repository Method Contracts

### set_due_date
```python
def set_due_date(self, task_id: int, due_str: str) -> Optional[Task]:
    """
    Set due date for a task.
    
    Precondition: task_id exists
    Precondition: due_str matches "YYYY-MM-DD" or "YYYY-MM-DD HH:MM"
    
    Postcondition: task.due_date set to parsed datetime
    Postcondition: task returned with updated due_date
    
    Raises:
        ValueError: If due_str format invalid
        KeyError: If task_id not found
    """
```

### set_recurrence
```python
def set_recurrence(self, task_id: int, pattern: str) -> Optional[Task]:
    """
    Set recurrence pattern for a task.
    
    Precondition: task_id exists
    Precondition: due_date is set on task
    Precondition: pattern in ["daily", "weekly", "monthly", "yearly"]
    
    Postcondition: task.recurrence set to pattern (lowercase)
    Postcondition: task returned with updated recurrence
    
    Raises:
        ValueError: If pattern invalid or due_date not set
        KeyError: If task_id not found
    """
```

### get_overdue_tasks
```python
def get_overdue_tasks(self) -> List[Task]:
    """
    Get all overdue tasks.
    
    Postcondition: Returns list of tasks where:
        - task.due_date is not None
        - task.completed is False
        - task.due_date < datetime.now()
    
    Returns:
        List[Task] (may be empty)
    """
```

### get_upcoming_tasks
```python
def get_upcoming_tasks(self, hours: int = 24) -> List[Task]:
    """
    Get tasks due within specified hours.
    
    Postcondition: Returns list of tasks where:
        - task.due_date is not None
        - task.completed is False
        - datetime.now() < task.due_date <= datetime.now() + timedelta(hours)
    
    Returns:
        List[Task] (may be empty)
    """
```

### toggle_complete (Enhanced)
```python
def toggle_complete(self, task_id: int) -> Optional[Task]:
    """
    Toggle task completion status. If recurring, create next instance.
    
    Precondition: task_id exists
    
    Postcondition (non-recurring):
        - task.completed toggled
        - task returned
    
    Postcondition (recurring with due_date):
        - original task.completed = True
        - new task created with:
            - title = original.title
            - description = original.description + " [Recurred from ID {original.id}]"
            - priority = original.priority
            - tags = original.tags.copy()
            - due_date = calculate_next_due(original.due_date, original.recurrence)
            - recurrence = original.recurrence
            - completed = False
        - new task added to repository
        - confirmation printed
        - original task returned
    """
```

---

## Error Taxonomy

| Error Type | Trigger | Message |
|------------|---------|---------|
| `InvalidDateFormat` | due_str doesn't match expected formats | "Invalid date format. Use YYYY-MM-DD [HH:MM]" |
| `InvalidRecurrencePattern` | pattern not in valid set | "Unknown recurrence pattern. Use: daily, weekly, monthly, yearly" |
| `MissingDueDate` | Setting recurrence without due_date | "Please set a due date before setting recurrence." |
| `TaskNotFound` | task_id doesn't exist | "Error: Task with ID {id} not found." |
| `InvalidTaskId` | task_id not parseable as int | "Error: Invalid task ID. Please enter a number." |
