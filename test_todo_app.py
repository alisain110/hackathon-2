"""
Simple test script to verify the Todo CLI application functionality
"""
import sys
import os
# Add the sre directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'sre'))

from services.task_service import TaskService
from cli.commands import CommandHandler


def test_task_operations():
    """Test all task operations"""
    print("Testing Todo CLI Application functionality...")

    # Create a task service and command handler
    task_service = TaskService()
    command_handler = CommandHandler(task_service)

    # Test 1: Add a task
    print("\n1. Testing add_task command:")
    result = command_handler.add_task(["Buy groceries", "Milk, bread, eggs"])
    print(f"   Result: {result}")
    assert "Added task" in result

    # Test 2: Add another task without description
    print("\n2. Testing add_task command without description:")
    result = command_handler.add_task(["Complete project"])
    print(f"   Result: {result}")
    assert "Added task" in result

    # Test 3: View tasks
    print("\n3. Testing view_tasks command:")
    result = command_handler.view_tasks([])
    print(f"   Result:\n   {result}")
    assert "Buy groceries" in result
    assert "Complete project" in result

    # Test 4: Update a task
    print("\n4. Testing update_task command:")
    result = command_handler.update_task(["1", "Buy weekly groceries", "Milk, bread, eggs, cheese"])
    print(f"   Result: {result}")
    assert "Updated task 1" in result

    # Verify the update worked
    result = command_handler.view_tasks([])
    print(f"   After update:\n   {result}")
    assert "Buy weekly groceries" in result

    # Test 5: Complete a task
    print("\n5. Testing complete_task command:")
    result = command_handler.complete_task(["1"])
    print(f"   Result: {result}")
    assert "marked as completed" in result

    # Verify completion status
    result = command_handler.view_tasks([])
    print(f"   After completion:\n   {result}")
    assert "[X]" in result  # Check that the task is marked as complete

    # Test 6: Delete a task
    print("\n6. Testing delete_task command:")
    result = command_handler.delete_task(["2"])
    print(f"   Result: {result}")
    assert "Deleted task" in result

    # Verify deletion
    result = command_handler.view_tasks([])
    print(f"   After deletion:\n   {result}")
    assert "Complete project" not in result

    # Test 7: Error handling - invalid task ID
    print("\n7. Testing error handling for invalid task ID:")
    result = command_handler.delete_task(["999"])
    print(f"   Result: {result}")
    assert "not found" in result

    # Test 8: Error handling - empty title
    print("\n8. Testing error handling for empty title:")
    result = command_handler.add_task([""])
    print(f"   Result: {result}")
    assert "Error" in result

    print("\nSUCCESS: All tests passed! The Todo CLI application is working correctly.")


if __name__ == "__main__":
    test_task_operations()