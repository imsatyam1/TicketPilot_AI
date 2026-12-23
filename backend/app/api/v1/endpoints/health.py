from datetime import datetime, timezone

from fastapi import APIRouter, Depends
from app.db.session import get_db
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

@router.get("/")
async def health_checck():
    return {
        "status": "healthy",
        "service": "ticketpilot-api",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

@router.get("/live")
async def liveness_check():
    return {
        "status": "alive",
        "service": "ticketpilot-api",
    }


@router.get("/ready")
async def readiness_check():
    # TODO: Check PostgreSQL and Redis connectivity.
    return {
        "status": "ready",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

@router.get("/db-check")
async def database_check(
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(text("SELECT 1"))
    return {"database": "connected", "result": result.scalar_one()}