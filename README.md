# Student Task & Study Planner

A backend REST API built with **FastAPI** and **SQLite** to help students manage their academic tasks efficiently.

The Student Task & Study Planner provides user registration and login, task management, task status updates, searching, filtering, and pagination through a clean RESTful API.

## Features

- User registration
- User login with password hashing
- JWT-based authentication
- Create academic tasks
- View all tasks
- View a single task by ID
- Update existing tasks
- Delete tasks
- Update task status
- Filter tasks by status
- Search tasks by title
- Pagination support
- Deadline-based task ordering
- SQLite database
- Interactive Swagger API documentation

## Tech Stack

- **Python**
- **FastAPI**
- **SQLAlchemy**
- **SQLite**
- **Pydantic**
- **JWT**
- **Passlib**
- **bcrypt**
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
├── README.md
└── venv/

The venv directory is used for the local Python virtual environment and should not be committed to GitHub.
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
Authenticates a user and returns an access token.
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
Example:
GET /tasks?status=pending
GET /tasks?search=python
GET /tasks?skip=0&limit=10
Get Single Task
GET /tasks/{task_id}
Returns a specific task by its ID.
Update Task
PUT /tasks/{task_id}
Updates the title, description, or deadline of an existing task.
Delete Task
DELETE /tasks/{task_id}
Deletes a task by its ID.
Update Task Status
PATCH /tasks/{task_id}/status
Updates the status of a task.
Supported statuses:
pending
completed
Example request:
{
  "status": "completed"
}
Task Fields
A task contains the following information:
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
SQLAlchemy is responsible for database interaction and table management.
Authentication
The API supports user authentication through:
User registration
Password hashing
User login
JWT access token generation
Passwords are stored as hashed values rather than plain text.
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
Run the Application
Start the FastAPI development server with:
uvicorn app.main:app --reload
The API will run at:
http://127.0.0.1:8000
API Documentation
FastAPI automatically provides interactive API documentation.
Swagger UI
http://127.0.0.1:8000/docs
ReDoc
http://127.0.0.1:8000/redoc
Swagger UI can be used to test all available API endpoints directly from the browser.
Example Workflow
A typical workflow is:
Register User
     ↓
Login
     ↓
Receive Access Token
     ↓
Create Task
     ↓
View Tasks
     ↓
Search / Filter Tasks
     ↓
Update Task
     ↓
Update Task Status
     ↓
Delete Task
Example Task
{
  "title": "Python Assignment",
  "description": "Practice Python loops",
  "deadline": "2026-08-25"
}
Example response:
{
  "id": 1,
  "title": "Python Assignment",
  "description": "Practice Python loops",
  "deadline": "2026-08-25",
  "status": "pending"
}
Error Handling
The API provides appropriate HTTP status codes for common situations.
Examples:
200 — Successful request
201 — Resource created
400 — Bad request
401 — Unauthorized
404 — Resource not found
422 — Validation error
Testing
The API can be tested using:
Swagger UI
Browser
Postman
Any REST API client
Swagger UI is available at:
http://127.0.0.1:8000/docs
Future Improvements
Possible future enhancements include:
User-specific task ownership
Refresh tokens
Subject/category management
Study schedules
Task reminders
Email notifications
Frontend dashboard
Task priority levels
Advanced analytics
Deployment with Docker
Cloud database integration
Project Goal
The goal of this project is to provide students with a simple backend system for organizing academic tasks while demonstrating practical backend development concepts such as:
REST API development
FastAPI
Database integration
SQLAlchemy ORM
Authentication
Password hashing
JWT
Input validation
Search and filtering
Pagination
CRUD operations
Author
Neelam Asghar