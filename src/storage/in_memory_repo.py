"""
In-memory storage repository for tasks.
"""
from typing import List, Optional
from datetime import datetime, timedelta
try:
    from ..models.task import Task
except ImportError:
    # For testing purposes when run from root
    import sys
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
    from src.models.task import Task


def calculate_next_due(current_due: datetime, pattern: str) -> datetime:
    """
    Calculate next due date based on recurrence pattern.
    
    Args:
        current_due: Current due date
        pattern: Recurrence pattern (daily, weekly, monthly, yearly)
    
    Returns:
        Next due date
    
    Raises:
        ValueError: If pattern is invalid
    """
    if pattern == "daily":
        return current_due + timedelta(days=1)
    elif pattern == "weekly":
        return current_due + timedelta(days=7)
    elif pattern == "monthly":
        # Handle month-end edge cases
        if current_due.month == 12:
            # December → January next year
            try:
                return current_due.replace(year=current_due.year + 1, month=1)
            except ValueError:
                return current_due.replace(year=current_due.year + 1, month=1, day=1) - timedelta(days=1)
        else:
            try:
                return current_due.replace(month=current_due.month + 1)
            except ValueError:
                # Day doesn't exist in next month (e.g., 31st → 30-day month)
                # Use last day of next month
                next_month = current_due.month + 2
                next_year = current_due.year
                if next_month > 12:
                    next_month = 1
                    next_year += 1
                return current_due.replace(year=next_year, month=next_month, day=1) - timedelta(days=1)
    elif pattern == "yearly":
        # Handle leap year edge case (Feb 29 → Feb 28)
        try:
            return current_due.replace(year=current_due.year + 1)
        except ValueError:
            return current_due.replace(year=current_due.year + 1, month=2, day=28)
    else:
        raise ValueError(f"Unknown recurrence pattern: {pattern}")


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

    def update_task(self, task_id: int, title: str = None, description: str = None,
                    priority: str = None, tags: List[str] = None) -> Optional[Task]:
        """
        Updates a task's details and returns the updated task, or None if not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if priority is not None:
                task.priority = priority
            if tags is not None:
                task.tags = tags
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

    def set_priority(self, task_id: int, priority_level: str) -> Optional[Task]:
        """
        Sets the priority of a task and returns the updated task, or None if not found.
        """
        if priority_level not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of 'high', 'medium', or 'low', got '{priority_level}'")

        task = self.get_task_by_id(task_id)
        if task:
            task.priority = priority_level
        return task

    def add_tags(self, task_id: int, tags_list: List[str]) -> Optional[Task]:
        """
        Adds tags to a task and returns the updated task, or None if not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            for tag in tags_list:
                if tag not in task.tags:
                    task.tags.append(tag)
        return task

    def remove_tags(self, task_id: int, tags_list: List[str]) -> Optional[Task]:
        """
        Removes tags from a task and returns the updated task, or None if not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            for tag in tags_list:
                if tag in task.tags:
                    task.tags.remove(tag)
        return task

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Finds tasks containing the keyword in title or description (case-insensitive).
        """
        keyword_lower = keyword.lower()
        matching_tasks = []
        for task in self._tasks:
            if keyword_lower in task.title.lower() or keyword_lower in task.description.lower():
                matching_tasks.append(task)
        return matching_tasks

    def filter_tasks(self, status: bool = None, priority: str = None, tag: str = None) -> List[Task]:
        """
        Filters tasks by status, priority, or tag (exact match).
        """
        filtered_tasks = []
        for task in self._tasks:
            # Check status filter
            if status is not None and task.completed != status:
                continue
            # Check priority filter
            if priority is not None and task.priority != priority:
                continue
            # Check tag filter
            if tag is not None and tag not in task.tags:
                continue
            filtered_tasks.append(task)
        return filtered_tasks

    def sort_tasks(self, tasks_list: List[Task], sort_by: str) -> List[Task]:
        """
        Sorts tasks by specified criteria.
        """
        if sort_by == "priority":
            # Define priority order: high > medium > low
            priority_order = {"high": 1, "medium": 2, "low": 3}
            return sorted(tasks_list, key=lambda t: priority_order[t.priority])
        elif sort_by == "alpha":
            return sorted(tasks_list, key=lambda t: t.title.lower())
        elif sort_by == "created":
            # Default order (original order)
            return tasks_list
        else:
            # Default to priority sort if invalid sort_by value
            priority_order = {"high": 1, "medium": 2, "low": 3}
            return sorted(tasks_list, key=lambda t: priority_order[t.priority])

    def set_due_date(self, task_id: int, due_str: str) -> Optional[Task]:
        """
        Set due date for a task.
        
        Args:
            task_id: ID of task to update
            due_str: Due date string in "YYYY-MM-DD" or "YYYY-MM-DD HH:MM" format
        
        Returns:
            Updated task or None if not found
        
        Raises:
            ValueError: If due_str format is invalid
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None
        
        # Parse due date with format fallback
        formats = ["%Y-%m-%d %H:%M", "%Y-%m-%d"]
        due_date = None
        for fmt in formats:
            try:
                due_date = datetime.strptime(due_str, fmt)
                break
            except ValueError:
                continue
        
        if due_date is None:
            raise ValueError(f"Invalid date format. Use YYYY-MM-DD [HH:MM]")
        
        task.due_date = due_date
        return task

    def set_recurrence(self, task_id: int, pattern: str) -> Optional[Task]:
        """
        Set recurrence pattern for a task.
        
        Args:
            task_id: ID of task to update
            pattern: Recurrence pattern ("daily", "weekly", "monthly", "yearly")
        
        Returns:
            Updated task or None if not found
        
        Raises:
            ValueError: If pattern is invalid or due_date not set
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None
        
        # Validate pattern
        pattern = pattern.lower()
        if pattern not in ["daily", "weekly", "monthly", "yearly"]:
            raise ValueError(f"Unknown recurrence pattern. Use: daily, weekly, monthly, yearly")
        
        # Check if due_date is set
        if task.due_date is None:
            raise ValueError("Please set a due date before setting recurrence.")
        
        task.recurrence = pattern
        return task

    def get_overdue_tasks(self) -> List[Task]:
        """
        Get all overdue tasks (past due date, not completed).
        
        Returns:
            List of overdue tasks
        """
        return [task for task in self._tasks if task.is_overdue()]

    def get_upcoming_tasks(self, hours: int = 24) -> List[Task]:
        """
        Get tasks due within specified hours (not overdue, not completed).
        
        Args:
            hours: Hours threshold (default 24)
        
        Returns:
            List of upcoming tasks
        """
        return [task for task in self._tasks if task.is_upcoming(hours)]

    def toggle_complete(self, task_id: int) -> tuple[Optional[Task], Optional[Task]]:
        """
        Toggle task completion status. If recurring, create next instance.
        
        Args:
            task_id: ID of task to toggle
        
        Returns:
            Tuple of (updated_task, new_task) where new_task is None if not recurring
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None, None
        
        # Toggle completion status
        task.completed = not task.completed
        
        # If recurring and now complete, create next instance
        new_task = None
        if task.recurrence and task.due_date and task.completed:
            # Calculate next due date
            next_due = calculate_next_due(task.due_date, task.recurrence)
            
            # Create new task with same properties
            new_task = Task(
                id=0,  # Will be auto-assigned
                title=task.title,
                description=task.description + f" [Recurred from ID {task.id}]",
                completed=False,
                priority=task.priority,
                tags=task.tags.copy(),
                due_date=next_due,
                recurrence=task.recurrence
            )
            self.add_task(new_task)
        
        return task, new_task