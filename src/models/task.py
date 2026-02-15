"""
Task model representing a single todo item.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with attributes: ID (unique identifier), 
    Title (string), Description (string), Status (complete/incomplete).
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: Optional[datetime] = None
    
    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Title must be a non-empty string")
        
        if self.created_at is None:
            self.created_at = datetime.now()