from app.domain.repositories.user_repository import UserRepository

class UserDeleteUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: int) -> None:
        self.user_repository.delete(user_id)
