"""
CLI interface for the todo application.
"""
from typing import Optional, List
from datetime import datetime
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
        self.current_sort = "created"  # Default sort order

    def start(self):
        """
        Starts the command-line interface loop.
        """
        print("Welcome to the Todo App!")
        # Show alerts on startup
        alerts = self.commands.show_alerts()
        if alerts:
            print(alerts)
        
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
            elif choice.startswith('priority '):
                self.handle_set_priority(choice)
            elif choice.startswith('tag '):
                self.handle_add_tags(choice)
            elif choice.startswith('search '):
                self.handle_search_tasks(choice)
            elif choice.startswith('filter '):
                self.handle_filter_tasks(choice)
            elif choice.startswith('sort '):
                self.handle_sort_tasks(choice)
            elif choice.startswith('due '):
                self.handle_set_due_date(choice)
            elif choice.startswith('recur '):
                self.handle_set_recurrence(choice)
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
        print("Commands: priority <id> <level>, tag <id> <tags>, search <keyword>")
        print("          filter status|priority|tag <value>, sort priority|alpha|reset")
        print("          due <id> [date], recur <id> [pattern]")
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
        Handles listing all tasks with due dates, recurrence, and indicators.
        """
        print("\n--- All Tasks ---")
        tasks = self.commands.list_tasks()

        # Apply current sort if applicable
        if self.current_sort != "created":
            tasks = self.commands.sort_tasks(tasks, self.current_sort)

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            # Format priority indicator
            priority_indicator = {"high": "[H]", "medium": "[M]", "low": "[L]"}
            priority_str = priority_indicator.get(task.priority, "[M]")

            # Format status indicator
            status = "✅" if task.completed else "⏳" if task.priority == "high" else "❌"

            # Format due date indicator
            due_indicator = ""
            if task.due_date:
                if task.is_overdue():
                    due_indicator = "[OVERDUE] "
                elif task.is_upcoming(24):
                    due_indicator = "[SOON] "
            
            # Format due date display
            due_str = task.due_date.strftime("%Y-%m-%d %H:%M") if task.due_date else "-"
            
            # Format recurrence display
            recur_str = task.recurrence.capitalize() if task.recurrence else "-"

            # Format tags
            tags_str = f"#{' #'.join(task.tags)}" if task.tags else ""

            # Format description preview (first 30 chars)
            desc_preview = task.description[:30] + "..." if len(task.description) > 30 else task.description

            print(f"{task.id} {priority_str} {status} {due_indicator}{task.title:<20} Due: {due_str} | Recur: {recur_str} {tags_str} {desc_preview}")
        
        # Show alerts after list
        alerts = self.commands.show_alerts()
        if alerts:
            print(alerts)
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

    def handle_set_priority(self, command: str):
        """
        Handles setting task priority.
        Command format: 'priority <id> <level>'
        """
        parts = command.split()
        if len(parts) != 3:
            print("Usage: priority <id> <level>")
            print("Level must be one of: high, medium, low")
            return

        try:
            task_id = int(parts[1])
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        priority_level = parts[2].lower()
        if priority_level not in ["high", "medium", "low"]:
            print("Error: Invalid priority level. Use high, medium, or low.")
            return

        try:
            task = self.commands.set_priority(task_id, priority_level)
            if task:
                print(f"Task {task_id} priority set to {priority_level}")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_add_tags(self, command: str):
        """
        Handles adding tags to a task.
        Command format: 'tag <id> <tag1>,<tag2>'
        """
        parts = command.split(maxsplit=2)
        if len(parts) != 3:
            print("Usage: tag <id> <tag1>,<tag2>")
            return

        try:
            task_id = int(parts[1])
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        tags_str = parts[2]
        tags_list = [tag.strip() for tag in tags_str.split(',') if tag.strip()]

        if not tags_list:
            print("Error: No tags provided.")
            return

        task = self.commands.add_tags(task_id, tags_list)
        if task:
            print(f"Tags {tags_list} added to task {task_id}")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def handle_search_tasks(self, command: str):
        """
        Handles searching tasks by keyword.
        Command format: 'search <keyword>'
        """
        parts = command.split(maxsplit=1)
        if len(parts) != 2:
            print("Usage: search <keyword>")
            return

        keyword = parts[1].strip()
        if not keyword:
            print("Error: No keyword provided.")
            return

        tasks = self.commands.search_tasks(keyword)
        if tasks:
            print(f"\nFound {len(tasks)} task(s) matching '{keyword}':")
            for task in tasks:
                # Format priority indicator
                priority_indicator = {"high": "[H]", "medium": "[M]", "low": "[L]"}
                priority_str = priority_indicator.get(task.priority, "[M]")
                
                # Format status indicator
                status = "✅" if task.completed else "⏳" if task.priority == "high" else "❌"
                
                # Format tags
                tags_str = f"#{' #'.join(task.tags)}" if task.tags else ""
                
                # Format description preview (first 30 chars)
                desc_preview = task.description[:30] + "..." if len(task.description) > 30 else task.description
                
                print(f"{task.id} {priority_str} {status} {task.title:<20} {tags_str} {desc_preview}")
        else:
            print(f"No tasks match search term '{keyword}'")

    def handle_filter_tasks(self, command: str):
        """
        Handles filtering tasks.
        Command format: 'filter status|priority|tag <value>'
        """
        parts = command.split(maxsplit=2)
        if len(parts) != 3:
            print("Usage: filter status|priority|tag <value>")
            return

        filter_type = parts[1].lower()
        filter_value = parts[2].lower()

        # Prepare filter parameters
        status = priority = tag = None
        
        if filter_type == "status":
            if filter_value in ["completed", "done", "finished"]:
                status = True
            elif filter_value in ["pending", "incomplete", "todo"]:
                status = False
            else:
                print("Error: Invalid status. Use completed or pending.")
                return
        elif filter_type == "priority":
            if filter_value in ["high", "medium", "low"]:
                priority = filter_value
            else:
                print("Error: Invalid priority. Use high, medium, or low.")
                return
        elif filter_type == "tag":
            tag = filter_value
        else:
            print("Error: Invalid filter type. Use status, priority, or tag.")
            return

        tasks = self.commands.filter_tasks(status=status, priority=priority, tag=tag)
        if tasks:
            print(f"\nShowing {len(tasks)} task(s) matching filter:")
            for task in tasks:
                # Format priority indicator
                priority_indicator = {"high": "[H]", "medium": "[M]", "low": "[L]"}
                priority_str = priority_indicator.get(task.priority, "[M]")
                
                # Format status indicator
                status = "✅" if task.completed else "⏳" if task.priority == "high" else "❌"
                
                # Format tags
                tags_str = f"#{' #'.join(task.tags)}" if task.tags else ""
                
                # Format description preview (first 30 chars)
                desc_preview = task.description[:30] + "..." if len(task.description) > 30 else task.description
                
                print(f"{task.id} {priority_str} {status} {task.title:<20} {tags_str} {desc_preview}")
        else:
            print("No tasks match filter")

    def handle_sort_tasks(self, command: str):
        """
        Handles sorting tasks.
        Command format: 'sort priority|alpha|reset'
        """
        parts = command.split()
        if len(parts) != 2:
            print("Usage: sort priority|alpha|reset")
            return

        sort_method = parts[1].lower()
        if sort_method not in ["priority", "alpha", "reset"]:
            print("Error: Invalid sort method. Use priority, alpha, or reset.")
            return

        if sort_method == "reset":
            self.current_sort = "created"
            print("Tasks reset to default sort order (by creation)")
        else:
            self.current_sort = sort_method
            print(f"Tasks sorted by {sort_method}")

    def handle_set_due_date(self, command: str):
        """
        Handles setting due date for a task.
        Command format: 'due <id> [date]' or 'due <id>' for interactive
        """
        parts = command.split()
        if len(parts) < 2:
            print("Usage: due <id> [YYYY-MM-DD] [HH:MM]")
            return

        try:
            task_id = int(parts[1])
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        # Check if date provided in command
        if len(parts) >= 3:
            # Direct mode: due <id> <date> [time]
            if len(parts) == 3:
                due_str = parts[2]
            else:
                due_str = f"{parts[2]} {parts[3]}"
        else:
            # Interactive mode
            due_str = input("Enter due date (YYYY-MM-DD [HH:MM]): ").strip()

        task, error = self.commands.set_due_date_command(task_id, due_str)
        if error:
            print(f"Error: {error}")
        else:
            due_display = task.due_date.strftime("%Y-%m-%d %H:%M")
            print(f"Task {task_id} due date set to {due_display}")

    def handle_set_recurrence(self, command: str):
        """
        Handles setting recurrence pattern for a task.
        Command format: 'recur <id> [pattern]' or 'recur <id>' for interactive
        """
        parts = command.split()
        if len(parts) < 2:
            print("Usage: recur <id> [daily|weekly|monthly|yearly]")
            return

        try:
            task_id = int(parts[1])
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        # Check if pattern provided in command
        if len(parts) >= 3:
            pattern = parts[2].lower()
        else:
            # Interactive mode
            pattern = input("Enter recurrence pattern (daily/weekly/monthly/yearly): ").strip().lower()

        task, error = self.commands.set_recurrence_command(task_id, pattern)
        if error:
            print(f"Error: {error}")
        else:
            print(f"Task {task_id} recurrence set to {pattern}")

    def handle_mark_task(self):
        """
        Handles marking a task as complete/incomplete with recurring support.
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

        updated_task, new_task, error = self.commands.toggle_complete_command(task_id)
        if error:
            print(f"Error: {error}")
            return
        
        if updated_task:
            status_str = "complete" if updated_task.completed else "incomplete"
            print(f"Task {task_id} marked as {status_str}.")
            
            # If recurring task was completed and new instance created
            if new_task:
                due_display = new_task.due_date.strftime("%Y-%m-%d %H:%M")
                print(f"New recurring task created: ID {new_task.id} \"{new_task.title}\" due {due_display}")
        else:
            print(f"Error: Failed to mark task {task_id}.")