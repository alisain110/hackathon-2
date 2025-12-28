"""
Test script to verify the Intermediate Todo CLI application functionality
"""
import sys
import os
# Add the sre directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'sre'))

from services.task_service import TaskService
from cli.commands import CommandHandler


def test_basic_operations():
    """Test basic operations with enhanced features"""
    print("Testing Intermediate Todo CLI Application functionality...")

    # Create a task service and command handler
    task_service = TaskService()
    command_handler = CommandHandler(task_service)

    # Test 1: Add a task with priority and tags
    print("\n1. Testing add_task command with priority and tags:")
    result = command_handler.add_task(["Buy groceries", "Milk, bread, eggs", "--priority", "H", "--tags", "shopping,urgent"])
    print(f"   Result: {result}")
    assert "Task [1] added successfully" in result
    assert "Priority: High" in result
    assert "shopping, urgent" in result

    # Test 2: Add another task with different priority
    print("\n2. Testing add_task command with different priority:")
    result = command_handler.add_task(["Complete project", "--priority", "M", "--tags", "work"])
    print(f"   Result: {result}")
    assert "Task [2] added successfully" in result
    assert "Priority: Medium" in result

    # Test 3: Add a task with low priority
    print("\n3. Testing add_task command with low priority:")
    result = command_handler.add_task(["Schedule meeting", "--priority", "L", "--tags", "work,meeting"])
    print(f"   Result: {result}")
    assert "Task [3] added successfully" in result
    assert "Priority: Low" in result

    # Test 4: View tasks (should show formatted table)
    print("\n4. Testing view_tasks command:")
    result = command_handler.view_tasks([])
    print(f"   Result:\n   {result}")
    assert "ID" in result
    assert "Title" in result
    assert "Status" in result
    assert "Priority" in result

    # Test 5: Update a task
    print("\n5. Testing update_task command:")
    result = command_handler.update_task(["1", "--title", "Buy weekly groceries", "--priority", "M"])
    print(f"   Result: {result}")
    assert "Task [1] updated successfully" in result

    # Test 6: Complete a task
    print("\n6. Testing complete_task command:")
    result = command_handler.complete_task(["1"])
    print(f"   Result: {result}")
    assert "marked as completed" in result

    # Test 7: Search tasks
    print("\n7. Testing search_tasks command:")
    result = command_handler.search_tasks(["groceries"])
    print(f"   Result:\n   {result}")
    assert "Search results for 'groceries'" in result

    # Test 8: Filter tasks by status
    print("\n8. Testing filter_tasks command by status:")
    result = command_handler.filter_tasks(["--status", "done"])
    print(f"   Result:\n   {result}")
    assert "Filtered tasks (status=done)" in result

    # Test 9: Filter tasks by priority
    print("\n9. Testing filter_tasks command by priority:")
    result = command_handler.filter_tasks(["--priority", "M"])
    print(f"   Result:\n   {result}")
    assert "Filtered tasks (priority=M)" in result

    # Test 10: Sort tasks by priority
    print("\n10. Testing sort_tasks command by priority:")
    result = command_handler.sort_tasks(["priority"])
    print(f"   Result:\n   {result}")
    assert "Tasks sorted by priority" in result

    # Test 11: Sort tasks alphabetically
    print("\n11. Testing sort_tasks command by alpha:")
    result = command_handler.sort_tasks(["alpha"])
    print(f"   Result:\n   {result}")
    assert "Tasks sorted by alpha" in result

    # Test 12: Error handling - invalid priority
    print("\n12. Testing error handling for invalid priority:")
    result = command_handler.add_task(["Test task", "--priority", "X"])
    print(f"   Result: {result}")
    assert "Error" in result

    # Test 13: Error handling - invalid task ID
    print("\n13. Testing error handling for invalid task ID:")
    result = command_handler.delete_task(["999"])
    print(f"   Result: {result}")
    assert "not found" in result

    print("\nSUCCESS: All tests passed! The Intermediate Todo CLI application is working correctly.")


if __name__ == "__main__":
    test_basic_operations()