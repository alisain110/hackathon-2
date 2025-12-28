# Intermediate Todo In-Memory CLI Application

An enhanced command-line todo application that stores tasks only in memory with advanced organization and retrieval features.

## Features

- Add tasks with title, description, priority, and tags
- View all tasks in a formatted table
- Update existing tasks
- Delete tasks permanently
- Mark tasks as complete/incomplete
- Search tasks by keyword
- Filter tasks by status, priority, or tag
- Sort tasks by alphabetical order, priority, or date
- Clean, user-friendly interface

## Requirements

- Python 3.13+

## Installation

No installation required. The application runs directly from source.

## Usage

1. Make sure you have Python 3.13+ installed
2. Run the application:
   ```bash
   python -m sre.cli.main
   ```

## Commands

- `add 'title' ['description'] [--priority <H/M/L>] [--tags <tag1,tag2>]` - Add a new task
- `view` - View all tasks in a formatted table
- `update ID [--title 'title'] [--desc 'description'] [--priority <H/M/L>]` - Update a task
- `delete ID` - Delete a task
- `complete ID` or `mark ID` - Toggle task completion
- `search <keyword>` - Search tasks by keyword in title or description
- `filter [--status <done/pending>] [--priority <H/M/L>] [--tag <name>]` - Filter tasks
- `sort <alpha|priority|date>` - Sort tasks by alphabetical, priority, or date
- `exit` - Exit the application
- `help` - Show help message

## Examples

```
> add "Buy groceries" "Milk, bread, eggs" --priority H --tags shopping,urgent
Task [1] added successfully: 'Buy groceries' (Priority: High) Tags: shopping, urgent

> view
+------+--------------------+----------+---------------+--------------------+
| ID   | Title              | Status   | Priority      | Tags               |
+------+--------------------+----------+---------------+--------------------+
| 1    | Buy groceries      | Pending  | High          | shopping, urgent   |
+------+--------------------+----------+---------------+--------------------+

> complete 1
Task [1] marked as completed.

> search "groceries"
Search results for 'groceries':
+------+--------------------+----------+---------------+--------------------+
| ID   | Title              | Status   | Priority      | Tags               |
+------+--------------------+----------+---------------+--------------------+
| 1    | Buy groceries      | Completed| High          | shopping, urgent   |
+------+--------------------+----------+---------------+--------------------+

> filter --status done --priority H
Filtered tasks (status=done, priority=H):
+------+--------------------+----------+---------------+--------------------+
| ID   | Title              | Status   | Priority      | Tags               |
+------+--------------------+----------+---------------+--------------------+
| 1    | Buy groceries      | Completed| High          | shopping, urgent   |
+------+--------------------+----------+---------------+--------------------+

> sort priority
Tasks sorted by priority:
+------+--------------------+----------+---------------+--------------------+
| ID   | Title              | Status   | Priority      | Tags               |
+------+--------------------+----------+---------------+--------------------+
| 1    | Buy groceries      | Completed| High          | shopping, urgent   |
+------+--------------------+----------+---------------+--------------------+

> exit
Goodbye!
```

## Architecture

The application follows a clean architecture with separation of concerns:

- **Models** (`sre/models/`): Task data model and in-memory storage
- **Services** (`sre/services/`): Business logic layer
- **CLI** (`sre/cli/`): Command-line interface and routing

## Memory-Only Storage

All tasks are stored only in memory and will be lost when the application exits. This ensures simplicity and prevents complexity from data management concerns.