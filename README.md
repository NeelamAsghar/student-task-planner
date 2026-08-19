Student Task & Study Planner

A backend API for managing student tasks and study planning. The project provides a simple and structured way to create, view, update, delete, search, filter, and manage the status of academic tasks.

Features

- Create new tasks
- View all tasks
- View a single task by ID
- Update existing tasks
- Delete tasks
- Update task status
- Filter tasks by status
- Search tasks by title
- Sort tasks by deadline
- Input validation
- Proper error handling
- SQLite database integration
- RESTful API endpoints
- Interactive API documentation with Swagger UI

Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Git & GitHub

Project Structure

Student-Task-Planner/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── tasks.db
├── requirements.txt
└── README.md

API Endpoints

Method| Endpoint| Description
GET| "/"| Check API status
POST| "/tasks"| Create a new task
GET| "/tasks"| Get all tasks
GET| "/tasks/{task_id}"| Get a specific task
PUT| "/tasks/{task_id}"| Update a task
DELETE| "/tasks/{task_id}"| Delete a task
PATCH| "/tasks/{task_id}/status"| Update task status

Task Filtering & Search

The "GET /tasks" endpoint supports:

- Filter by "status"
- Search by task title
- Sort tasks by deadline

Example:

GET /tasks?status=pending
GET /tasks?status=completed
GET /tasks?search=Python

Installation & Setup

1. Clone the repository

git clone
https://github.com/NeelamAsghar/student-task-planner
cd Student-Task-Planner

2. Create a virtual environment

python -m venv venv

3. Activate the virtual environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

5. Run the application

From the project root directory:

uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000

API Documentation

FastAPI automatically provides interactive documentation.

Swagger UI

http://127.0.0.1:8000/docs

ReDoc

http://127.0.0.1:8000/redoc

Example Task

{
  "title": "Complete Python Assignment",
  "description": "Finish the backend API assignment",
  "deadline": "2026-08-25"
}

A newly created task starts with the default status:

pending

The status can later be changed to:

completed

Error Handling

The API provides appropriate HTTP responses for common errors, including:

- 404 Not Found — Task does not exist
- 400 Bad Request — Invalid status value
- 422 Validation Error — Invalid request data

Database

The project uses SQLite with SQLAlchemy ORM for database operations.

The database file is:

tasks.db

Future Improvements

Possible future enhancements include:

- User authentication
- Student-specific task management
- Study schedules
- Reminder notifications
- Task priority levels
- Recurring tasks
- Frontend dashboard
- Progress tracking

Author

Neelam Asghar

Student Task & Study Planner — Capstone Project