from app.domain.repositories.user_repository import UserRepository
from app.domain.entities.user import User as DomainUser

class UserCreateUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, name: str, email: str) -> DomainUser:
        # Verifica se o email já está em uso (lógica de negócio simples)
        existing_user = self.user_repository.find_by_email(email)
        if existing_user:
            return None  # Erro simples, retorno None para o router tratar

        # Cria o usuário
        new_user = self.user_repository.create(name=name, email=email)
        return new_user
