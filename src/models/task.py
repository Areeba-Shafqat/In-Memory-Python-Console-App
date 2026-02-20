"""
Task model representing a single todo item.
"""
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Optional, List


@dataclass
class Task:
    """
    Represents a single todo item with attributes: ID (unique identifier),
    Title (string), Description (string), Status (complete/incomplete),
    Priority (string), Tags (list of strings), Due Date (optional),
    Recurrence Pattern (optional).
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: str = "medium"  # Values: "high", "medium", "low"
    tags: List[str] = field(default_factory=list)  # List of tags
    created_at: Optional[datetime] = None
    due_date: Optional[datetime] = None  # Optional due date with time
    recurrence: Optional[str] = None  # Recurrence pattern: daily, weekly, monthly, yearly

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Title must be a non-empty string")

        if self.created_at is None:
            self.created_at = datetime.now()

        # Validate priority if it's set
        if hasattr(self, 'priority') and self.priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of 'high', 'medium', or 'low', got '{self.priority}'")
        
        # Validate recurrence pattern if set
        if self.recurrence is not None and self.recurrence not in ["daily", "weekly", "monthly", "yearly"]:
            raise ValueError(f"Recurrence must be one of 'daily', 'weekly', 'monthly', 'yearly', got '{self.recurrence}'")

    def is_overdue(self) -> bool:
        """
        Check if task is overdue (past due date and not completed).
        
        Returns:
            True if due_date is in the past and completed is False
            False if no due_date, completed, or due_date in future
        """
        if not self.due_date or self.completed:
            return False
        return datetime.now() > self.due_date

    def is_upcoming(self, hours: int = 24) -> bool:
        """
        Check if task is due within specified hours (not overdue, not completed).
        
        Args:
            hours: Number of hours to look ahead (default 24)
        
        Returns:
            True if due_date is in future but within hours threshold
            False if no due_date, completed, overdue, or beyond threshold
        """
        if not self.due_date or self.completed:
            return False
        
        now = datetime.now()
        if now > self.due_date:  # Already overdue
            return False
        
        threshold = now + timedelta(hours=hours)
        return self.due_date <= threshold