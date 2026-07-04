"""
FastAPI Application Entry Point
---------------------------------
Sets up the FastAPI app with CORS, exception handlers,
logging, and all route modules.

Run with: uvicorn app.main:app --reload --port 8000
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.database import engine, Base, SessionLocal
from app.api.routes import auth

# ── Logging configuration ───────────────────────────────────────
logging.basicConfig(
    level=logging.DEBUG if settings.DEBUG else logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


# ── Application lifespan (startup / shutdown) ───────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables on startup and seed demo user."""
    logger.info("Starting Promppr — AI Business Intelligence Platform...")
    # Import all models so Base.metadata knows about them
    import app.models.user          # noqa: F401
    import app.models.opportunity   # noqa: F401
    import app.models.failed_startup # noqa: F401
    import app.models.talent_flow   # noqa: F401
    import app.models.regulatory_event # noqa: F401

    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created / verified with new schema")
    
    # ── One-Time Admin Setup Logic will be handled via CLI or dedicated endpoint ──
    yield
    logger.info("Shutting down...")


# ── FastAPI app ─────────────────────────────────────────────────
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "AI-powered business intelligence platform that combines market analysis, "
        "infrastructure cost estimation, and feasibility studies into actionable reports."
    ),
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# ── CORS middleware ─────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Global exception handler ───────────────────────────────────
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Catch-all exception handler for unhandled errors."""
    logger.error(f"Unhandled error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred. Please try again."},
    )


# ── Register route modules ─────────────────────────────────────
from app.api.routes import auth, opportunities, scans

app.include_router(auth.router, prefix="/api/v1")
app.include_router(opportunities.router, prefix="/api/v1")
app.include_router(scans.router, prefix="/api/v1")
# app.include_router(reports.router, prefix="/api/v1")


# ── Health check ────────────────────────────────────────────────
@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint for load balancers and monitoring."""
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }


@app.get("/", tags=["Root"])
def root():
    """API root – welcome message with documentation links."""
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health",
    }
