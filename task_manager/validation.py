from datetime import datetime


def validate_task_title(title):
    # A title must not be empty
    if len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")
    return True


def validate_task_description(description):
    # A description must not be empty
    if len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")
    return True


def validate_due_date(due_date):
    # The date must look like YYYY-MM-DD, for example 2025-12-31
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in the format YYYY-MM-DD.")
    return True