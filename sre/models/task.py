"""
Task model for the Intermediate Todo In-Memory CLI Application
Implements in-memory storage with auto-incrementing IDs and enhanced fields
"""
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """Represents a single task in the todo list"""
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: str = "Medium"  # "High", "Medium", "Low"
    tags: List[str] = field(default_factory=list)
    created_at: str = ""  # ISO 8601 timestamp

    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().isoformat()


class InMemoryTaskStore:
    """In-memory storage for tasks with auto-incrementing IDs"""

    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def create_task(self, title: str, description: Optional[str] = None,
                   priority: str = "Medium", tags: Optional[List[str]] = None) -> Task:
        """Create a new task with auto-incremented ID"""
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        # Validate priority
        if priority not in ["High", "Medium", "Low"]:
            raise ValueError("Priority must be one of: High, Medium, Low")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description,
            completed=False,
            priority=priority,
            tags=tags if tags is not None else [],
            created_at=datetime.now().isoformat()
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID"""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None, priority: Optional[str] = None,
                   tags: Optional[List[str]] = None) -> Optional[Task]:
        """Update a task's fields"""
        task = self._tasks.get(task_id)
        if not task:
            return None

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description

        if priority is not None:
            if priority not in ["High", "Medium", "Low"]:
                raise ValueError("Priority must be one of: High, Medium, Low")
            task.priority = priority

        if tags is not None:
            task.tags = tags

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """Toggle the completion status of a task"""
        task = self._tasks.get(task_id)
        if task:
            task.completed = not task.completed
            return task
        return None

    def get_next_id(self) -> int:
        """Get the next available ID"""
        return self._next_id