# Quickstart Guide: Todo In-Memory Python Console App

## Prerequisites
- Python 3.13+
- UV package manager

## Setup Instructions

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Install dependencies using UV:
```bash
uv sync
```

3. Run the application:
```bash
uv run src/main.py
```

## Usage Instructions

Once the application starts, you will see a menu with the following options:

1. **Add Task**: Creates a new task with a title and description
2. **View Tasks**: Displays all tasks with their ID, title, description, and completion status
3. **Update Task**: Modifies the title or description of an existing task
4. **Delete Task**: Removes a task by its ID
5. **Mark Complete/Incomplete**: Changes the completion status of a task
6. **Exit**: Exits the application

### Example Workflow
1. Select "Add Task" to create a new task
2. Enter the title and description when prompted
3. Select "View Tasks" to see your tasks
4. Use "Mark Complete/Incomplete" to update task status
5. Use "Update Task" to modify task details
6. Use "Delete Task" to remove completed tasks

## Troubleshooting

- If you encounter any errors, ensure you have Python 3.13+ installed
- Make sure all dependencies are installed via `uv sync`
- If the application crashes, restart using `uv run src/main.py`