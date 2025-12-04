class Task:
    def __init__(self, task_id: int, title: str, description: str):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = False

    def __str__(self):
        status = "Done" if self.completed else "TODO"
        return f"[{status}] {self.id}. {self.title} - {self.description}"
