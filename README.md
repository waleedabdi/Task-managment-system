# Task Management System

A command-line task manager using `main.py` and the `task_manager` package.
Task operations are in `task_manager/task_utils.py`, input validation is in
`task_manager/validation.py`, and tasks are stored in memory as a list of
dictionaries while the program is running.

## Run

From the project directory, start the interactive menu with:

```bash
python3 main.py
```

The menu lets you add tasks with a title, description, and due date; mark tasks
complete; view pending tasks; and view completion progress. Due dates use
`YYYY-MM-DD`. Tasks are kept for the duration of the program.

## Test

Run the unit tests with:

```bash
python3 -m unittest discover -s tests
```