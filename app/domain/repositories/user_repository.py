from typing import List, Optional
from app.domain.entities.user import User

class UserRepository:
    def create(self, name: str, email: str) -> User:
        raise NotImplementedError

    def get_by_id(self, user_id: int) -> Optional[User]:
        raise NotImplementedError

    def get_all(self, skip: int = 0, limit: int = 10) -> List[User]:
        raise NotImplementedError

    def find_by_email(self, email: str):
        raise NotImplementedError

