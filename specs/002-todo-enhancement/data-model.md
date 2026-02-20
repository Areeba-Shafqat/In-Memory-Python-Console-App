# Data Model for Todo Enhancement - Organization & Usability Features

## Task Entity

The Task entity extends the existing model with new fields for priority and tags while maintaining backward compatibility.

### Fields

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| id | int | Auto-increment | Unique identifier for the task |
| title | str | N/A | Title of the task |
| description | str | N/A | Detailed description of the task |
| completed | bool | False | Completion status of the task |
| priority | str | "medium" | Priority level: "high", "medium", or "low" |
| tags | list[str] | [] | List of tags associated with the task |

### Dataclass Definition

```python
from dataclasses import dataclass, field
from typing import List

@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool = False
    priority: str = "medium"  # Values: "high", "medium", "low"
    tags: List[str] = field(default_factory=list)  # List of tags
```

### Validation Rules

1. **Priority Validation**: Must be one of "high", "medium", or "low" (case-insensitive)
2. **ID Uniqueness**: Each task must have a unique ID
3. **Required Fields**: title and description are required
4. **Tags Format**: Tags are stored as lowercase strings for consistent matching

### State Transitions

- **Creation**: New tasks are created with default priority "medium" and empty tags list
- **Priority Update**: Priority can be changed to any valid value
- **Tag Addition**: Tags can be added to the list
- **Tag Removal**: Individual tags can be removed from the list
- **Completion**: Task can be marked as completed or pending

## Repository Interface

### TodoRepository Class

The repository manages the in-memory storage of tasks and provides methods for all required operations.

#### Methods

| Method | Parameters | Return | Description |
|--------|------------|--------|-------------|
| add_task | title: str, description: str, priority: str = "medium", tags: List[str] = None | Task | Creates and stores a new task |
| get_task_by_id | task_id: int | Task or None | Retrieves a task by its ID |
| update_task | task_id: int, title: str = None, description: str = None, priority: str = None, tags: List[str] = None | Task or None | Updates properties of an existing task |
| delete_task | task_id: int | bool | Deletes a task by ID |
| toggle_complete | task_id: int | Task or None | Toggles the completion status of a task |
| set_priority | task_id: int, priority_level: str | Task or None | Sets the priority of a task |
| add_tags | task_id: int, tags_list: List[str] | Task or None | Adds tags to a task |
| remove_tags | task_id: int, tags_list: List[str] | Task or None | Removes tags from a task |
| search_tasks | keyword: str | List[Task] | Finds tasks containing the keyword in title or description |
| filter_tasks | status: bool = None, priority: str = None, tag: str = None | List[Task] | Filters tasks by status, priority, or tag |
| sort_tasks | tasks_list: List[Task], sort_by: str | List[Task] | Sorts tasks by specified criteria |
| get_all_tasks | None | List[Task] | Returns all tasks |

### Relationships

- The TodoRepository contains a collection of Task entities
- Each Task is uniquely identified by its ID within the repository
- Tags represent categorical associations that can apply to multiple tasks

## Backward Compatibility

### Handling Existing Tasks

For tasks created in Phase I without priority or tags fields:

1. **Dynamic Defaults**: When accessing priority, return "medium" if not set
2. **Dynamic Defaults**: When accessing tags, return empty list if not set
3. **Migration**: When updating a Phase I task with new features, the task gets the new fields with proper defaults

### Validation

All new validation rules apply equally to existing and new tasks after they are updated to include the new fields.