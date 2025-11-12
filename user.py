class User:
    def __init__(self, user_name):
        self.user_name = user_name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def get_tasks(self, status_filter="ALL"):
        if status_filter == "ALL":
            return self.tasks
        return [t for t in self.tasks if t.status == status_filter]

    def task_stats(self):
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t.t.status == "COMPLETED"])
        percent = int((completed / total) * 100) if total else 0
        return total, completed, percent