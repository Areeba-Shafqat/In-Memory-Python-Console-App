"""
Command handlers for task operations.
"""
from typing import List, Optional
try:
    from ..models.task import Task
    from ..storage.in_memory_repo import InMemoryTaskRepository
except ImportError:
    # For testing purposes when run from root
    import sys
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
    from src.models.task import Task
    from src.storage.in_memory_repo import InMemoryTaskRepository


class TaskCommands:
    """
    Handles the business logic for task operations.
    """
    
    def __init__(self):
        self.repo = InMemoryTaskRepository()
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Handles the add task use case.
        """
        task = Task(id=0, title=title, description=description, completed=False)
        return self.repo.add_task(task)
    
    def list_tasks(self) -> List[Task]:
        """
        Handles the list tasks use case.
        """
        return self.repo.get_all_tasks()
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """
        Handles the update task use case.
        """
        return self.repo.update_task(task_id, title, description)
    
    def delete_task(self, task_id: int) -> bool:
        """
        Handles the delete task use case.
        """
        return self.repo.delete_task(task_id)
    
    def mark_task_completed(self, task_id: int, completed: bool) -> Optional[Task]:
        """
        Handles the mark task completed use case.
        """
        return self.repo.mark_task_completed(task_id, completed)