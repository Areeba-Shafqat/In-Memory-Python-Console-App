# API Contract: Todo In-Memory Python Console App

## Overview
This document describes the internal API contracts for the Todo In-Memory Python Console App. Since this is a console application with in-memory storage, the "API" refers to the internal interfaces between modules.

## Task Model Schema
```json
{
  "id": {
    "type": "integer",
    "description": "Unique identifier for the task",
    "required": true
  },
  "title": {
    "type": "string",
    "description": "Title of the task",
    "required": true
  },
  "description": {
    "type": "string",
    "description": "Detailed description of the task",
    "required": false
  },
  "completed": {
    "type": "boolean",
    "description": "Status indicator showing if the task is completed",
    "required": true,
    "default": false
  },
  "created_at": {
    "type": "string",
    "format": "date-time",
    "description": "Timestamp of when the task was created",
    "required": false
  }
}
```

## Internal Service Interfaces

### Storage Interface
```python
class InMemoryTaskRepository:
    def add_task(self, task: Task) -> Task:
        """Adds a new task to the repository and returns the task with assigned ID"""
    
    def get_all_tasks(self) -> List[Task]:
        """Returns all tasks in the repository"""
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Returns a specific task by its ID, or None if not found"""
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """Updates a task's details and returns the updated task, or None if not found"""
    
    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by ID and returns True if successful, False otherwise"""
    
    def mark_task_completed(self, task_id: int, completed: bool) -> Optional[Task]:
        """Marks a task as completed or incomplete and returns the updated task, or None if not found"""
```

### Command Interface
```python
class TaskCommands:
    def add_task(self, title: str, description: str = "") -> Task:
        """Handles the add task use case"""
    
    def list_tasks(self) -> List[Task]:
        """Handles the list tasks use case"""
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """Handles the update task use case"""
    
    def delete_task(self, task_id: int) -> bool:
        """Handles the delete task use case"""
    
    def mark_task_completed(self, task_id: int, completed: bool) -> Optional[Task]:
        """Handles the mark task completed use case"""
```

### CLI Interface
```python
class TodoAppCLI:
    def start(self):
        """Starts the command-line interface loop"""
    
    def display_menu(self):
        """Displays the main menu options"""
    
    def handle_user_input(self, choice: str):
        """Processes the user's menu choice"""
```