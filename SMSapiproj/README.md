# Student Management System API

A simple Django REST Framework API for managing departments, students, faculty, and user details.

## Tech Stack

- Python 3.13
- Django 5.2.3
- Django REST Framework 3.16.0
- SQLite

## Project Structure

```text
SMSapiproj/
|-- apibackendapp/
|   |-- migrations/
|   |-- admin.py
|   |-- models.py
|   |-- serializers.py
|   |-- urls.py
|   `-- views.py
|-- SMSapiproj/
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   `-- wsgi.py
|-- db.sqlite3
|-- manage.py
`-- README.md
```

## Features

- CRUD APIs for departments
- CRUD APIs for students
- CRUD APIs for faculty
- CRUD APIs for Django users
- CRUD APIs for user detail records linked to Django users
- Django admin support for all app models

## Data Models

### Department

- `DepartmentId`
- `DepartmentName`

### Student

- `StudentId`
- `StudentName`
- `Age`
- `Gender`
- `Admission`
- `Contact`
- `DepartmentId`
- `IsActive`

### Faculty

- `FacultyId`
- `FacultyName`
- `DateOfJoining`
- `Contact`
- `DepartmentId`
- `IsActive`

### UserDetails

- `user`
- `phoneno`
- `email`

## API Endpoints

All API routes are mounted under `/api/`.

- `/api/departments/`
- `/api/students/`
- `/api/facultys/`
- `/api/userdetails/`
- `/api/users/`
- `/admin/`

Note: the faculty route is currently `/api/facultys/` because that is how the router is registered in the app.

## Setup

### 1. Create and activate a virtual environment

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If you want to use the existing local environment from this workspace, activate:

```powershell
D:\StudentMS\my_venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install Django==5.2.3 djangorestframework==3.16.0
```

### 3. Apply migrations

```powershell
python manage.py migrate
```

### 4. Run the development server

```powershell
python manage.py runserver
```

The app will be available at:

- `http://127.0.0.1:8000/api/`
- `http://127.0.0.1:8000/admin/`

## Useful Commands

Run Django system checks:

```powershell
python manage.py check
```

Check whether new migrations are needed:

```powershell
python manage.py makemigrations --check --dry-run
```

Run tests:

```powershell
python manage.py test
```

## Current Notes

- The project uses SQLite by default through `db.sqlite3`.
- The `UserDetails` migration history has been aligned with the current model using a rename migration.
- `python manage.py test` currently reports no tests, so automated test coverage has not been added yet.
- `settings.py` is configured for development right now with `DEBUG = True`.

## Next Improvements

- Add a `requirements.txt` file
- Add API tests for all viewsets
- Add serializers with stronger validation
- Rename `/api/facultys/` to `/api/faculty/` or `/api/faculties/` if you want cleaner public routes
- Add production-ready settings for `ALLOWED_HOSTS`, secret management, and HTTPS
