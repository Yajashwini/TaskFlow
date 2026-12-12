class Task:
    def __init__(self, task_id, title, description, priority, status, due_date):
        self.id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.due_date = due_date

    def __str__(self):
        return f"{self.id} {self.title} {self.description} {self.priority.name} {self.status.name} {self.due_date}"
