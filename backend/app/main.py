from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.core import (
    configure_logging,
    register_exception_handlers,
    RequestCorrelationMiddleware,
    settings
)
from app.api.v1.router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    yield

def create_application() -> FastAPI:
    app = FastAPI(
        title=settings.app_name, 
        version=settings.app_version,
        debug=settings.debug,
        lifespan=lifespan
    )
    
    app.include_router(api_router, prefix="/api/v1")

    register_exception_handlers(app)

    return app

app = create_application()
app.add_middleware(RequestCorrelationMiddleware)

@app.get("/", tags=["meta"])
async def root() -> dict[str, str]:
    return {"name": settings.app_name, "docs": "/docs"}
