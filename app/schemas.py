from datetime import date
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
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