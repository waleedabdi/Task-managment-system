from datetime import datetime
import re


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Task title must be a non-empty string.")
    if len(title) == 0:
        raise ValueError("Task title must be a non-empty string.")
    if len(title.strip()) == 0:
        raise ValueError("Task title must be a non-empty string.")
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Task description must be a non-empty string.")
    if len(description) == 0:
        raise ValueError("Task description must be a non-empty string.")
    if len(description.strip()) == 0:
        raise ValueError("Task description must be a non-empty string.")
    return True


def validate_due_date(due_date):
    error_message = "Due date must be a valid date in YYYY-MM-DD format."
    if not isinstance(due_date, str):
        raise ValueError(error_message)

    due_date = due_date.strip()
    if len(due_date) != 10 or re.fullmatch(r"\d{4}-\d{2}-\d{2}", due_date) is None:
        raise ValueError(error_message)

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError as error:
        raise ValueError(error_message) from error
    return True