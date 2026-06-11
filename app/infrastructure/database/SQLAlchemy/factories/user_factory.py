from sqlalchemy.orm import Session
from app.application.use_cases.user.user_create import UserCreateUseCase
from app.application.use_cases.user.user_get_all import UserGetAllUseCase
from app.application.use_cases.user.user_get_by_id import UserGetByIdUseCase
from app.application.use_cases.user.user_update import UserUpdateUseCase
from app.application.use_cases.user.user_delete import UserDeleteUseCase
from app.infrastructure.database.SQLAlchemy.repositories.user_repository import SQLAlchemyUserRepository

class UserFactory:
    def __init__(self, db: Session):
        self.db = db

    def initialize(self):
        # Inicializando o repositório com o banco de dados
        user_repository = SQLAlchemyUserRepository(self.db)

        # Inicializando os casos de uso
        user_create_use_case = UserCreateUseCase(user_repository)
        user_get_all_use_case = UserGetAllUseCase(user_repository)
        user_get_by_id_use_case = UserGetByIdUseCase(user_repository)
        user_update_use_case = UserUpdateUseCase(user_repository)
        user_delete_use_case = UserDeleteUseCase(user_repository)

        return {
            "create_user_use_case": user_create_use_case,
            "get_all_users_use_case": user_get_all_use_case,
            "get_user_by_id_use_case": user_get_by_id_use_case,
            "update_user_use_case": user_update_use_case,
            "delete_user_use_case": user_delete_use_case,
        }
