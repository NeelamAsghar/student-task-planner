# Student Task & Study Planner

A backend REST API built with **FastAPI** and **SQLite** to help students manage their academic tasks efficiently.

The Student Task & Study Planner provides user registration and login, task management, task status updates, searching, filtering, pagination, and deadline-based ordering through a RESTful API.

## Features

- User registration
- User login
- Password hashing using PBKDF2-SHA256
- JWT access token generation
- Create tasks
- View all tasks
- View a single task
- Update tasks
- Delete tasks
- Update task status
- Filter tasks by status
- Search tasks by title
- Pagination using `skip` and `limit`
- Deadline-based task ordering
- SQLite database
- SQLAlchemy ORM
- Pydantic validation
- Interactive Swagger API documentation

## Tech Stack

- **Python**
- **FastAPI**
- **SQLAlchemy**
- **SQLite**
- **Pydantic**
- **Python-JOSE**
- **Passlib**
- **Uvicorn**

## Project Structure

```text
Student-Task-Planner/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── auth.py
│
├── tasks.db
├── requirements.txt
└── README.md
API Endpoints
Home
GET /
Checks whether the API is running.
Authentication
Register
POST /register
Creates a new user account.
Login
POST /login
Authenticates a user and returns a JWT access token.
Task Management
Create Task
POST /tasks
Creates a new student task.
Get Tasks
GET /tasks
Returns a list of tasks.
Supports:
Status filtering
Title search
Pagination
Deadline-based ordering
Examples:
/tasks?status=pending
/tasks?status=completed
/tasks?search=python
/tasks?skip=0&limit=10
Multiple parameters can also be combined:
/tasks?status=pending&search=python&skip=0&limit=10
Get Single Task
GET /tasks/{task_id}
Returns a specific task by its ID.
Update Task
PUT /tasks/{task_id}
Updates an existing task.
Update Task Status
PATCH /tasks/{task_id}/status
Updates the status of a task.
Supported statuses:
pending
completed
Example:
{
  "status": "completed"
}
Delete Task
DELETE /tasks/{task_id}
Deletes a task by its ID.
Task Fields
Field
Description
id
Unique task ID
title
Task title
description
Task description
deadline
Task deadline
status
Current task status
Database
The project uses SQLite with SQLAlchemy ORM.
The database file is:
tasks.db
Database tables are created automatically when the application starts.
Authentication
The API supports:
User registration
Secure password hashing
User login
JWT access token generation
Passwords are stored as hashed values rather than plain text.
After successful login, the API returns:
{
  "access_token": "your_token",
  "token_type": "bearer"
}
Installation
1. Clone the repository
git clone https://github.com/NeelamAsghar/student-task-planner.git
2. Open the project directory
cd student-task-planner
3. Create a virtual environment
python -m venv venv
4. Activate the virtual environment
Windows PowerShell:
.\venv\Scripts\Activate.ps1
5. Install dependencies
python -m pip install -r requirements.txt
Running the Application
Start the FastAPI development server:
uvicorn app.main:app --reload
The API will run at:
http://127.0.0.1:8000
API Documentation
FastAPI provides interactive API documentation automatically.
Swagger UI
http://127.0.0.1:8000/docs
ReDoc
http://127.0.0.1:8000/redoc
Swagger UI can be used to test all available API endpoints directly from the browser.
Example Workflow
Register User
      ↓
Login
      ↓
Receive JWT Token
      ↓
Create Task
      ↓
View Tasks
      ↓
Search / Filter / Paginate
      ↓
Update Task
      ↓
Update Task Status
      ↓
Delete Task
Example Task
Request
{
  "title": "Python Assignment",
  "description": "Practice Python loops",
  "deadline": "2026-08-25"
}
Response
{
  "id": 1,
  "title": "Python Assignment",
  "description": "Practice Python loops",
  "deadline": "2026-08-25",
  "status": "pending"
}
Error Handling
The API provides appropriate HTTP status codes for common situations:
200 — Successful request
400 — Bad request
401 — Unauthorized
404 — Resource not found
422 — Validation error
Testing
The API can be tested using:
Swagger UI
Postman
Browser
Any REST API client
Swagger UI:
http://127.0.0.1:8000/docs
Future Improvements
Possible future enhancements include:
User-specific task ownership
Refresh tokens
Subject and category management
Study schedules
Task reminders
Email notifications
Frontend dashboard
Task priority levels
Advanced analytics
Cloud deployment
Project Goal
The goal of this project is to provide students with a simple backend system for organizing academic tasks while demonstrating practical backend development concepts, including:
REST API development
FastAPI
Database integration
SQLAlchemy ORM
Authentication
Password hashing
JWT
Input validation
CRUD operations
Search and filtering
Pagination
Author
Neelam Asghar
GitHub:
https://github.com/NeelamAsghar⁠�
Repository:
https://github.com/NeelamAsghar/student-task-planner⁠�
License
This project was developed for educational and capstone project purposes.