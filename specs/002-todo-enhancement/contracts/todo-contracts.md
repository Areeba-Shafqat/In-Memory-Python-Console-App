# API Contracts for Todo Enhancement - Organization & Usability Features

## Command Interface Contracts

This document defines the contracts for the new commands added in Phase II of the todo application.

### Priority Command
- **Command**: `priority <id> <level>`
- **Parameters**:
  - `id` (int): Task identifier
  - `level` (str): Priority level ("high", "medium", "low")
- **Returns**: Confirmation message or error
- **Errors**: 
  - "Task <id> not found" if task doesn't exist
  - "Invalid priority: use high/medium/low" if level is invalid

### Tag Command
- **Command**: `tag <id> <tags>`
- **Parameters**:
  - `id` (int): Task identifier
  - `tags` (str): Comma-separated tags
- **Returns**: Confirmation message or error
- **Errors**:
  - "Task <id> not found" if task doesn't exist

### Search Command
- **Command**: `search <keyword>`
- **Parameters**:
  - `keyword` (str): Search term
- **Returns**: List of matching tasks in enhanced format
- **Errors**: "No tasks match search term '<keyword>'" if no matches

### Filter Command
- **Command**: `filter <criteria> <value>`
- **Parameters**:
  - `criteria` (str): "status", "priority", or "tag"
  - `value` (str): Filter value
- **Returns**: List of filtered tasks in enhanced format
- **Errors**: 
  - "Invalid filter criteria" if criteria is not supported
  - "No tasks match filter" if no matches

### Sort Command
- **Command**: `sort <method>`
- **Parameters**:
  - `method` (str): "priority", "alpha", or "reset"
- **Returns**: Confirmation message
- **Errors**: "Invalid sort method" if method is not supported

## Data Contracts

### Task Object
```python
{
    "id": int,           # Unique identifier
    "title": str,        # Task title
    "description": str,  # Task description
    "completed": bool,   # Completion status
    "priority": str,     # Priority level ("high", "medium", "low")
    "tags": list[str]    # List of tags
}
```

### Enhanced Display Format
The system shall display tasks in the following format:
```
{id} [{priority_indicator}] {status_symbol} {title:<20} #{tags_joined} {description_preview}
```

Where:
- `priority_indicator`: "H" for high, "M" for medium, "L" for low
- `status_symbol`: "✅" for completed, "❌" or "⏳" for pending
- `tags_joined`: Comma-separated tags joined with "#"
- `description_preview`: First 30 characters of description