from datetime import date

from inputs import ask_date, ask_enum, ask_int, ask_text
from priority import TaskPriority
from status import TaskStatus
from task import Task


class TaskManager:
    def __init__(self):
        self.tasks = []
        self._next_id = 1000

    # ----- helpers -----

    def _find_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def _print_list(self, heading, tasks, empty_message):
        print("-------------------")
        print(heading)
        if not tasks:
            print(empty_message)
            return
        for task in tasks:
            print(task)

    # ----- CRUD -----

    def create_task(self):
        title = ask_text("Enter the task title: ")
        description = ask_text("Enter the task description: ", allow_empty=True)
        priority = ask_enum("Enter the task's priority", TaskPriority)
        status = ask_enum("Enter the status of the task", TaskStatus)
        due_date = ask_date("Enter due date for the task")

        task = Task(self._next_id, title, description, priority, status, due_date)
        self._next_id += 1
        self.tasks.append(task)

        print("Task created successfully for task Id :", task.id)

    def view_tasks(self):
        print("------Tasks------")
        if not self.tasks:
            print("No tasks yet.")
            return
        for number, task in enumerate(self.tasks, start=1):
            print(f"Task {number}: {task}")

    def view_task_by_id(self):
        task_id = ask_int("Enter task id to view the task: ")
        task = self._find_task(task_id)
        if task is None:
            print("No task found with that id.")
        else:
            print(task)

    def update_task(self):
        task_id = ask_int("Enter the task id to be updated: ")
        task = self._find_task(task_id)
        if task is None:
            print("Cannot update: no task found with that id.")
            return

        print(task)
        print("What would you like to update?")
        print("1. Title")
        print("2. Description")
        print("3. Priority")
        print("4. Status")
        print("5. Due date")

        choice = ask_int("Choose an option (1-5): ", 1, 5)
        match choice:
            case 1:
                task.title = ask_text("Enter new title: ")
            case 2:
                task.description = ask_text("Enter new description: ", allow_empty=True)
            case 3:
                task.priority = ask_enum("Enter new priority", TaskPriority)
            case 4:
                task.status = ask_enum("Enter new status", TaskStatus)
            case 5:
                task.due_date = ask_date("Enter new due date")

        print("Task updated for id :", task.id)

    def delete_task(self):
        task_id = ask_int("Enter the id of the task to be deleted: ")
        task = self._find_task(task_id)
        if task is None:
            print("Cannot delete: no task found with that id.")
            return
        self.tasks.remove(task)
        print("Task with id", task_id, "is deleted!")

    # ----- filter and sort -----

    def filter_task(self):
        print("How would you like to filter?")
        print("1. Priority")
        print("2. Status")
        print("3. Overdue tasks")
        print("4. Priority and Status")

        choice = ask_int("Enter how you want to filter tasks (1-4): ", 1, 4)
        today = date.today()

        match choice:
            case 1:
                priority = ask_enum("Enter your priority to filter", TaskPriority)
                matches = [t for t in self.tasks if t.priority is priority]
                heading = f"Tasks filtered by priority {priority.name}"
            case 2:
                status = ask_enum("Enter your status to filter", TaskStatus)
                matches = [t for t in self.tasks if t.status is status]
                heading = f"Tasks filtered by status {status.name}"
            case 3:
                matches = [t for t in self.tasks if t.due_date < today]
                heading = "Tasks filtered as overdue"
            case 4:
                status = ask_enum("Enter your status to filter", TaskStatus)
                priority = ask_enum("Enter your priority to filter", TaskPriority)
                matches = [t for t in self.tasks if t.status is status and t.priority is priority]
                heading = f"Tasks filtered by status {status.name} and priority {priority.name}"

        self._print_list(heading, matches, "No filtered tasks")

    def sort_task(self):
        print("How would you like to sort?")
        print("1. By priority (HIGH first)")
        print("2. By due date (upcoming first)")

        choice = ask_int("Enter your choice (1-2): ", 1, 2)

        match choice:
            case 1:
                # TaskPriority values increase with urgency, so reverse=True puts HIGH first.
                result = sorted(self.tasks, key=lambda t: t.priority.value, reverse=True)
                heading = "List is sorted by priority"
                empty_message = "No tasks to show"
            case 2:
                today = date.today()
                upcoming = [t for t in self.tasks
                            if t.due_date >= today and t.status is not TaskStatus.COMPLETED]
                result = sorted(upcoming, key=lambda t: t.due_date)
                heading = "List is sorted by due date (upcoming tasks, soonest first)"
                empty_message = "No upcoming tasks to show"

        self._print_list(heading, result, empty_message)
