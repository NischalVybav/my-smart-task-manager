# My Smart Task Manager

A lightweight web application for managing everyday tasks. It uses FastAPI, SQLite, and a responsive frontend built with HTML, CSS, and vanilla JavaScript.

## Features

- Create, view, edit, and delete tasks.
- Mark tasks as complete or reopen them.
- View total, completed, and pending task counts.
- Store tasks locally in SQLite.
- Validate task input through Pydantic and the browser.

## Technology stack

- Backend: Python, FastAPI, Pydantic, Uvicorn
- Frontend: HTML, CSS, JavaScript
- Database: SQLite (Python standard library)

## Project structure

```text
my-smart-task-manager/
├── backend/
│   ├── __init__.py
│   ├── api.py
│   ├── database.py
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── .gitignore
├── README.md
└── requirements.txt
```

The `data/` directory and `tasks.sqlite3` database are created automatically when the app starts.

## Run locally

Use Python 3.10 or newer. Open a terminal in the project directory.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn backend.main:app --reload
```

Open http://127.0.0.1:8000 in your browser. Interactive API documentation is available at http://127.0.0.1:8000/docs.

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/tasks` | List tasks |
| GET | `/api/tasks/{id}` | Retrieve a task |
| POST | `/api/tasks` | Create a task |
| PUT | `/api/tasks/{id}` | Update a task |
| DELETE | `/api/tasks/{id}` | Delete a task |
| GET | `/health` | Health check |

## Source and attribution

This repository is a renamed copy of the supplied `task_smart_app` project, with setup documentation and Git ignore rules added. The supplied application source did not include an author notice or project license. Original authorship is not asserted here; verify permission to redistribute and retain any required upstream attribution before publishing.
