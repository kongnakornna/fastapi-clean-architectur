from fastapi import APIRouter, HTTPException
from app.infrastructure.framework.FastAPI.dto.user_dto import CreateUserDto, UserDto

def get_user_router(usuario_factory) -> APIRouter:
    router = APIRouter()

    # Extraindo os casos de uso do factory
    user_create_use_case = usuario_factory["create_user_use_case"]
    user_get_all_use_case = usuario_factory["get_all_users_use_case"]
    user_get_by_id_use_case = usuario_factory["get_user_by_id_use_case"]
    user_update_use_case = usuario_factory["update_user_use_case"]
    user_delete_use_case = usuario_factory["delete_user_use_case"]

    @router.get("/test")
    def test_route():
        return {"message": "Test route is working"}
    
    @router.post("/", response_model=UserDto)
    def create_user(user: CreateUserDto):
        created_user = user_create_use_case.execute(name=user.name, email=user.email)
        
        if not created_user:
            raise HTTPException(status_code=400, detail="Email already in use")
        
        return UserDto.from_orm(created_user)

    
    @router.get("/{user_id}", response_model=UserDto)
    def get_user(user_id: int):
        user = user_get_by_id_use_case.execute(user_id=user_id)
    
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
    
        return UserDto.from_orm(user)

    
    @router.get("/", response_model=list[UserDto])
    def list_users(skip: int = 0, limit: int = 10):
        users = user_get_all_use_case.execute(skip=skip, limit=limit)
        return [UserDto.from_orm(user) for user in users]

    @router.put("/{user_id}", response_model=UserDto)
    def update_user(user_id: int, user: CreateUserDto):
        return user_update_use_case.execute(user_id=user_id, name=user.name, email=user.email)

    
    @router.delete("/{user_id}")
    def delete_user(user_id: int):
        user_delete_use_case.execute(user_id=user_id)
        return {"message": "User deleted"}

    
    return router
