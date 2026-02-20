# Quickstart Guide: Todo Enhancement - Organization & Usability Features

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uv run python -m src.main
   ```

## New Features Overview

The application now includes three new intermediate-level features:

1. **Priorities & Tags**: Assign priority levels and tags to tasks
2. **Search & Filter**: Find tasks by keyword or filter by criteria
3. **Sort Tasks**: Order tasks by priority, alphabetically, or by creation

## Available Commands

### Basic Commands (from Phase I)
- `add` - Add a new task
- `list` - View all tasks
- `update <id>` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete/incomplete
- `quit` - Exit the application

### New Commands (Phase II)
- `priority <id> <level>` - Set task priority (high/medium/low)
- `tag <id> <tag1>,<tag2>` - Add tags to a task (comma-separated)
- `search <keyword>` - Search tasks by keyword in title/description
- `filter status <completed|pending>` - Filter by completion status
- `filter priority <high|medium|low>` - Filter by priority
- `filter tag <tag>` - Filter by tag
- `sort priority` - Sort by priority (high to low)
- `sort alpha` - Sort alphabetically by title
- `sort reset` - Reset to default sort order

## Usage Examples

### Setting Priority
```
> priority 3 high
Task 3 priority set to high
```

### Adding Tags
```
> tag 5 work,important
Tags ['work', 'important'] added to task 5
```

### Searching Tasks
```
> search meeting
Found 2 tasks:
1 [H] ⏳ Schedule team meeting   #work #urgent   Discuss project timeline
3 [M] ✅ Meeting notes          #work           Send out meeting notes
```

### Filtering Tasks
```
> filter priority high
Showing 3 high priority tasks:
1 [H] ⏳ Schedule team meeting   #work #urgent   Discuss project timeline
5 [H] ❌ Fix critical bug       #dev #urgent    Server is down
7 [H] ⏳ Prepare presentation   #work           For client meeting
```

### Sorting Tasks
```
> sort priority
Tasks sorted by priority:
1 [H] ⏳ Schedule team meeting   #work #urgent   Discuss project timeline
5 [H] ❌ Fix critical bug       #dev #urgent    Server is down
2 [M] ⏳ Review code            #dev            PR #123
3 [L] ✅ Buy groceries         #personal       Milk, eggs, bread
```

## Enhanced Display Format

The task list now shows additional information in this format:
```
{id} [{priority}] {status} {title:<20} #{tags} {description_preview}
```

Where:
- `{priority}`: [H] for high, [M] for medium, [L] for low
- `{status}`: ✅ for completed, ❌ for pending, ⏳ for pending
- `{tags}`: Comma-separated tags prefixed with #
- `{description_preview}`: First 30 characters of description

## Development

### Project Structure
```
src/
├── models.py      # Task dataclass with priority/tags
├── storage.py     # In-memory repository with CRUD + new operations
├── commands.py    # Business logic for new features
├── cli.py         # Enhanced CLI with new commands
└── main.py        # Entry point
```

### Adding New Features
1. Update the data model in `models.py` if needed
2. Add new methods to the repository in `storage.py`
3. Implement business logic in `commands.py`
4. Add command handlers in `cli.py`
5. Update this quickstart guide as needed