from typing import Dict
from user import User

class UserManager:
    def __init__(self):
        self.users: Dict[str, User] = {}

    def register_user(self, name) -> User:
        user = User(user_name=name)
        self.users[name] = user
        return user
    
    def get_user(self, user_name) -> User:
        return self.users.get(user_name)