from typing import Protocol, Optional
from app.domain.repositories.user_repository import UserRepository
from app.domain.entities.user import User as DomainUser

class UserGetByIdUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: int):
        user = self.user_repository.get_by_id(user_id)

        if not user:
            return None
        return user