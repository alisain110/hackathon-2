"""
Main CLI application for the Todo In-Memory CLI Application
Implements the interactive command loop and routing
"""
import sys
from typing import List
from sre.services.task_service import TaskService
from sre.cli.commands import CommandHandler


class TodoCLI:
    """Main CLI application class"""

    def __init__(self):
        self.task_service = TaskService()
        self.command_handler = CommandHandler(self.task_service)
        self.running = True

    def parse_command(self, user_input: str) -> tuple:
        """Parse user input into command and arguments"""
        parts = user_input.strip().split(' ', 1)
        command = parts[0].lower()

        # Extract arguments, handling quoted strings
        args = []
        if len(parts) > 1:
            # Simple argument parsing that handles quoted strings
            remaining = parts[1]
            in_quotes = False
            current_arg = ""
            i = 0
            while i < len(remaining):
                char = remaining[i]
                if char == '"' or char == "'":
                    if in_quotes and remaining[i-1] != '\\':  # End quote
                        in_quotes = False
                    elif not in_quotes and (i == 0 or remaining[i-1] != '\\'):  # Start quote
                        in_quotes = True
                    else:
                        current_arg += char
                elif char == ' ' and not in_quotes:
                    if current_arg:
                        args.append(current_arg)
                        current_arg = ""
                else:
                    current_arg += char
                i += 1

            if current_arg:  # Add the last argument
                args.append(current_arg)

        return command, args

    def execute_command(self, command: str, args: List[str]) -> str:
        """Execute the given command with arguments"""
        try:
            if command == 'add':
                return self.command_handler.add_task(args)
            elif command == 'view':
                return self.command_handler.view_tasks(args)
            elif command == 'update':
                return self.command_handler.update_task(args)
            elif command == 'delete':
                return self.command_handler.delete_task(args)
            elif command == 'complete' or command == 'mark':
                return self.command_handler.complete_task(args)
            elif command == 'search':
                return self.command_handler.search_tasks(args)
            elif command == 'filter':
                return self.command_handler.filter_tasks(args)
            elif command == 'sort':
                return self.command_handler.sort_tasks(args)
            elif command == 'exit':
                self.command_handler.exit_app(args)
                self.running = False
                return "Goodbye!"
            elif command == 'help':
                return self.show_help()
            else:
                return f"Unknown command: {command}. Type 'help' for available commands."
        except Exception as e:
            return f"An error occurred: {str(e)}"

    def show_help(self) -> str:
        """Show help information"""
        help_text = """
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

Examples:
  add "Buy groceries" "Milk, bread, eggs" --priority H --tags shopping,urgent
  view
  update 1 --title "Buy weekly groceries" --priority M
  delete 1
  complete 1
  search "groceries"
  filter --status pending --priority H
  sort priority
"""
        return help_text.strip()

    def run(self):
        """Run the interactive command loop"""
        print("Welcome to the Todo CLI Application!")
        print("Type 'help' for available commands or 'exit' to quit.")

        while self.running:
            try:
                user_input = input("\n> ").strip()

                if not user_input:
                    continue

                command, args = self.parse_command(user_input)
                result = self.execute_command(command, args)

                if result == "exit":
                    self.running = False
                    print("Goodbye!")
                else:
                    print(result)

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break


def main():
    """Main entry point"""
    app = TodoCLI()
    app.run()


if __name__ == "__main__":
    main()