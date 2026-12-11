from datetime import datetime

from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)


tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(error)
        return None

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return task


def mark_task_as_complete(index, tasks=tasks):
    if isinstance(index, bool) or not isinstance(index, int) or not 0 <= index < len(tasks):
        print("Invalid task number.")
        return False

    if tasks[index]["completed"]:
        print("Task is already complete.")
        return True

    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
        return pending_tasks

    print("Pending tasks:")
    for index, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(
                f"{index}. {task['title']} | {task['description']} "
                f"| Due: {task['due_date']}"
            )
    return pending_tasks


def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0

    completed_tasks = sum(task["completed"] for task in tasks)
    progress = completed_tasks / len(tasks) * 100
    return progress