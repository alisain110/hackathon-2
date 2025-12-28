# Intermediate Todo In-Memory CLI Application - Quickstart Guide

## Getting Started

This guide will help you quickly get up and running with the Enhanced Todo In-Memory CLI Application.

## Prerequisites

- Python 3.13 or higher

## Installation

No installation is required. The application runs directly from source.

## Running the Application

1. Clone or download the repository
2. Navigate to the project directory
3. Run the application:

```bash
python -m sre.cli.main
```

## Basic Usage

Once the application starts, you'll see:

```
Welcome to the Todo CLI Application!
Type 'help' for available commands or 'exit' to quit.

>
```

### Adding a Task

To add a task with a title and description:

```
> add "Buy groceries" "Milk, bread, eggs"
Task [1] added successfully: 'Buy groceries' (Priority: Medium)
```

You can also specify priority and tags:

```
> add "Important project" "Complete by Friday" --priority H --tags work,urgent
Task [2] added successfully: 'Important project' (Priority: High) Tags: work, urgent
```

### Viewing Tasks

To see all your tasks in a formatted table:

```
> view
+------+------------------+----------+---------------+------------------+
| ID   | Title            | Status   | Priority      | Tags             |
+------+------------------+----------+---------------+------------------+
| 1    | Buy groceries    | Pending  | Medium        |                  |
| 2    | Important project| Pending  | High          | work, urgent     |
+------+------------------+----------+---------------+------------------+
```

### Updating a Task

To update a task's title, description, or priority:

```
> update 1 --title "Buy weekly groceries" --priority L
Task [1] updated successfully: 'Buy weekly groceries'
```

### Completing a Task

To mark a task as completed:

```
> complete 1
Task [1] marked as completed.
```

Or use the alias `mark`:

```
> mark 1
Task [1] marked as incomplete.
```

### Deleting a Task

To delete a task permanently:

```
> delete 1
Task [1] deleted successfully.
```

### Advanced Features

#### Search Tasks
Search for tasks by keyword in title or description:

```
> search "groceries"
Search results for 'groceries':
+------+------------------+----------+---------------+------------------+
| ID   | Title            | Status   | Priority      | Tags             |
+------+------------------+----------+---------------+------------------+
| 1    | Buy groceries    | Pending  | Low           |                  |
+------+------------------+----------+---------------+------------------+
```

#### Filter Tasks
Filter tasks by status, priority, or tag:

```
> filter --status pending --priority H
Filtered tasks (status=pending, priority=H):
+------+------------------+----------+---------------+------------------+
| ID   | Title            | Status   | Priority      | Tags             |
+------+------------------+----------+---------------+------------------+
| 2    | Important project| Pending  | High          | work, urgent     |
+------+------------------+----------+---------------+------------------+
```

#### Sort Tasks
Sort tasks by alphabetical order, priority, or date:

```
> sort priority
Tasks sorted by priority:
+------+------------------+----------+---------------+------------------+
| ID   | Title            | Status   | Priority      | Tags             |
+------+------------------+----------+---------------+------------------+
| 2    | Important project| Pending  | High          | work, urgent     |
| 1    | Buy groceries    | Completed| Low           |                  |
+------+------------------+----------+---------------+------------------+
```

### Getting Help

To see all available commands:

```
> help

Available commands:
  add 'title' ['description'] [--priority <H/M/L>] [--tags <tag1,tag2>] - Add a new task
  view                         - View all tasks in a formatted table
  update ID [--title 'title'] [--desc 'description'] [--priority <H/M/L>] - Update a task
  delete ID                    - Delete a task
  complete ID                  - Toggle task completion
  mark ID                      - Toggle task completion (alias for complete)
  search <keyword>             - Search tasks by keyword in title or description
  filter [--status <done/pending>] [--priority <H/M/L>] [--tag <name>] - Filter tasks
  sort <alpha|priority|date>   - Sort tasks by alphabetical, priority, or date
  exit                         - Exit the application
  help                         - Show this help message
```

### Exiting the Application

To exit the application:

```
> exit
Goodbye!
```

## Important Notes

- All tasks are stored only in memory and will be lost when you exit the application
- Task IDs are auto-incremented and unique during the session
- The application handles invalid inputs gracefully with helpful error messages
- Priority values: H (High), M (Medium), L (Low)
- Use commas to separate multiple tags: --tags work,urgent,personal