# TaskFlow

TaskFlow is a small command-line task manager written in Python. You can create tasks with a title, description, priority, status and due date, then view, update, delete, filter and sort them from a text menu.

> **Note:** Tasks are stored in memory only. They are lost when the program exits.

## Requirements

- Python 3.10 or newer (the code uses `match` statements)
- No third-party packages; only the standard library is used

## Getting Started

1. Clone or download the project and open a terminal in the project folder.
2. Run the program:

   ```bash
   python3 main.py
   ```

3. Pick an option from the menu and follow the prompts.

## Menu

```
1. Create Task
2. View Task
3. Update Task
4. Delete Task
5. View Task by ID
6. Filter Task
7. Sort Task
8. Exit
```

### Create Task

Asks for a title, a description (may be left empty), a priority, a status and a due date. Each prompt shows the valid choices, and invalid entries are asked again until they are correct.

### View Task

Lists all tasks, numbered in the order they were created.

### View Task by ID

Asks for a task ID and shows that task, or a message if no task has that ID.

### Update Task

Asks for a task ID, then shows the task and asks which field to change:

1. **Title**: enter the new title (cannot be empty).
2. **Description**: enter the new description (may be empty).
3. **Priority**: enter `LOW`, `MEDIUM` or `HIGH`.
4. **Status**: enter `PENDING`, `IN_PROGRESS` or `COMPLETED`.
5. **Due date**: enter a date in `dd-mm-yyyy` format.

### Delete Task

Asks for a task ID and removes that task. If no task has that ID, a message is shown and nothing is deleted.

### Filter Task

Choose how to filter, then enter the values when asked:

1. **Priority**: shows tasks with the priority you enter.
2. **Status**: shows tasks with the status you enter.
3. **Overdue tasks**: shows tasks whose due date is before today.
4. **Priority and Status**: shows tasks that match both the priority and the status you enter.

If nothing matches, the program prints "No filtered tasks".

### Sort Task

Choose how to sort:

1. **By priority**: lists tasks from HIGH to LOW.
2. **By due date**: lists upcoming tasks (not yet completed, due today or later) with the soonest due date first. Overdue and completed tasks are left out.

## Input Rules

| Field      | Accepted values                                                  |
|------------|------------------------------------------------------------------|
| Priority   | `LOW`, `MEDIUM`, `HIGH` (not case-sensitive)                     |
| Status     | `PENDING`, `IN_PROGRESS`, `COMPLETED` (not case-sensitive)       |
| Due date   | `dd-mm-yyyy`, for example `31-12-2026`                           |

For status, you can type `in_progress`, `in-progress` or `in progress`. Invalid input is shown with the valid choices, and the question is asked again.

## Example Session

```
Enter your choice (1-8): 1
Enter the task title: Pay electricity bill
Enter the task description: Due this month
Enter the task's priority (LOW, MEDIUM, HIGH): high
Enter the status of the task (PENDING, IN_PROGRESS, COMPLETED): pending
Enter due date for the task (dd-mm-yyyy): 31-12-2026
Task created successfully for task Id : 1000

Enter your choice (1-8): 2
------Tasks------
Task 1: 1000 Pay electricity bill Due this month HIGH PENDING 2026-12-31
```

## Project Structure

| File              | Purpose                                                                   |
|-------------------|---------------------------------------------------------------------------|
| `main.py`         | Entry point. Shows the menu and calls the task manager.                   |
| `task_manager.py` | `TaskManager` class: create, view, update, delete, filter and sort tasks. |
| `inputs.py`       | Prompt helpers that check input and ask again when it is invalid.         |
| `task.py`         | `Task` class holding a task's fields and its readable `__str__`.          |
| `priority.py`     | `TaskPriority` enum (`LOW`, `MEDIUM`, `HIGH`).                            |
| `status.py`       | `TaskStatus` enum (`PENDING`, `IN_PROGRESS`, `COMPLETED`).                |

## Known Limitations

- Tasks are not saved to disk.
- There are no automated tests yet.

## Roadmap

- Save tasks to a file so they persist between runs
- Add automated tests
