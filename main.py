from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    view_pending_tasks,
)

# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Task title: ")
            description = input("Task description: ")
            due_date = input("Due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)
        elif choice == "2":
            pending_tasks = view_pending_tasks()
            if pending_tasks:
                try:
                    task_number = int(input("Task number to complete: ").strip())
                except ValueError:
                    print("Enter a valid whole-number task number.")
                else:
                    mark_task_as_complete(task_number - 1)
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            print(f"Completion progress: {calculate_progress():.1f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
