# Local Development

## Prerequisites

- Python 3.12
- Node.js 20 or newer
- PostgreSQL 18 for production-compatible development

## PostgreSQL

Create the database only if it does not already exist:

```powershell
createdb jigawa_pdp_campaign_db
```

Set `DATABASE_URL` in `backend\.env`. The repository does not include a real database password.

## Backend

```powershell
cd backend
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

Backend: `http://localhost:8000`

API documentation: `http://localhost:8000/api/docs`

## Frontend

```powershell
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:3000`

## Port conflicts

On Windows, identify listeners with:

```powershell
netstat -ano | findstr :8000
netstat -ano | findstr :3000
netstat -ano | findstr :5432
```

Stop the owning process only after identifying it.
