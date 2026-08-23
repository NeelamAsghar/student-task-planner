from datetime import date
from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    deadline: date | None = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    deadline: date | None
    status: str

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str