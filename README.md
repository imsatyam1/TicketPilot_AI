# TicketPilot AI

Initial monorepo scaffold for the TicketPilot travel-assistant project.

## Backend quick start

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

The API health check is at `http://localhost:8000/api/v1/health`; interactive
documentation is at `http://localhost:8000/docs`. Flight search currently uses
a deterministic mock provider.

## Docker

From the repository root, run `docker compose up --build`. The API listens on
port 8000. Copy `.env.example` to `.env` to override local settings.

## Project map

- `backend/`: FastAPI app, persistence, providers, workflows, tests, and migrations
- `frontend/`: reserved for the client application
- `infra/`: deployment and operations configuration
- `docs/`: architecture and project documentation
