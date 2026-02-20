# Quick Start: Intelligent Recurring Tasks and Due Date Reminders

**Feature**: 003-intelligent-recurring-due  
**Date**: 2026-02-20  
**Purpose**: Demonstrate new features with practical examples

---

## Setup

```bash
# Ensure you're in the project directory
cd C:\Users\Pc\hackathon-2\phase-1

# Activate virtual environment (if not already active)
.venv\Scripts\activate

# Run the application
uv run src\main.py
```

---

## Feature 1: Setting Due Dates

### Example 1.1: Set Due Date with Interactive Prompt

```
Welcome to the Todo App!

========================================
TODO APP MENU
========================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
Commands: due <id>, recur <id>, priority <id> <level>, tag <id> <tags>
          search <keyword>, filter status|priority|tag <value>, sort priority|alpha|reset
0. Exit
========================================

Enter your choice: 1

--- Add New Task ---
Enter task title: Submit quarterly report
Enter task description (optional): Q1 financial summary for board meeting
Task added successfully with ID: 1

Enter your choice: due 1

Enter due date (YYYY-MM-DD [HH:MM]): 2025-02-28 17:00
Task 1 due date set to 2025-02-28 17:00
```

### Example 1.2: Set Due Date Direct Command

```
Enter your choice: due 2 2025-03-15
Task 2 due date set to 2025-03-15 00:00
```

### Example 1.3: Invalid Date Format

```
Enter your choice: due 3 28-02-2025
Error: Invalid date format. Use YYYY-MM-DD [HH:MM]
```

---

## Feature 2: Setting Recurrence

### Example 2.1: Set Weekly Recurrence

```
Enter your choice: recur 1

Enter recurrence pattern (daily/weekly/monthly/yearly): weekly
Task 1 recurrence set to weekly
```

### Example 2.2: Set Daily Recurrence Direct

```
Enter your choice: recur 4 daily
Task 4 recurrence set to daily
```

### Example 2.3: Recurrence Without Due Date

```
Enter your choice: recur 5 weekly
Error: Please set a due date before setting recurrence.
```

### Example 2.4: Invalid Recurrence Pattern

```
Enter your choice: recur 1 biweekly
Error: Unknown recurrence pattern. Use: daily, weekly, monthly, yearly
```

---

## Feature 3: Viewing Tasks with Indicators

### Example 3.1: List with Mixed Indicators

```
Enter your choice: list

========================================
REMINDERS
========================================
OVERDUE (1):
  - Submit quarterly report (ID 1) - Due: 2025-02-15 17:00
DUE SOON (2):
  - Team standup (ID 3) - Due: 2025-02-21 09:00
  - Call mom (ID 4) - Due: 2025-02-21 18:00
========================================

--- All Tasks ---
1 [H] ❌ [OVERDUE] Due: 2025-02-15 17:00 | Recur: weekly | Submit quarterly report | #work #urgent | Q1 financial
2 [M] ❌ Due: 2025-03-20 | Recur: - | Dentist appointment | #personal | -
3 [M] ⏳ [SOON] Due: 2025-02-21 09:00 | Recur: daily | Team standup | #work | -
4 [L] ❌ [SOON] Due: 2025-02-21 18:00 | Recur: - | Call mom | #personal | -
5 [M] ✅ Due: - | Recur: daily | Morning exercise | #health | -
6 [H] ❌ Due: - | Recur: - | Fix critical bug | #work #urgent | -
```

### Example 3.2: List with No Reminders

```
Enter your choice: list

--- All Tasks ---
1 [M] ❌ Due: 2025-04-01 | Recur: - | Plan vacation | #personal | -
2 [L] ✅ Due: - | Recur: - | Old completed task | #archive | -
```

---

## Feature 4: Completing Recurring Tasks

### Example 4.1: Complete Weekly Recurring Task

```
Enter your choice: list

--- All Tasks ---
1 [M] ❌ [SOON] Due: 2025-02-21 10:00 | Recur: weekly | Team meeting | #work | Sprint sync

Enter your choice: mark 1 c

Task 1 marked as complete.
New recurring task created: ID 7 "Team meeting" due 2025-02-28 10:00

Enter your choice: list

--- All Tasks ---
1 [M] ✅ Due: 2025-02-21 10:00 | Recur: weekly | Team meeting | #work | Sprint sync [Recurred from ID 1]
7 [M] ❌ [SOON] Due: 2025-02-28 10:00 | Recur: weekly | Team meeting | #work | Sprint sync
```

### Example 4.2: Complete Daily Recurring Task

```
Enter your choice: mark 3 c

Task 3 marked as complete.
New recurring task created: ID 8 "Morning standup" due 2025-02-22 09:00
```

### Example 4.3: Complete Monthly Recurring Task (Month-End Handling)

```
# Task with due date Jan 31, monthly recurrence
Enter your choice: mark 5 c

Task 5 marked as complete.
New recurring task created: ID 9 "Pay rent" due 2025-02-28 00:00
# Note: Feb 28 used instead of Feb 31 (doesn't exist)
```

### Example 4.4: Complete Yearly Recurring Task (Leap Year Handling)

```
# Task with due date Feb 29, 2024 (leap year), yearly recurrence
Enter your choice: mark 6 c

Task 6 marked as complete.
New recurring task created: ID 10 "Annual review" due 2025-02-28 00:00
# Note: Feb 28 used instead of Feb 29 (2025 is not a leap year)
```

---

## Feature 5: Backward Compatibility

### Example 5.1: Old Tasks Still Work

```
# Tasks created before this feature
Enter your choice: list

--- All Tasks ---
1 [M] ❌ Buy groceries         #personal - -
2 [H] ✅ Fix login bug         #work #urgent - -
3 [L] ❌ Read book             #personal - -
```

### Example 5.2: Complete Non-Recurring Task (No Auto-Create)

```
Enter your choice: mark 1 c
Task 1 marked as complete.
# No new task created (not recurring)
```

---

## Full Demo Flow

### Scenario: Set Up Weekly Recurring Meeting with Reminders

```bash
# Step 1: Add task
Enter your choice: 1
Enter task title: Weekly team sync
Enter task description: Sprint review and planning
Task added successfully with ID: 1

# Step 2: Set due date
Enter your choice: due 1 2025-02-25 10:00
Task 1 due date set to 2025-02-25 10:00

# Step 3: Set recurrence
Enter your choice: recur 1 weekly
Task 1 recurrence set to weekly

# Step 4: View with indicators
Enter your choice: list

========================================
REMINDERS
========================================
DUE SOON (1):
  - Weekly team sync (ID 1) - Due: 2025-02-25 10:00
========================================

--- All Tasks ---
1 [M] ❌ [SOON] Due: 2025-02-25 10:00 | Recur: weekly | Weekly team sync | - | Sprint review

# Step 5: Complete recurring task
Enter your choice: mark 1 c

Task 1 marked as complete.
New recurring task created: ID 2 "Weekly team sync" due 2025-03-04 10:00

# Step 6: Verify new instance
Enter your choice: list

--- All Tasks ---
1 [M] ✅ Due: 2025-02-25 10:00 | Recur: weekly | Weekly team sync | - | Sprint review [Recurred from ID 1]
2 [M] ❌ Due: 2025-03-04 10:00 | Recur: weekly | Weekly team sync | - | Sprint review
```

---

## Command Reference

| Command | Description | Example |
|---------|-------------|---------|
| `due <id>` | Set due date (interactive) | `due 5` |
| `due <id> <date>` | Set due date (direct) | `due 5 2025-12-25` |
| `due <id> <date> <time>` | Set due date with time | `due 5 2025-12-25 14:00` |
| `recur <id>` | Set recurrence (interactive) | `recur 5` |
| `recur <id> <pattern>` | Set recurrence (direct) | `recur 5 weekly` |
| `mark <id> c` | Mark complete | `mark 5 c` |
| `mark <id> i` | Mark incomplete | `mark 5 i` |
| `list` | View all tasks with indicators | `list` |

---

## Troubleshooting

### Issue: "Invalid date format"
**Solution**: Use format `YYYY-MM-DD` or `YYYY-MM-DD HH:MM`
- ✅ `2025-12-25`
- ✅ `2025-12-25 14:00`
- ❌ `25-12-2025`
- ❌ `12/25/2025`

### Issue: "Please set a due date before setting recurrence"
**Solution**: Set due date first with `due <id> <date>`, then set recurrence

### Issue: No reminders showing
**Solution**: Reminders only appear when tasks are overdue or due within 24 hours. Check task due dates.

### Issue: Monthly recurrence on 31st
**Solution**: System automatically uses last day of month (e.g., Jan 31 → Feb 28/29, Apr 30)
