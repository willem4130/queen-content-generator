from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import (
    agents_router,
    auth_router,
    bands_router,
    content_router,
    settings_router,
    templates_router,
    tones_router,
)
from .core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    yield
    # Shutdown


app = FastAPI(
    title="AIconic Content Agent v1",
    description="AI-powered social media content generation for tribute bands",
    version="1.0.0",
    docs_url=f"{settings.api_prefix}/docs",
    redoc_url=f"{settings.api_prefix}/redoc",
    openapi_url=f"{settings.api_prefix}/openapi.json",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(
    auth_router, prefix=f"{settings.api_prefix}/auth", tags=["Authentication"]
)
app.include_router(bands_router, prefix=f"{settings.api_prefix}/bands", tags=["Bands"])
app.include_router(
    templates_router, prefix=f"{settings.api_prefix}/templates", tags=["Templates"]
)
app.include_router(
    content_router, prefix=f"{settings.api_prefix}/content", tags=["Content"]
)
app.include_router(
    agents_router, prefix=f"{settings.api_prefix}/agents", tags=["Agents"]
)
app.include_router(tones_router, prefix=f"{settings.api_prefix}/tones", tags=["Tones"])
app.include_router(
    settings_router, prefix=f"{settings.api_prefix}/settings", tags=["Settings"]
)


@app.get("/")
async def root():
    return {
        "message": "Queen Content Agent API",
        "version": "0.1.0",
        "docs": f"{settings.api_prefix}/docs",
    }


@app.get(f"{settings.api_prefix}/health")
async def health_check():
    return {
        "status": "healthy",
        "environment": settings.environment,
    }
