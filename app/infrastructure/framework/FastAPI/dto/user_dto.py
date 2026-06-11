from pydantic import BaseModel, EmailStr

class CreateUserDto(BaseModel):
    name: str
    email: EmailStr

class UserDto(BaseModel):
    id: int
    name: str
    # email: EmailStr

    class Config:
        orm_mode = True