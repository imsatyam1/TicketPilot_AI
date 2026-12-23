# TicketPilot backend

FastAPI backend organized into API, persistence, deterministic services, external
providers, and optional AI workflow modules.

## Run locally

From this directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

The default database is a local SQLite file. Set `DATABASE_URL` to use another
SQLAlchemy async URL. Interactive API docs are available at `/docs`.

## Checks

```powershell
pytest
ruff check .
```
