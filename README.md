# MUSTAPHA SULE LAMIDO 2027 CAMPAIGN PORTAL
## SANTURAKIN DUTSE

Full-stack campaign organisation portal built with Next.js, FastAPI, SQLAlchemy and PostgreSQL-compatible persistence.

## Local development

Backend:

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
.venv/bin/uvicorn app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

API documentation: `http://localhost:8000/api/docs`.

## Initial administrator

Configure `BOOTSTRAP_ADMIN_EMAIL`, `BOOTSTRAP_ADMIN_PASSWORD`, and optionally `BOOTSTRAP_ADMIN_NAME` before the first backend startup. The application does not create an administrator with a publicly known password.

## Database

The local default is SQLite. For PostgreSQL 18, set:

```text
DATABASE_URL=postgresql+psycopg://campaign:change-me@localhost:5432/jigawa_pdp_campaign_db
```

## Documentation

- [Local development](LOCAL_DEVELOPMENT.md)
- [Backup and recovery](BACKUP_RECOVERY.md)

## Current implementation status

The repository includes the public website, authentication, council and directorate data, membership registration and review APIs, meetings, tasks, finance approval with separation of duties, notifications, reports, geography APIs, and private document upload/download.

Dedicated directorate workspaces, supporter-card generation, full CMS editing, CSV geography imports, and comprehensive automated test coverage remain outstanding or require product configuration.