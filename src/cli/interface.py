"""
CLI interface for the todo application.
"""
from typing import Optional
try:
    from ..commands.task_commands import TaskCommands
except ImportError:
    # For testing purposes when run from root
    import sys
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
    from src.commands.task_commands import TaskCommands


class TodoAppCLI:
    """
    Implements the command-line interface for the todo app.
    """
    
    def __init__(self):
        self.commands = TaskCommands()
    
    def start(self):
        """
        Starts the command-line interface loop.
        """
        print("Welcome to the Todo App!")
        while True:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip().lower()
            
            if choice == '1':
                self.handle_add_task()
            elif choice == '2':
                self.handle_list_tasks()
            elif choice == '3':
                self.handle_update_task()
            elif choice == '4':
                self.handle_delete_task()
            elif choice == '5':
                self.handle_mark_task()
            elif choice == '0' or choice == 'exit':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
    
    def display_menu(self):
        """
        Displays the main menu options.
        """
        print("\n" + "="*40)
        print("TODO APP MENU")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("0. Exit")
        print("="*40)
    
    def handle_add_task(self):
        """
        Handles adding a new task.
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()
        
        if not title:
            print("Error: Title cannot be empty.")
            return
        
        description = input("Enter task description (optional): ").strip()
        
        try:
            task = self.commands.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_list_tasks(self):
        """
        Handles listing all tasks.
        """
        print("\n--- All Tasks ---")
        tasks = self.commands.list_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"[{status}] ID: {task.id} | Title: {task.title}")
            if task.description:
                print(f"    Description: {task.description}")
            print()
    
    def handle_update_task(self):
        """
        Handles updating a task.
        """
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        # Check if task exists
        existing_task = self.commands.list_tasks()
        task_exists = any(task.id == task_id for task in existing_task)
        
        if not task_exists:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        title = input("Enter new title (leave blank to keep current): ").strip()
        description = input("Enter new description (leave blank to keep current): ").strip()
        
        # Prepare update parameters
        update_params = {}
        if title:
            update_params['title'] = title
        if description:
            update_params['description'] = description
        
        if not update_params:
            print("No changes provided.")
            return
        
        updated_task = self.commands.update_task(task_id, **update_params)
        if updated_task:
            print(f"Task {task_id} updated successfully.")
        else:
            print(f"Error: Failed to update task {task_id}.")
    
    def handle_delete_task(self):
        """
        Handles deleting a task.
        """
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        success = self.commands.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")
    
    def handle_mark_task(self):
        """
        Handles marking a task as complete/incomplete.
        """
        print("\n--- Mark Task ---")
        try:
            task_id = int(input("Enter task ID to mark: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        # Check if task exists
        existing_task = self.commands.list_tasks()
        task_exists = any(task.id == task_id for task in existing_task)
        
        if not task_exists:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        status_input = input("Mark as (c)omplete or (i)ncomplete? ").strip().lower()
        
        if status_input in ['c', 'complete']:
            completed = True
        elif status_input in ['i', 'incomplete']:
            completed = False
        else:
            print("Error: Invalid status. Please enter 'c' for complete or 'i' for incomplete.")
            return
        
        task = self.commands.mark_task_completed(task_id, completed)
        if task:
            status_str = "complete" if completed else "incomplete"
            print(f"Task {task_id} marked as {status_str}.")
        else:
            print(f"Error: Failed to mark task {task_id}.")