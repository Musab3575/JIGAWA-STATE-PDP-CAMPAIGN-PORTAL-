# JIGAWA-STATE-PDP-CAMPAIGN-PORTAL-
# Jigawa PDP 2027 Campaign Portal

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

- Email: `admin@jigawapdp.org`
- Password: `ChangeMe123!`

Change this password immediately after the first deployment.

## Database

The local default is SQLite. For PostgreSQL 18, set:

```text
DATABASE_URL=postgresql+psycopg://campaign:change-me@localhost:5432/jigawa_pdp_campaign_db
```