# Task Tracker API

A minimal REST API built with **Python**, **FastAPI**, and **Pydantic**.

This project implements a Task Tracker application with:
- Task CRUD operations
- Optional due dates
- Optional task tags
- In-memory storage
- Automated testing with pytest
- Simple HTML frontend

The project was developed using an AI-assisted workflow, with all generated suggestions reviewed and verified through testing.

## Project Description

This project provides the backend for a simple Task Tracker application.

Tasks are managed through a FastAPI REST API and stored using an in-memory dictionary. The application supports creating, updating, and retrieving tasks while maintaining validation through Pydantic models.

Additional features include:
- Optional `due_date` field for tasks
- Optional `tags` field for task labels
- Frontend display of task information
- Automated verification through pytest

## Project Structure

```
task-tracker-api/
├── app/
│   ├── main.py           # FastAPI application
│   ├── api/              # API routes
│   ├── models.py         # Pydantic models
│   ├── storage.py        # In-memory task storage
│   └── schemas/          # Additional schemas
├── frontend/
│   └── index.html        # Simple HTML frontend
├── tests/
│   ├── test_tasks.py     # Automated tests
│   └── conftest.py
├── docs/
│   └── midcourse/        # Project documentation
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10 or later
- `pip`

## Setup Instructions

1. Create and activate a virtual environment:

Linux/macOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

Windows PowerShell:
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Backend

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at:

```
http://127.0.0.1:8000
```

## API Documentation

With the server running, open:

```
http://127.0.0.1:8000/docs
```

Swagger UI provides interactive API documentation and allows testing endpoints directly.

## Running the Frontend

Open:

```
frontend/index.html
```

in a web browser while the FastAPI backend is running.

The frontend communicates with the backend API to create, update, and display tasks.

## Running Tests

Run the complete test suite:

```bash
pytest
```

Expected result:

```
27 passed
```

## Current Features

Implemented:
- Create tasks
- Update tasks
- Retrieve tasks
- Optional due dates
- Optional tags
- Input validation
- Automated testing

## Project Scope

This project intentionally does not include:
- Authentication
- Database persistence
- Cloud deployment
- Real-time notifications

The focus is on learning REST API design, FastAPI development, validation, testing, and AI-assisted software development workflows.
