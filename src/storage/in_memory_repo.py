"""
In-memory storage repository for tasks.
"""
from typing import List, Optional
try:
    from ..models.task import Task
except ImportError:
    # For testing purposes when run from root
    import sys
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
    from src.models.task import Task


class InMemoryTaskRepository:
    """
    Implements the storage interface for tasks using in-memory storage.
    """
    
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1
    
    def add_task(self, task: Task) -> Task:
        """
        Adds a new task to the repository and returns the task with assigned ID.
        """
        task.id = self._next_id
        self._tasks.append(task)
        self._next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks in the repository.
        """
        return self._tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Returns a specific task by its ID, or None if not found.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """
        Updates a task's details and returns the updated task, or None if not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by ID and returns True if successful, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False
    
    def mark_task_completed(self, task_id: int, completed: bool) -> Optional[Task]:
        """
        Marks a task as completed or incomplete and returns the updated task, or None if not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = completed
        return task