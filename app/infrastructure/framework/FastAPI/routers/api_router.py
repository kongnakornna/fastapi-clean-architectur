from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.infrastructure.database.SQLAlchemy.factories.user_factory import UserFactory
from app.infrastructure.framework.FastAPI.routers.user_router import get_user_router
from app.infrastructure.framework.FastAPI.dependencies import get_db

class ApiRouter:
    def __init__(self, db: Session):
        self.db = db
        self.usuario_factory = UserFactory(self.db).initialize()

    def get_router(self) -> APIRouter:
        api_router = APIRouter()
        
        api_router.include_router(get_user_router(self.usuario_factory), prefix="/user", tags=["User"])

        return api_router
