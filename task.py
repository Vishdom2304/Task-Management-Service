from enums import TaskStatus

class Task:
    def __init__(self, created_by, assigned_to, task_id, category, hours):
        self.creator = created_by
        self.assignee = assigned_to
        self.task_id = task_id
        self.category = category
        self.hours = hours
        self.status = TaskStatus.PENDING

    def mark_completed(self):
        self.status = TaskStatus.COMPLETED

    def __repr__(self):
        status = "[✓]" if self.status == TaskStatus.COMPLETED else "[ ]"
        return f"{status} {self.task_id} ({self.category} - {self.hours} hr{'s' if self.hours > 1 else ''})"

