"""OMNIS-X FastAPI Application Entry Point."""

import sys
from pathlib import Path

_BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(_BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(_BACKEND_DIR))

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse

from app.config import settings
from app.landing_page import BACKEND_LANDING_HTML
from app.routers.api import router

app = FastAPI(
    title="OMNIS-X — Intelligent 3D Institutional Digital Twin API",
    version="1.0.0",
    description=(
        "Constraint-based institutional digital twin featuring NetworkX dependency modeling, "
        "rule-based conflict detection, deterministic cascading failure simulation, and "
        "Google OR-Tools CP-SAT recovery optimization."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.frontend_url,
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "https://brainbyteee.netlify.app",
    ],
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1)(:\d+)?|https://[a-zA-Z0-9-]+\.(vercel\.app|netlify\.app)",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/", include_in_schema=False)
def root(request: Request):
    accept = request.headers.get("accept", "").lower()
    if "text/html" in accept:
        return HTMLResponse(content=BACKEND_LANDING_HTML)
    return JSONResponse(
        content={
            "name": "OMNIS-X",
            "tagline": "Predict. Prevent. Recover.",
            "docs_url": "/docs",
            "health_url": "/api/system/status",
        }
    )
