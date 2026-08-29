from fastapi import FastAPI, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from .database import engine, Base, get_db
from .models import Task, User
from .schemas import (
    TaskCreate,
    TaskResponse,
    UserCreate,
    UserResponse,
    Token,
)
from .auth import (
    get_current_user,
    hash_password,
    verify_password,
    create_access_token,
)


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Task & Study Planner")


# -------------------------
# Status Schema
# -------------------------

class StatusUpdate(BaseModel):
    status: str


# -------------------------
# Home
# -------------------------

@app.get("/")
def home():
    return {"message": "Student Task & Study Planner API is running"}


# -------------------------
# User Registration
# -------------------------

@app.post("/register", response_model=UserResponse)
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = (
        db.query(User)
        .filter(User.username == user.username)
        .first()
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    hashed_password = hash_password(user.password)

    new_user = User(
        username=user.username,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# -------------------------
# User Login
# -------------------------

@app.post("/login", response_model=Token)
def login(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = (
        db.query(User)
        .filter(User.username == user.username)
        .first()
    )

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    if not verify_password(
        user.password,
        existing_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        data={"sub": str(existing_user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# -------------------------
# Create Task - Protected
# -------------------------

@app.post("/tasks", response_model=TaskResponse)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_task = Task(
        title=task.title,
        description=task.description,
        deadline=task.deadline
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# -------------------------
# Get Tasks - Protected
# Pagination + Search + Filter
# -------------------------

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    status: str | None = None,
    search: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Task)

    if status is not None:
        if status not in ["pending", "completed"]:
            raise HTTPException(
                status_code=400,
                detail="Status must be pending or completed"
            )

        query = query.filter(Task.status == status)

    if search is not None:
        query = query.filter(
            Task.title.ilike(f"%{search}%")
        )

    return (
        query
        .order_by(Task.deadline.asc())
        .offset(skip)
        .limit(limit)
        .all()
    )


# -------------------------
# Get Single Task - Protected
# -------------------------

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# -------------------------
# Update Task - Protected
# -------------------------

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.title = task_data.title
    task.description = task_data.description
    task.deadline = task_data.deadline

    db.commit()
    db.refresh(task)

    return task


# -------------------------
# Update Task Status - Protected
# -------------------------

@app.patch("/tasks/{task_id}/status", response_model=TaskResponse)
def update_task_status(
    task_id: int,
    status_data: StatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    if status_data.status not in ["pending", "completed"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be pending or completed"
        )

    task.status = status_data.status

    db.commit()
    db.refresh(task)

    return task


# -------------------------
# Delete Task - Protected
# -------------------------

@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}