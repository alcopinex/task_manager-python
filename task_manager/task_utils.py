from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list (each task is a dictionary)
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    # Check the input first. These raise a ValueError if something is wrong.
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
# index is the position in the list (the first task is 0)
def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        raise ValueError("Invalid task number.")

    tasks[index]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    found = False

    for index in range(len(tasks)):
        task = tasks[index]
        if task["completed"] == False:
            print(f"{index + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")
            found = True

    if found == False:
        print("No pending tasks.")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    done = 0
    for task in tasks:
        if task["completed"] == True:
            done = done + 1

    progress = (done / len(tasks)) * 100
    return progress