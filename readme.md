Task Management Service

A simple, command-line task management system that allows multiple users to manage tasks, track completion, and generate productivity and category reports.

Features

1. Add Task: Assign tasks to self or others
2. Complete Task: Mark assigned tasks as completed
3. List Tasks: View all or filtered tasks (pending/completed) for a user
4. Productivity Report: View task completion stats per user
5. Category Summary: View total hours spent per task category

Project Structure
.
├── task_management_service.py       # Core singleton orchestrator
├── task_manager.py                  # Handles task creation, updates, and reports
├── user_manager.py                  # Manages user registration and retrieval
├── task.py                          # Task model class
├── user.py                          # User model class
├── enums.py                         # Enum for task statuses
├── task_management_service_demo.py  # Example demo run (TaskManagementServiceDemo)
└── README.md

Running the Program
1. Clone or download this repository.
2. Navigate into the project directory -> cd task-management-service
3. Run the demo script -> python3 task_management_service_demo.py
