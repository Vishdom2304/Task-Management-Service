from task_management_service import TaskManagementService
from enums import TaskStatus

class TaskManagementServiceDemo:
    @staticmethod
    def run():

        task_management_service = TaskManagementService.get_instance()
        task_management_service.add_user("Alice")
        task_management_service.add_user("Bob")
        task_management_service.add_user("Charlie")

        task_list = [
            "ADD_TASK Alice Bob FixLoginIssue BugFix 3",
            "ADD_TASK Bob Charlie WriteDocs Documentation 2",
            "ADD_TASK Alice Bob AddSignupFeature Feature 5",
            "ADD_TASK Charlie Bob UpdateReadme Documentation 1",
            "COMPLETE_TASK Bob FixLoginIssue",
            "COMPLETE_TASK Bob AddSignupFeature",
            "SHOW_TASKS Bob ALL",
            "SHOW_PRODUCTIVITY",
            "CATEGORY_SUMMARY"
        ]

        for task in task_list:
            task_management_service.process_tasks(task)

if __name__ == "__main__":
    print("Starting Task Management Service")
    TaskManagementServiceDemo.run()