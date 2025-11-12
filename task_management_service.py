import threading
from typing import List
from user_manager import UserManager
from task import Task
from user import User
from task_manager import TaskManager
from enums import TaskStatus

class TaskManagementService: 
    _instance = None
    _lock = threading.Lock()

    def __init__(self):
        if TaskManagementService._instance is not None:
            raise Exception("Car Rental System is Singleton")
        
        TaskManagementService._instance = self
        self.user_manager = UserManager()
        self.task_manager = TaskManager()

    @classmethod
    def get_instance(cls):
        with cls._lock:
            if cls._instance is None:
                cls()
            return cls._instance
        
    def add_user(self, user_name) -> User:
        self.user_manager.register_user(user_name)
        
    def process_tasks(self, task):
        arguments = task.strip().split()
        task_type = arguments[0]
        if task_type == "ADD_TASK":
            _, created_by, assigned_to, task_id, category, hours = arguments
            creator = self.user_manager.get_user(created_by)
            assignee = self.user_manager.get_user(assigned_to)
            if not creator or not assignee:
                print("User not found")
                return 
            self.task_manager.add_task(creator, assignee, task_id, category, hours)
        elif task_type == "SHOW_TASKS":
            _, user_name, task_status = arguments
            user = self.user_manager.get_user(user_name)
            if not user:
                print("User not found")
                return 
            if task_status not in ["ALL", TaskStatus.COMPLETED.value, TaskStatus.PENDING.value]:
                print("Invalid Task Status")
                return 
            self.task_manager.show_tasks(user, task_status)
        elif task_type == "COMPLETE_TASK":
            _, user_name, task_id = arguments
            user = self.user_manager.get_user(user_name)
            if not user:
                print("User not found")
                return 
            self.task_manager.complete_task(user, task_id)
        elif task_type == "CATEGORY_SUMMARY":
            self.task_manager.show_category_summary()
        elif task_type == "SHOW_PRODUCTIVITY":
            self.task_manager.show_productivity()


