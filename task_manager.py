from task import Task
from user import User
from enums import TaskStatus
from typing import Dict

class TaskManager:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}

    def add_task(self, creator: User, assignee: User, task_id, category, hours):
        task = Task(creator, assignee, task_id, category, int(hours))
        self.tasks[task_id] = task
        assignee.add_task(task)

    def complete_task(self, user: User, task_id):
        task = self.tasks.get(task_id)
        if not task:
            print("Task Not found")
        if task.assignee != user:
            print("You do not have the permissio to modify the task")
            return
        if task.status == TaskStatus.COMPLETED:
            print("Task is already completed")
            return
        task.mark_completed()

    def show_tasks(self, user: User, filter_status):
        print(f"Tasks for {user.user_name}:")
        for task in user.get_tasks(filter_status):
            print(task)

    def show_productivity(self):
        print("Productivity Report:")
        print("name     | total | completed | %")
        print("---------|-------|-----------|-----")

        user_stats = {}

        for task in self.tasks.values():
            user_name = task.assignee.user_name
            if user_name not in user_stats:
                user_stats[user_name] = {"total": 0, "completed": 0}
            user_stats[user_name]["total"] += 1
            if task.status == TaskStatus.COMPLETED:
                user_stats[user_name]["completed"] += 1

        for user_name in user_stats.keys():
            total = user_stats[user_name]["total"]
            completed = user_stats[user_name]["completed"]
            percent = int((completed / total) * 100) if total > 0 else 0
            print(f"{user_name:<9}| {total:<6}| {completed:<10}| {percent}%")

    def show_category_summary(self):
        category_hours = {}
        for task in self.tasks.values():
            category_hours[task.category] = category_hours.get(task.category, 0) + task.hours
        print("Category Summary:")
        for cat, hrs in category_hours.items():
            print(f"{cat:<13}→ {hrs} hr{'s' if hrs > 1 else ''}")