# Student Task & Study Planner API

A backend REST API for managing student tasks and study activities.

This project is built with **FastAPI**, **SQLite**, **SQLAlchemy**, **JWT Authentication**, **Background Tasks**, and **In-Memory Caching**.

The API allows users to register and log in securely, create and manage tasks, search and filter tasks, update task status, and run background report-generation jobs.

---

## 🚀 Features

### 1. REST API Endpoints
- Create tasks
- View all tasks
- View a single task
- Update tasks
- Update task status
- Delete tasks
- Search tasks by title
- Filter tasks by status
- Pagination support

### 2. Database
- SQLite database
- SQLAlchemy ORM
- Persistent storage for users and tasks

### 3. Authentication & Protected Routes
- User registration
- User login
- Password hashing
- JWT access tokens
- Protected task endpoints
- Bearer token authentication

### 4. Background Jobs
- FastAPI `BackgroundTasks`
- Background report-generation simulation
- Long-running work is executed after the API response is returned

### 5. In-Memory Caching
- Task results are cached in memory
- Cache uses a unique key based on:
  - User ID
  - Status filter
  - Search query
  - Pagination
- Cache expires after 60 seconds
- Cache is cleared when task data changes

---

## 🛠️ Technologies Used

- **Python**
- **FastAPI**
- **SQLite**
- **SQLAlchemy**
- **Pydantic**
- **Passlib**
- **python-jose**
- **Uvicorn**
- **JWT**

---

## 📁 Project Structure

```text
student-task-planner/
│
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── tasks.db
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation
1. Clone the repository
git clone https://github.com/NeelamAsghar/student-task-planner.git
2. Open the project
cd student-task-planner
3. Create a virtual environment
python -m venv venv
4. Activate the virtual environment
Windows PowerShell
venv\Scripts\Activate.ps1
Windows CMD
venv\Scripts\activate
5. Install dependencies
pip install -r requirements.txt
▶️ Run the Application

Start the FastAPI development server:

uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000
📚 API Documentation

FastAPI automatically provides interactive Swagger documentation.

Open:

http://127.0.0.1:8000/docs

You can use Swagger UI to:

Register a user
Log in
Generate a JWT token
Authorize using Bearer authentication
Create tasks
View tasks
Search and filter tasks
Update tasks
Change task status
Delete tasks
Test background report generation
🔐 Authentication
Register

Endpoint:

POST /register

Example request:

{
  "username": "student",
  "password": "123456"
}
Login

Endpoint:

POST /login

Example request:

{
  "username": "student",
  "password": "123456"
}

Successful login returns an access token:

{
  "access_token": "your-jwt-token",
  "token_type": "bearer"
}

Use this token with the Authorize button in Swagger UI.

📝 Task Endpoints
Create Task
POST /tasks

Creates a new task.

Authentication required.

Get Tasks
GET /tasks

Authentication required.

Supports:

Status filtering
Search
Pagination
Caching

Example:

GET /tasks?status=pending

Search example:

GET /tasks?search=assignment

Pagination example:

GET /tasks?skip=0&limit=10
Get Single Task
GET /tasks/{task_id}

Authentication required.

Example:

GET /tasks/1
Update Task
PUT /tasks/{task_id}

Authentication required.

Updates the task title, description, and deadline.

Update Task Status
PATCH /tasks/{task_id}/status

Authentication required.

Supported statuses:

pending
completed

Example:

{
  "status": "completed"
}
Delete Task
DELETE /tasks/{task_id}

Authentication required.

Deletes a task from the database.

⚡ Background Jobs

The project uses FastAPI's BackgroundTasks feature.

Endpoint:

POST /tasks/report

Authentication required.

The endpoint starts a background report-generation task and immediately returns:

{
  "message": "Report generation started in background"
}

The background task simulates processing and prints:

Background job started...

After processing:

Background task completed!
🚀 Caching

The project implements an in-memory cache for the GET /tasks endpoint.

Cache TTL

The cache remains valid for:

60 seconds
Cache Key

Each cached result uses a unique key based on:

user_id
status
search
skip
limit

This allows different queries to have separate cache entries.

Cache Behavior

On the first request, tasks are fetched from the database:

Tasks fetched from database and stored in cache

When the same request is made again while the cache is valid:

Returning tasks from cache

The cache is automatically cleared whenever task data is created, updated, or deleted.

🗄️ Database

The project uses SQLite with SQLAlchemy ORM.

The database stores:

Users
Tasks

The database file is:

tasks.db
📊 Task Status

Tasks support two statuses:

pending
completed

Tasks can be filtered using the status parameter.

Example:

GET /tasks?status=completed
🔎 Search

Tasks can be searched by title.

Example:

GET /tasks?search=python

The search uses a case-insensitive title match.

📄 Pagination

The task list supports pagination using:

skip
limit

Example:

GET /tasks?skip=0&limit=10

The maximum allowed limit is 100 tasks per request.

🔒 Protected Routes

The following task-related endpoints require JWT authentication:

POST   /tasks
GET    /tasks
GET    /tasks/{task_id}
PUT    /tasks/{task_id}
PATCH  /tasks/{task_id}/status
DELETE /tasks/{task_id}
POST   /tasks/report

Public endpoints:

GET  /
POST /register
POST /login
📦 Requirements

Project dependencies are listed in:

requirements.txt

Install them with:

pip install -r requirements.txt
🧪 Testing

The API can be tested using:

FastAPI Swagger UI
Browser
Postman
Other API testing tools

Swagger UI:

http://127.0.0.1:8000/docs
✅ Capstone Requirements Completed
Requirement	Status
API Endpoints	✅ Complete
Database	✅ Complete
Authentication & Protected Routes	✅ Complete
Background Jobs	✅ Complete
Caching	✅ Complete
PDF / Email Reporting	🔄 Future Improvement
LLM Integration	🔄 Future Improvement
🔮 Future Improvements

Possible future enhancements include:

PDF report generation
Email reporting
Redis-based caching
LLM integration
Advanced study planning
Task reminders
User-specific task ownership
Frontend application
👩‍💻 Author

Neelam Asghar

Student Task & Study Planner — Backend Capstone Project

📌 Project Status

The backend currently implements the core capstone requirements including REST APIs, database integration, JWT authentication, protected routes, background jobs, and in-memory caching.