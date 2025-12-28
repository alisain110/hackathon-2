"""
Task service for the Intermediate Todo In-Memory CLI Application
Handles business logic for task operations with enhanced features
"""
from typing import List, Optional, Dict, Any
from sre.models.task import InMemoryTaskStore, Task


class TaskService:
    """Business logic layer for task operations with enhanced features"""

    def __init__(self):
        self.store = InMemoryTaskStore()

    def add_task(self, title: str, description: Optional[str] = None,
                 priority: str = "Medium", tags: Optional[List[str]] = None) -> Task:
        """Add a new task with optional priority and tags"""
        return self.store.create_task(title, description, priority, tags)

    def view_tasks(self) -> List[Task]:
        """Get all tasks"""
        return self.store.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None, priority: Optional[str] = None,
                    tags: Optional[List[str]] = None) -> Optional[Task]:
        """Update a task's fields"""
        return self.store.update_task(task_id, title, description, priority, tags)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        return self.store.delete_task(task_id)

    def complete_task(self, task_id: int) -> Optional[Task]:
        """Toggle the completion status of a task"""
        return self.store.toggle_task_completion(task_id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID"""
        return self.store.get_task(task_id)

    def get_next_id(self) -> int:
        """Get the next available ID"""
        return self.store.get_next_id()

    def search_tasks(self, keyword: str) -> List[Task]:
        """Search tasks by keyword in title or description"""
        all_tasks = self.view_tasks()
        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in all_tasks:
            if keyword_lower in task.title.lower() or \
               (task.description and keyword_lower in task.description.lower()):
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, status: Optional[str] = None, priority: Optional[str] = None,
                     tag: Optional[str] = None) -> List[Task]:
        """Filter tasks by status, priority, or tag"""
        all_tasks = self.view_tasks()
        filtered_tasks = []

        for task in all_tasks:
            # Check status filter
            if status:
                if status == "done" and not task.completed:
                    continue
                elif status == "pending" and task.completed:
                    continue

            # Check priority filter
            if priority:
                # Accept both full names and abbreviations
                priority_map = {
                    "H": "High", "M": "Medium", "L": "Low",
                    "High": "High", "Medium": "Medium", "Low": "Low"
                }
                if priority not in priority_map:
                    continue
                if task.priority != priority_map[priority]:
                    continue

            # Check tag filter
            if tag:
                if tag not in task.tags:
                    continue

            filtered_tasks.append(task)

        return filtered_tasks

    def sort_tasks(self, sort_by: str) -> List[Task]:
        """Sort tasks by alpha, priority, or date"""
        all_tasks = self.view_tasks()

        if sort_by == "alpha":
            # Sort alphabetically by title
            return sorted(all_tasks, key=lambda x: x.title.lower())
        elif sort_by == "priority":
            # Sort by priority: High > Medium > Low
            priority_order = {"High": 1, "Medium": 2, "Low": 3}
            return sorted(all_tasks, key=lambda x: priority_order[x.priority])
        elif sort_by == "date":
            # Sort by date: Newest first
            return sorted(all_tasks, key=lambda x: x.created_at, reverse=True)
        else:
            # Default: return as is
            return all_tasks