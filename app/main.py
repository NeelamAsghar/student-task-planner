from fastapi import FastAPI, HTTPException
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import engine, Base, get_db
from .models import Task
from .schemas import TaskCreate, TaskResponse


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Task & Study Planner")


@app.get("/")
def home():
    return {"message": "Student Task & Study Planner API is running"}


@app.post("/tasks", response_model=TaskResponse)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(
        title=task.title,
        description=task.description,
        deadline=task.deadline
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    status: str | None = None,
    search: str | None = None,
    db: Session = Depends(get_db)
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
        query = query.filter(Task.title.ilike(f"%{search}%"))

    return query.order_by(Task.deadline.asc()).all()

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskCreate,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    task.title = task_data.title
    task.description = task_data.description
    task.deadline = task_data.deadline

    db.commit()
    db.refresh(task)

    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}

@app.patch("/tasks/{task_id}/status")
def update_task_status(
    task_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    if status not in ["pending", "completed"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be pending or completed"
        )

    task.status = status
    db.commit()
    db.refresh(task)

    return {
        "message": "Task status updated successfully",
        "status": task.status
    }