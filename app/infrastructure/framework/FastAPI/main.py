from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from app.infrastructure.database.SQLAlchemy.database_init import SessionLocal, check_database_connection
from app.infrastructure.framework.FastAPI.routers.api_router import ApiRouter
from typing import AsyncIterator

def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan_handler)
    
    db = SessionLocal()
    api_router = ApiRouter(db=db)
    app.include_router(api_router.get_router(), prefix="/api")
    
    return app

async def lifespan_handler(app: FastAPI) -> AsyncIterator[None]:
    print("Starting application...")
    check_database_connection()
    yield
    print("Shutting down application...")

app = create_app()

@app.get("/routes")
async def get_routes():
    openapi_schema = get_openapi(
        title="Your API",
        version="1.0.0",
        routes=app.routes,
    )
    return openapi_schema["paths"]
