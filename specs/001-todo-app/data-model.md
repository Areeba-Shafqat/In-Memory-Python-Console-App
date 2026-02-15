# Data Model: Todo In-Memory Python Console App

## Task Entity

### Fields
- **id** (int): Unique identifier for the task, auto-incremented
- **title** (str): Title of the task, required field
- **description** (str): Detailed description of the task, optional field
- **completed** (bool): Status indicator showing if the task is completed, default False
- **created_at** (datetime): Timestamp of when the task was created, optional field

### Relationships
- The Task entity exists independently within the Todo List collection
- No foreign key relationships as this is an in-memory, single-user application

### Validation Rules
- Title must be a non-empty string
- ID must be unique within the application session
- Completed status must be a boolean value

### State Transitions
- A task starts with `completed=False` when created
- A task can transition from `completed=False` to `completed=True` when marked complete
- A task can transition from `completed=True` to `completed=False` when marked incomplete

## Todo List Collection

### Description
- A collection of Task entities stored in memory during application runtime
- Implemented as a Python list containing Task objects

### Operations
- Add a new Task to the collection
- Retrieve all Tasks from the collection
- Update a specific Task in the collection by ID
- Delete a specific Task from the collection by ID
- Find a specific Task by ID