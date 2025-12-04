"""Todo App CLI interface."""

from services.task_service import TaskService


class TodoApp:
    """Main application class for the Todo CLI."""

    def __init__(self):
        self.service = TaskService()

    def show_menu(self):
        """Display the main menu."""
        print("\n=== TODO APP ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete / Incomplete")
        print("0. Exit")

    def add_task(self):
        """Handle adding a new task."""
        title = input("Enter title: ")
        description = input("Enter description: ")
        self.service.add_task(title, description)
        print("Task added successfully!")

    def view_tasks(self):
        """Display all tasks."""
        tasks = self.service.get_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(task)

    def update_task(self):
        """Handle updating an existing task."""
        try:
            task_id = int(input("Enter task ID: "))
            title = input("New title: ")
            description = input("New description: ")
            if self.service.update_task(task_id, title, description):
                print("Task updated!")
            else:
                print("Task not found.")
        except ValueError:
            print("Invalid task ID. Please enter a number.")

    def delete_task(self):
        """Handle deleting a task."""
        try:
            task_id = int(input("Enter task ID: "))
            if self.service.delete_task(task_id):
                print("Task deleted!")
            else:
                print("Task not found.")
        except ValueError:
            print("Invalid task ID. Please enter a number.")

    def toggle_complete(self):
        """Handle marking a task as complete or incomplete."""
        try:
            task_id = int(input("Enter task ID: "))
            if self.service.toggle_complete(task_id):
                print("Status updated!")
            else:
                print("Task not found.")
        except ValueError:
            print("Invalid task ID. Please enter a number.")

    def run(self):
        """Main application loop."""
        while True:
            self.show_menu()
            choice = input("Choose: ")

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_complete()
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option")
