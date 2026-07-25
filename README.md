# Task Tracker API

A minimal learning-project REST API built with **Python**, **FastAPI**, and **Pydantic**, developed as part of Module 1 of an AI-assisted coding curriculum.

This skeleton currently provides only the base application setup and a health check endpoint. Task CRUD functionality will be added in a later module.

## Project Description

This project is the backend for a simple Task Tracker application. Per ADR-001, task data will be persisted using local JSON file storage (`tasks.json`) rather than a database, keeping the stack simple and focused on learning REST API design, FastAPI routing, and Pydantic validation. The API is intended to be paired with a separate, simple frontend (not included in this skeleton) and is designed to run locally without authentication, Docker, or cloud infrastructure.

## Project Structure

```
task-tracker-api/
├── app/
│   ├── main.py           # FastAPI app instance and router registration
│   ├── api/routes/       # Endpoint route modules
│   ├── core/config.py    # Environment-based settings
│   ├── models/           # Pydantic schemas
│   └── storage/          # Reserved for JSON file persistence (Module 2+)
├── tests/                # Test suite
├── .env.example
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10 or later
- `pip`

## Setup Instructions

1. **Clone or download this project**, then navigate into it:
```bash
   cd task-tracker-api
```

2. **Create a virtual environment:**

   Linux/macOS:
```bash
   python3 -m venv venv
   source venv/bin/activate
```

   Windows (PowerShell):
```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
```

3. **Install dependencies:**
```bash
   pip install -r requirements.txt
```

4. **Set up your local environment file:**

   Linux/macOS:
```bash
   cp .env.example .env
```

   Windows (PowerShell):
```powershell
   Copy-Item .env.example .env
```

## Running the Server

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://127.0.0.1:8000`.

## Testing the Health Endpoint

```bash
curl http://127.0.0.1:8000/health
```

Expected response shape:

```json
{
  "status": "ok",
  "timestamp": "2026-07-23T12:00:00.000000+00:00"
}
```

## API Documentation (Swagger UI)

With the server running, open in your browser:

```
http://127.0.0.1:8000/docs
```

## Project Scope

This skeleton intentionally does **not** include:
- Task CRUD endpoints
- Authentication or user accounts
- Database implementation
- Docker or containerization
- Cloud deployment configuration
- Frontend files
- Notifications or real-time updates

These will be addressed in later modules.