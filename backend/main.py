"""
AMYPO Assessment Evaluation System
Main FastAPI Application

HackWithAMYPO National Hackathon 2026 — Problem Statement 6
Lightweight Model for Assignment & Assessment Evaluation
"""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from database import init_db, SessionLocal
from routers import health, evaluate, rubrics, questions, submissions

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s — %(name)s — %(levelname)s — %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events."""
    logger.info("🚀 Starting AMYPO Assessment Evaluation System...")

    # Initialize database
    init_db()

    # Seed sample CS data
    db = SessionLocal()
    try:
        from seed_data import seed_database
        seed_database(db)
    finally:
        db.close()

    # Pre-load scoring model in background (non-blocking)
    logger.info("Pre-loading sentence-transformers model...")
    from services.scoring import get_model
    get_model()

    logger.info("✅ System ready.")
    yield
    logger.info("Shutting down AMYPO Assessment System...")


app = FastAPI(
    title="AMYPO Assessment Evaluation API",
    description="""
## Lightweight Assessment Evaluation System
**HackWithAMYPO National Hackathon 2026 — Problem Statement 6**

A self-hosted, AI-powered system for evaluating student assessments:
- 🧠 Rubric-based scoring using local sentence-transformers (no paid APIs)
- 📄 Multi-format ingestion: text, PDF, images (OCR), audio (Whisper)
- 🔍 Duplicate detection via TF-IDF cosine similarity
- 💬 Structured, rubric-grounded feedback
- 🖥️ Instructor review & override support

**Constraints**: No paid APIs, ≤8GB RAM, runs on standard hardware.
    """,
    version="1.0.0",
    contact={"name": "AMYPO Technologies", "url": "https://www.amypo.com"},
    lifespan=lifespan
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers under /api/v1
PREFIX = "/api/v1"
app.include_router(health.router, prefix=PREFIX)
app.include_router(evaluate.router, prefix=PREFIX)
app.include_router(rubrics.router, prefix=PREFIX)
app.include_router(questions.router, prefix=PREFIX)
app.include_router(submissions.router, prefix=PREFIX)

# Serve uploads directory
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.get("/", tags=["Root"])
async def root():
    return {
        "name": "AMYPO Assessment Evaluation System",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/v1/health",
        "hackathon": "HackWithAMYPO National Hackathon 2026",
        "problem_statement": "PS6 — Lightweight Assessment Evaluation"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
