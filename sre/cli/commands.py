"""
CLI commands for the Intermediate Todo In-Memory CLI Application
Implements command handlers for all enhanced features
"""
from typing import Optional, List
from sre.services.task_service import TaskService
import re


class CommandHandler:
    """Handles CLI commands for the enhanced todo application"""

    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def add_task(self, args: List[str]) -> str:
        """Add a new task with title, optional description, priority, and tags"""
        if not args:
            return "Error: Title is required. Usage: add 'title' ['description'] [--priority <H/M/L>] [--tags <tag1,tag2>]"

        # Parse arguments with options
        title = args[0].strip()
        if not title:
            return "Error: Title cannot be empty"

        description = None
        priority = "Medium"
        tags = []

        # Process optional arguments
        i = 1
        while i < len(args):
            if args[i] == "--priority" and i + 1 < len(args):
                priority_arg = args[i + 1]
                priority_map = {"H": "High", "M": "Medium", "L": "Low"}
                if priority_arg in priority_map:
                    priority = priority_map[priority_arg]
                elif priority_arg in ["High", "Medium", "Low"]:
                    priority = priority_arg
                else:
                    return f"Error: Priority must be one of: H, M, L, High, Medium, Low. Got: {priority_arg}"
                i += 2
            elif args[i] == "--tags" and i + 1 < len(args):
                tags_str = args[i + 1]
                tags = [tag.strip() for tag in tags_str.split(",")]
                i += 2
            else:
                if description is None:
                    description = args[i].strip()
                i += 1

        try:
            task = self.task_service.add_task(title, description, priority, tags)
            tags_str = f" Tags: {', '.join(task.tags)}" if task.tags else ""
            return f"Task [{task.id}] added successfully: '{task.title}' (Priority: {task.priority}){tags_str}"
        except ValueError as e:
            return f"Error: {str(e)}"

    def view_tasks(self, args: List[str]) -> str:
        """View all tasks in a formatted table"""
        tasks = self.task_service.view_tasks()

        if not tasks:
            return "No tasks found."

        # Create a formatted table
        output_lines = []
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        output_lines.append("| ID   | Title              | Status   | Priority      | Tags               |")
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")

        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            title = task.title[:18] + ".." if len(task.title) > 18 else task.title
            tags_str = ", ".join(task.tags[:2])  # Show only first 2 tags
            if len(task.tags) > 2:
                tags_str += ", .."
            tags_str = tags_str[:17] + ".." if len(tags_str) > 17 else tags_str

            output_lines.append(f"| {task.id:<4} | {title:<18} | {status:<8} | {task.priority:<13} | {tags_str:<18} |")

        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        return "\n".join(output_lines)

    def update_task(self, args: List[str]) -> str:
        """Update a task's title, description, or priority"""
        if len(args) < 2:
            return "Error: Task ID and at least one field to update are required. Usage: update ID [--title 'title'] [--desc 'description'] [--priority <H/M/L>]"

        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. ID must be a number."

        # Get the current task to check if it exists
        current_task = self.task_service.get_task(task_id)
        if not current_task:
            return f"Error: Task with ID {task_id} not found."

        # Process update options
        title = None
        description = None
        priority = None
        tags = None

        i = 1
        while i < len(args):
            if args[i] == "--title" and i + 1 < len(args):
                title = args[i + 1].strip()
                i += 2
            elif args[i] == "--desc" and i + 1 < len(args):
                description = args[i + 1].strip()
                i += 2
            elif args[i] == "--priority" and i + 1 < len(args):
                priority_arg = args[i + 1]
                priority_map = {"H": "High", "M": "Medium", "L": "Low"}
                if priority_arg in priority_map:
                    priority = priority_map[priority_arg]
                elif priority_arg in ["High", "Medium", "Low"]:
                    priority = priority_arg
                else:
                    return f"Error: Priority must be one of: H, M, L, High, Medium, Low. Got: {priority_arg}"
                i += 2
            elif args[i] == "--tags" and i + 1 < len(args):
                tags_str = args[i + 1]
                tags = [tag.strip() for tag in tags_str.split(",")]
                i += 2
            else:
                i += 1

        try:
            updated_task = self.task_service.update_task(task_id, title, description, priority, tags)
            return f"Task [{task_id}] updated successfully: '{updated_task.title}'"
        except ValueError as e:
            return f"Error: {str(e)}"

    def delete_task(self, args: List[str]) -> str:
        """Delete a task by ID"""
        if not args:
            return "Error: Task ID is required. Usage: delete ID"

        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. ID must be a number."

        if self.task_service.delete_task(task_id):
            return f"Task [{task_id}] deleted successfully."
        else:
            return f"Error: Task with ID {task_id} not found."

    def complete_task(self, args: List[str]) -> str:
        """Toggle the completion status of a task"""
        if not args:
            return "Error: Task ID is required. Usage: complete ID"

        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. ID must be a number."

        task = self.task_service.complete_task(task_id)
        if task:
            status = "completed" if task.completed else "incomplete"
            return f"Task [{task_id}] marked as {status}."
        else:
            return f"Error: Task with ID {task_id} not found."

    def search_tasks(self, args: List[str]) -> str:
        """Search tasks by keyword in title or description"""
        if not args:
            return "Error: Search keyword is required. Usage: search <keyword>"

        keyword = args[0]
        tasks = self.task_service.search_tasks(keyword)

        if not tasks:
            return f"No tasks found containing '{keyword}'."

        # Create a formatted table
        output_lines = []
        output_lines.append(f"Search results for '{keyword}':")
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        output_lines.append("| ID   | Title              | Status   | Priority      | Tags               |")
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")

        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            title = task.title[:18] + ".." if len(task.title) > 18 else task.title
            tags_str = ", ".join(task.tags[:2])  # Show only first 2 tags
            if len(task.tags) > 2:
                tags_str += ", .."
            tags_str = tags_str[:17] + ".." if len(tags_str) > 17 else tags_str

            output_lines.append(f"| {task.id:<4} | {title:<18} | {status:<8} | {task.priority:<13} | {tags_str:<18} |")

        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        return "\n".join(output_lines)

    def filter_tasks(self, args: List[str]) -> str:
        """Filter tasks by status, priority, or tag"""
        if not args:
            return "Error: Filter criteria required. Usage: filter [--status <done/pending>] [--priority <H/M/L>] [--tag <name>]"

        status = None
        priority = None
        tag = None

        i = 0
        while i < len(args):
            if args[i] == "--status" and i + 1 < len(args):
                status_arg = args[i + 1].lower()
                if status_arg in ["done", "completed", "finished"]:
                    status = "done"
                elif status_arg in ["pending", "open", "incomplete"]:
                    status = "pending"
                else:
                    return f"Error: Status must be one of: done, pending. Got: {status_arg}"
                i += 2
            elif args[i] == "--priority" and i + 1 < len(args):
                priority_arg = args[i + 1]
                priority_map = {"H": "High", "M": "Medium", "L": "Low"}
                if priority_arg in priority_map:
                    priority = priority_arg
                elif priority_arg in ["High", "Medium", "Low"]:
                    priority = priority_arg
                else:
                    return f"Error: Priority must be one of: H, M, L, High, Medium, Low. Got: {priority_arg}"
                i += 2
            elif args[i] == "--tag" and i + 1 < len(args):
                tag = args[i + 1]
                i += 2
            else:
                i += 1

        tasks = self.task_service.filter_tasks(status, priority, tag)

        if not tasks:
            return "No tasks found matching the filter criteria."

        # Create a formatted table
        output_lines = []
        filter_desc = []
        if status:
            filter_desc.append(f"status={status}")
        if priority:
            filter_desc.append(f"priority={priority}")
        if tag:
            filter_desc.append(f"tag={tag}")
        output_lines.append(f"Filtered tasks ({', '.join(filter_desc)}):")
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        output_lines.append("| ID   | Title              | Status   | Priority      | Tags               |")
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")

        for task in tasks:
            status_str = "Completed" if task.completed else "Pending"
            title = task.title[:18] + ".." if len(task.title) > 18 else task.title
            tags_str = ", ".join(task.tags[:2])  # Show only first 2 tags
            if len(task.tags) > 2:
                tags_str += ", .."
            tags_str = tags_str[:17] + ".." if len(tags_str) > 17 else tags_str

            output_lines.append(f"| {task.id:<4} | {title:<18} | {status_str:<8} | {task.priority:<13} | {tags_str:<18} |")

        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        return "\n".join(output_lines)

    def sort_tasks(self, args: List[str]) -> str:
        """Sort tasks by alpha, priority, or date"""
        if not args:
            return "Error: Sort method required. Usage: sort <alpha|priority|date>"

        sort_method = args[0].lower()
        if sort_method not in ["alpha", "priority", "date"]:
            return f"Error: Sort method must be one of: alpha, priority, date. Got: {sort_method}"

        tasks = self.task_service.sort_tasks(sort_method)

        if not tasks:
            return "No tasks found."

        # Create a formatted table
        output_lines = []
        output_lines.append(f"Tasks sorted by {sort_method}:")
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        output_lines.append("| ID   | Title              | Status   | Priority      | Tags               |")
        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")

        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            title = task.title[:18] + ".." if len(task.title) > 18 else task.title
            tags_str = ", ".join(task.tags[:2])  # Show only first 2 tags
            if len(task.tags) > 2:
                tags_str += ", .."
            tags_str = tags_str[:17] + ".." if len(tags_str) > 17 else tags_str

            output_lines.append(f"| {task.id:<4} | {title:<18} | {status:<8} | {task.priority:<13} | {tags_str:<18} |")

        output_lines.append("+" + "-" * 6 + "+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 20 + "+")
        return "\n".join(output_lines)

    def exit_app(self, args: List[str]) -> str:
        """Exit the application"""
        return "exit"