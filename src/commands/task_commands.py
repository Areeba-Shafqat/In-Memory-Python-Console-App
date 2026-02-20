"""
Command handlers for task operations.
"""
from typing import List, Optional, Tuple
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

    def add_task(self, title: str, description: str = "", priority: str = "medium", tags: List[str] = None) -> Task:
        """
        Handles the add task use case.
        """
        if tags is None:
            tags = []
        task = Task(id=0, title=title, description=description, completed=False, priority=priority, tags=tags)
        return self.repo.add_task(task)

    def list_tasks(self) -> List[Task]:
        """
        Handles the list tasks use case.
        """
        return self.repo.get_all_tasks()

    def update_task(self, task_id: int, title: str = None, description: str = None,
                    priority: str = None, tags: List[str] = None) -> Optional[Task]:
        """
        Handles the update task use case.
        """
        return self.repo.update_task(task_id, title, description, priority, tags)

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

    def set_priority(self, task_id: int, priority_level: str) -> Optional[Task]:
        """
        Sets the priority of a task.
        """
        if priority_level not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of 'high', 'medium', or 'low', got '{priority_level}'")
        return self.repo.set_priority(task_id, priority_level)

    def add_tags(self, task_id: int, tags_list: List[str]) -> Optional[Task]:
        """
        Adds tags to a task.
        """
        return self.repo.add_tags(task_id, tags_list)

    def remove_tags(self, task_id: int, tags_list: List[str]) -> Optional[Task]:
        """
        Removes tags from a task.
        """
        return self.repo.remove_tags(task_id, tags_list)

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Searches tasks by keyword in title or description.
        """
        return self.repo.search_tasks(keyword)

    def filter_tasks(self, status: bool = None, priority: str = None, tag: str = None) -> List[Task]:
        """
        Filters tasks by status, priority, or tag.
        """
        return self.repo.filter_tasks(status, priority, tag)

    def sort_tasks(self, tasks_list: List[Task], sort_by: str) -> List[Task]:
        """
        Sorts tasks by specified criteria.
        """
        return self.repo.sort_tasks(tasks_list, sort_by)

    def set_due_date_command(self, task_id: int, due_str: str) -> Tuple[Optional[Task], Optional[str]]:
        """
        Set due date for a task.
        
        Args:
            task_id: ID of task to update
            due_str: Due date string
        
        Returns:
            Tuple of (updated_task, error_message) where error_message is None on success
        """
        try:
            task = self.repo.set_due_date(task_id, due_str)
            if task is None:
                return None, f"Task with ID {task_id} not found."
            return task, None
        except ValueError as e:
            return None, str(e)

    def set_recurrence_command(self, task_id: int, pattern: str) -> Tuple[Optional[Task], Optional[str]]:
        """
        Set recurrence pattern for a task.
        
        Args:
            task_id: ID of task to update
            pattern: Recurrence pattern
        
        Returns:
            Tuple of (updated_task, error_message) where error_message is None on success
        """
        try:
            task = self.repo.set_recurrence(task_id, pattern)
            if task is None:
                return None, f"Task with ID {task_id} not found."
            return task, None
        except ValueError as e:
            return None, str(e)

    def toggle_complete_command(self, task_id: int) -> Tuple[Optional[Task], Optional[Task], Optional[str]]:
        """
        Toggle task completion. If recurring, creates new instance.
        
        Args:
            task_id: ID of task to toggle
        
        Returns:
            Tuple of (updated_task, new_task, error_message)
        """
        task = self.repo.get_task_by_id(task_id)
        if task is None:
            return None, None, f"Task with ID {task_id} not found."
        
        updated_task, new_task = self.repo.toggle_complete(task_id)
        return updated_task, new_task, None

    def get_overdue_tasks(self) -> List[Task]:
        """
        Get all overdue tasks.
        """
        return self.repo.get_overdue_tasks()

    def get_upcoming_tasks(self, hours: int = 24) -> List[Task]:
        """
        Get tasks due within specified hours.
        """
        return self.repo.get_upcoming_tasks(hours)

    def show_alerts(self) -> str:
        """
        Generate reminders alert string for overdue and upcoming tasks.
        
        Returns:
            Formatted alert string (empty if no alerts)
        """
        overdue = self.get_overdue_tasks()
        upcoming = self.get_upcoming_tasks(24)
        
        if not overdue and not upcoming:
            return ""
        
        lines = []
        lines.append("\n" + "=" * 40)
        lines.append("REMINDERS")
        lines.append("=" * 40)
        
        if overdue:
            lines.append(f"OVERDUE ({len(overdue)}):")
            for task in overdue:
                due_str = task.due_date.strftime("%Y-%m-%d %H:%M") if task.due_date else "Unknown"
                lines.append(f"  - {task.title} (ID {task.id}) - Due: {due_str}")
        
        if upcoming:
            lines.append(f"DUE SOON ({len(upcoming)}):")
            for task in upcoming:
                due_str = task.due_date.strftime("%Y-%m-%d %H:%M") if task.due_date else "Unknown"
                lines.append(f"  - {task.title} (ID {task.id}) - Due: {due_str}")
        
        lines.append("=" * 40 + "\n")
        return "\n".join(lines)