"""
Simple test script to validate the complete workflow of the Todo App.
"""
import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.models.task import Task
from src.storage.in_memory_repo import InMemoryTaskRepository
from src.commands.task_commands import TaskCommands


def test_complete_workflow():
    """
    Test the complete workflow: add, view, update, delete, mark
    """
    print("Testing complete workflow...")
    
    # Initialize commands
    commands = TaskCommands()
    
    # Test 1: Add tasks
    print("\n1. Testing ADD functionality:")
    task1 = commands.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: ID={task1.id}, Title='{task1.title}', Completed={task1.completed}")
    
    task2 = commands.add_task("Walk the dog", "Don't forget the leash")
    print(f"   Added task: ID={task2.id}, Title='{task2.title}', Completed={task2.completed}")
    
    # Test 2: View tasks
    print("\n2. Testing VIEW functionality:")
    all_tasks = commands.list_tasks()
    for task in all_tasks:
        status = "X" if task.completed else "O"
        print(f"   [{status}] ID: {task.id} | Title: {task.title}")
        if task.description:
            print(f"       Description: {task.description}")
    
    # Test 3: Update task
    print("\n3. Testing UPDATE functionality:")
    updated_task = commands.update_task(task1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, chicken")
    if updated_task:
        print(f"   Updated task: ID={updated_task.id}, Title='{updated_task.title}'")
    
    # Test 4: Mark task as complete
    print("\n4. Testing MARK COMPLETE functionality:")
    marked_task = commands.mark_task_completed(task1.id, True)
    if marked_task:
        print(f"   Marked task as complete: ID={marked_task.id}, Completed={marked_task.completed}")
    
    # Test 5: View tasks again to see changes
    print("\n5. Testing VIEW functionality after updates:")
    all_tasks = commands.list_tasks()
    for task in all_tasks:
        status = "X" if task.completed else "O"
        print(f"   [{status}] ID: {task.id} | Title: {task.title}")
    
    # Test 6: Delete task
    print("\n6. Testing DELETE functionality:")
    delete_success = commands.delete_task(task2.id)
    print(f"   Deleted task ID {task2.id}: {delete_success}")
    
    # Test 7: View tasks after deletion
    print("\n7. Testing VIEW functionality after deletion:")
    all_tasks = commands.list_tasks()
    if all_tasks:
        for task in all_tasks:
            status = "X" if task.completed else "O"
            print(f"   [{status}] ID: {task.id} | Title: {task.title}")
    else:
        print("   No tasks remaining")
    
    print("\n+ All workflow tests completed successfully!")


if __name__ == "__main__":
    test_complete_workflow()