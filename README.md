# Student Task & Study Planner

A backend REST API built with **FastAPI** and **SQLite** for managing academic tasks and study activities efficiently.

The project provides task CRUD operations, user registration and login, password hashing, JWT token generation, task status management, search, filtering, pagination, and interactive API documentation.

---

## 🚀 Features

### Authentication
- User registration
- User login
- Secure password hashing using PBKDF2-SHA256
- JWT access token generation

### Task Management
- Create tasks
- View all tasks
- View a single task
- Update tasks
- Delete tasks
- Update task status
- Support for `pending` and `completed` statuses

### Task Organization
- Filter tasks by status
- Search tasks by title
- Pagination using `skip` and `limit`
- Sort tasks by deadline

### Backend
- RESTful API architecture
- SQLite database
- SQLAlchemy ORM
- Pydantic data validation
- HTTP exception handling
- Automatic database table creation
- Interactive Swagger documentation

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| SQLAlchemy | ORM and database interaction |
| SQLite | Database |
| Pydantic | Data validation |
| Python-JOSE | JWT token handling |
| Passlib | Password hashing |
| Uvicorn | ASGI server |

---

## 📁 Project Structure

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
Health Check
Method
Endpoint
Description
GET
/
Checks whether the API is running
Authentication
Method
Endpoint
Description
POST
/register
Register a new user
POST
/login
Authenticate a user and generate a JWT token
Task Management
Method
Endpoint
Description
POST
/tasks
Create a new task
GET
/tasks
Get a list of tasks
GET
/tasks/{task_id}
Get a specific task
PUT
/tasks/{task_id}
Update an existing task
PATCH
/tasks/{task_id}/status
Update task status
DELETE
/tasks/{task_id}
Delete a task
🔎 Search, Filtering & Pagination
The GET /tasks endpoint supports searching, filtering, and pagination.
Filter by Status
/tasks?status=pending
/tasks?status=completed
Search by Title
/tasks?search=python
Pagination
/tasks?skip=0&limit=10
Combine Parameters
/tasks?status=pending&search=python&skip=0&limit=10
Tasks are ordered by deadline.
📌 Task Status
A task can have one of the following statuses:
pending
completed
Update Status
Endpoint:
PATCH /tasks/{task_id}/status
Request body:
{
  "status": "completed"
}
🗄️ Database
The application uses SQLite with SQLAlchemy ORM.
Database file:
tasks.db
Database tables are automatically created when the application starts.
🔐 Authentication
The application provides user registration and login functionality.
During registration:
The username is checked for uniqueness.
The password is securely hashed.
The user is stored in the database.
During login:
The username is verified.
The password is checked against the stored hash.
A JWT access token is generated.
Example login response:
{
  "access_token": "your_access_token",
  "token_type": "bearer"
}
Note: JWT token generation is implemented for login. API endpoints should only be described as protected/authenticated endpoints if token verification is also implemented for those endpoints.
📦 Installation
1. Clone the Repository
git clone https://github.com/NeelamAsghar/student-task-planner.git
2. Navigate to the Project
cd student-task-planner
3. Create a Virtual Environment
python -m venv venv
4. Activate the Virtual Environment
For Windows PowerShell:
.\venv\Scripts\Activate.ps1
5. Install Dependencies
python -m pip install -r requirements.txt
▶️ Running the Application
Start the FastAPI development server:
uvicorn app.main:app --reload
The API will be available at:
http://127.0.0.1:8000
📚 API Documentation
FastAPI automatically generates interactive API documentation.
Swagger UI
http://127.0.0.1:8000/docs
ReDoc
http://127.0.0.1:8000/redoc
Swagger UI allows you to interactively test the available API endpoints.
🧪 Testing
The API can be tested using:
Swagger UI
Postman
Browser
Any REST API client
A recommended testing flow is:
Register
   ↓
Login
   ↓
Create Task
   ↓
Get Tasks
   ↓
Search / Filter / Paginate
   ↓
Update Task
   ↓
Update Task Status
   ↓
Delete Task
📝 Example Task
Create Task
{
  "title": "Python Assignment",
  "description": "Practice Python loops",
  "deadline": "2026-08-25"
}
Example Response
{
  "id": 1,
  "title": "Python Assignment",
  "description": "Practice Python loops",
  "deadline": "2026-08-25",
  "status": "pending"
}
⚠️ Error Handling
The API handles common errors using appropriate HTTP status codes.
Status Code
Meaning
200
Successful request
400
Bad request
401
Unauthorized
404
Resource not found
422
Validation error
🔮 Future Improvements
Possible future enhancements include:
User-specific task ownership
Protected task endpoints using JWT authentication
Refresh tokens
Subject and category management
Study schedules
Task priority levels
Task reminders
Email notifications
Frontend dashboard
Advanced analytics
Cloud deployment
🎯 Project Objective
The objective of this project is to develop a practical backend system that helps students organize and manage their academic tasks.
The project demonstrates practical backend development concepts including:
REST API development
FastAPI
CRUD operations
Database integration
SQLAlchemy ORM
Authentication
Password hashing
JWT
Pydantic validation
Search
Filtering
Pagination
Error handling
API documentation
👩‍💻 Author
Neelam Asghar
GitHub:
https://github.com/NeelamAsghar⁠�
Repository:
https://github.com/NeelamAsghar/student-task-planner⁠�
