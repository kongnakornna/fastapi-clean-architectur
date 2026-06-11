# DTO para criação de um novo usuário
class CreateUserDto:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email


# DTO para exibir um usuário
class UserDto:
    def __init__(self, id: int, name: str, email: str):
        self.id = id
        self.name = name
        self.email = email
