from sqlalchemy import Column, Integer, String
from app.domain.entities.user import User as DomainUser
from app.infrastructure.database.SQLAlchemy.database_init import Base  # Usando o Base criado no database_init.py

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)

    def to_domain(self) -> DomainUser:
        return DomainUser(id=self.id, name=self.name, email=self.email)

    @classmethod
    def from_domain(cls, user: DomainUser):
        return cls(id=user.id, name=user.name, email=user.email)
