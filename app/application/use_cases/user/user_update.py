from typing import Optional
from app.domain.repositories.user_repository import UserRepository
from app.domain.entities.user import User as DomainUser

class UserUpdateUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: int, name: str, email: str) -> Optional[DomainUser]:
        user = DomainUser(id=user_id, name=name, email=email)
        return self.user_repository.update(user)
