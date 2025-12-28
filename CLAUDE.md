# Todo In-Memory CLI Application - Claude Code Instructions

This file contains specific instructions for Claude Code when working on the Todo In-Memory CLI Application.

## Project Overview

The Todo In-Memory CLI Application is a command-line tool that allows users to manage tasks during runtime only. All tasks exist only in memory and are lost when the application terminates.

## Key Constraints

- **Memory-only storage**: No persistence to files, databases, or external storage
- **Python 3.13+**: Use only standard library features
- **CLI-first interface**: All interaction through command-line
- **Five core features**: Add, View, Update, Delete, Complete tasks
- **No manual coding**: All changes must be made by Claude Code following Spec-Kit Plus

## Architecture

The application follows a clean architecture:

- **Models** (`sre/models/`): Task entity and in-memory storage
- **Services** (`sre/services/`): Business logic
- **CLI** (`sre/cli/`): Command interface and routing

## Development Workflow

All changes must follow the Spec-Kit Plus workflow:
1. Update specification if needed
2. Update plan if needed
3. Update tasks if needed
4. Implement according to tasks
5. Validate against constitution

## Prohibited Actions

- Adding persistence mechanisms
- Adding extra features beyond the five core commands
- Manual code editing outside of Claude Code
- Refactoring without specification updates