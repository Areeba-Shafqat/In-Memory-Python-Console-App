# Todo In-Memory Python Console App

A command-line todo application that stores tasks in memory, implementing basic CRUD operations and status management with enhanced organization and usability features.

## Setup

1. Make sure you have Python 3.13+ installed
2. Install UV package manager if you haven't already:
   ```
   pip install uv
   ```
3. Install project dependencies:
   ```
   uv sync
   ```
4. Run the application:
   ```
   uv run src/main.py
   ```

## Usage

Once the application starts, you will see a menu with the following options:

1. **Add Task**: Creates a new task with a title and description
2. **View Tasks**: Displays all tasks with their ID, priority, status, title, tags, and description
3. **Update Task**: Modifies the title or description of an existing task
4. **Delete Task**: Removes a task by its ID
5. **Mark Complete/Incomplete**: Changes the completion status of a task
6. **Exit**: Exits the application

### New Commands (Intermediate Level Features)

In addition to the menu options, you can use the following commands directly:

- `priority <id> <level>` - Set task priority (high/medium/low)
- `tag <id> <tag1>,<tag2>` - Add tags to a task (comma-separated)
- `search <keyword>` - Search tasks by keyword in title/description
- `filter status <completed|pending>` - Filter by completion status
- `filter priority <high|medium|low>` - Filter by priority
- `filter tag <tag>` - Filter by tag
- `sort priority` - Sort by priority (high to low)
- `sort alpha` - Sort alphabetically by title
- `sort reset` - Reset to default sort order

### Example Usage

#### Setting Priority
```
> priority 3 high
Task 3 priority set to high
```

#### Adding Tags
```
> tag 5 work,important
Tags ['work', 'important'] added to task 5
```

#### Searching Tasks
```
> search meeting
Found 2 tasks:
1 [H] ⏳ Schedule team meeting   #work #urgent   Discuss project timeline
3 [M] ✅ Meeting notes          #work           Send out meeting notes
```

#### Filtering Tasks
```
> filter priority high
Showing 3 high priority tasks:
1 [H] ⏳ Schedule team meeting   #work #urgent   Discuss project timeline
5 [H] ❌ Fix critical bug       #dev #urgent    Server is down
7 [H] ⏳ Prepare presentation   #work           For client meeting
```

#### Sorting Tasks
```
> sort priority
Tasks sorted by priority:
1 [H] ⏳ Schedule team meeting   #work #urgent   Discuss project timeline
5 [H] ❌ Fix critical bug       #dev #urgent    Server is down
2 [M] ⏳ Review code            #dev            PR #123
3 [L] ✅ Buy groceries         #personal       Milk, eggs, bread
```

### Example Workflow
1. Select "Add Task" to create a new task
2. Enter the title and description when prompted
3. Select "View Tasks" to see your tasks
4. Use "Mark Complete/Incomplete" to update task status
5. Use "Update Task" to modify task details
6. Use "Delete Task" to remove completed tasks
7. Use the new commands to organize tasks with priorities and tags
8. Search, filter, and sort tasks to improve productivity

---

## Advanced Features (Intelligent Level)

### Due Dates

Set due dates for tasks to track when they need to be completed:

#### Setting Due Date (Interactive)
```
> due 5
Enter due date (YYYY-MM-DD [HH:MM]): 2025-03-15 14:00
Task 5 due date set to 2025-03-15 14:00
```

#### Setting Due Date (Direct)
```
> due 5 2025-03-15
Task 5 due date set to 2025-03-15 00:00

> due 5 2025-03-15 14:00
Task 5 due date set to 2025-03-15 14:00
```

### Recurring Tasks

Mark tasks as recurring to automatically create new instances when completed:

#### Setting Recurrence (Interactive)
```
> recur 3
Enter recurrence pattern (daily/weekly/monthly/yearly): weekly
Task 3 recurrence set to weekly
```

#### Setting Recurrence (Direct)
```
> recur 3 weekly
Task 3 recurrence set to weekly

> recur 4 daily
Task 4 recurrence set to daily

> recur 5 monthly
Task 5 recurrence set to monthly

> recur 6 yearly
Task 6 recurrence set to yearly
```

### Task Indicators

Tasks display visual indicators based on due date status:

- **[OVERDUE]** - Task is past due date and not completed
- **[SOON]** - Task is due within 24 hours
- No indicator - Task is due in more than 24 hours or has no due date

#### Enhanced Task List Display
```
> list

--- All Tasks ---
1 [H] ❌ [OVERDUE] Submit report        Due: 2025-01-15 17:00 | Recur: weekly  #work #urgent  Q1 financial
2 [M] ❌ [SOON] Team meeting            Due: 2025-02-21 10:00 | Recur: -       #work          Sprint sync
3 [L] ❌ Pay rent                       Due: 2025-03-01 00:00 | Recur: monthly #finance       -
4 [M] ✅ Morning exercise               Due: -                | Recur: daily   #health        -
5 [H] ❌ Fix critical bug               Due: -                | Recur: -       #dev #urgent   Server down
```

### Reminders

The app automatically shows reminders for overdue and upcoming tasks:

- On app startup
- After running the `list` command

#### Example Reminders Output
```
========================================
REMINDERS
========================================
OVERDUE (2):
  - Submit report (ID 1) - Due: 2025-01-15 17:00
  - Team presentation (ID 7) - Due: 2025-02-18 15:00
DUE SOON (1):
  - Team meeting (ID 2) - Due: 2025-02-21 10:00
========================================
```

### Recurring Task Completion

When you mark a recurring task as complete, a new instance is automatically created:

```
> mark 3 c
Task 3 marked as complete.
New recurring task created: ID 8 "Team meeting" due 2025-02-28 10:00
```

The new task inherits all properties:
- Same title and description
- Same priority and tags
- Same recurrence pattern
- Next due date calculated based on pattern

### Recurrence Patterns

| Pattern | Calculation | Example |
|---------|-------------|---------|
| daily | +1 day | Jan 15 → Jan 16 |
| weekly | +7 days | Jan 15 → Jan 22 |
| monthly | Same day next month | Jan 31 → Feb 28 |
| yearly | Same date next year | Feb 29, 2024 → Feb 28, 2025 |

**Edge Cases Handled:**
- Month-end dates: Jan 31 → Feb 28 (or 29 in leap year)
- Leap year: Feb 29 → Feb 28 in non-leap years

### Backward Compatibility

Tasks created before the intelligent features work unchanged:
- Old tasks show "Due: -" and "Recur: -"
- No indicators displayed for tasks without due dates
- All existing commands continue to work as before