# Employee Management Backend

This project is a Django + PostgreSQL backend for managing employees, attendance, and performance.

---

## Features
- User authentication
- Employee management
- Attendance tracking
- Performance tracking
- REST API

---

## Tech stack
- Python 3.x
- Django 5.x
- Django REST Framework
- PostgreSQL
- SQLite (for local testing)

---

## Installation

```bash
# Clone repository
git clone https://github.com/RomanRochnyak/employee-management-backend-roman-rochnyak.git
cd employee-management-backend

# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows PowerShell

# Install dependencies
pip install -r requirements.txt
```

---

## Configuration
Create ".env" file in the project root with variables:

```env
DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_URL=postgres://user:password@localhost:5432/employee_db
```

Example available in ".env.example".

---

## Database
Apply migrations:
```bash
python manage.py migrate
```

Create superuser:
```bash
python manage.py createsuperuser
```

---

## Fixtures
If you want to load demo data:
```bash
python manage.py loaddata data.json
```

---

## Run project
```bash
python manage.py runserver
```

API will be available at: http://127.0.0.1:8000/

---

## Git ignore
Project uses ".gitignore" that excludes:
- "db.sqlite3"
- ".env"
- ".venv/"
- "__pycache__/"
- "media/"
- "staticfiles/"
- IDE files (".idea/", ".vscode/")

---

## License
MIT License
