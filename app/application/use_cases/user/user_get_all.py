from typing import List
import logging
from app.domain.repositories.user_repository import UserRepository
from app.domain.entities.user import User as DomainUser

# Obter o logger configurado
logger = logging.getLogger(__name__)

class UserGetAllUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, skip: int = 0, limit: int = 10) -> List[DomainUser]:
        logger.info(f"Users retriesdfsfadddddddddddfadfgasgdasss")

        users = self.user_repository.get_all(skip=skip, limit=limit)
        logger.info(f"Users retrieved: {users}")
        return users
