from typing import List, Optional
from sqlalchemy.orm import Session
from app.infrastructure.database.SQLAlchemy.models.user import User as SQLAlchemyUser
from app.domain.repositories.user_repository import UserRepository
from app.domain.entities.user import User as DomainUser

class SQLAlchemyUserRepository(UserRepository):
    def __init__(self, db: Session):
        self.db = db

    def create(self, name: str, email: str) -> DomainUser:
        db_user = SQLAlchemyUser(name=name, email=email)
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user.to_domain()

    def get_by_id(self, id: int) -> Optional[DomainUser]:
        db_user = self.db.query(SQLAlchemyUser).filter(SQLAlchemyUser.id == id).first()
        return db_user.to_domain() if db_user else None
    
    def find_by_email(self, email: str):
        return self.db.query(SQLAlchemyUser).filter(SQLAlchemyUser.email == email).first()

    def get_all(self, skip: int = 0, limit: int = 10) -> List[DomainUser]:
        db_users = self.session.query(SQLAlchemyUser).offset(skip).limit(limit).all()
        return [user.to_domain() for user in db_users]

    def update(self, user: DomainUser) -> Optional[DomainUser]:
        db_user = self.session.query(SQLAlchemyUser).filter(SQLAlchemyUser.id == user.id).first()
        if db_user:
            db_user.name = user.name
            db_user.email = user.email
            self.db.commit()
            self.db.refresh(db_user)
        return db_user.to_domain() if db_user else None

    def delete(self, user_id: int) -> None:
        db_user = self.db.query(SQLAlchemyUser).filter(SQLAlchemyUser.id == user_id).first()
        if db_user:
            self.db.delete(db_user)
            self.db.commit()
