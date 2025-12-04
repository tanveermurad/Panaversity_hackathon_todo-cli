from models.task import Task

class TaskService:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title: str, description: str):
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_tasks(self):
        return self.tasks

    def update_task(self, task_id: int, new_title: str, new_description: str):
        for t in self.tasks:
            if t.id == task_id:
                t.title = new_title
                t.description = new_description
                return True
        return False

    def delete_task(self, task_id: int):
        for t in self.tasks:
            if t.id == task_id:
                self.tasks.remove(t)
                return True
        return False

    def toggle_complete(self, task_id: int):
        for t in self.tasks:
            if t.id == task_id:
                t.completed = not t.completed
                return True
        return False
