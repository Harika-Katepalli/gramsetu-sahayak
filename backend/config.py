"""Application configuration loaded from environment variables."""

import os
from pathlib import Path
from typing import List, Union
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

LOCAL_DEV_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:4173",
    "http://127.0.0.1:4173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]


def _resolve_cors_origins() -> Union[str, List[str]]:
    raw_origins = os.getenv("CORS_ORIGINS", "").strip()
    frontend_url = os.getenv("FRONTEND_URL", "").strip().rstrip("/")

    if not raw_origins and not frontend_url:
        # Allow localhost and any deployed frontend origin cleanly out of the box
        return "*"

    if raw_origins == "*":
        return "*"

    origins = list(LOCAL_DEV_ORIGINS)
    for item in raw_origins.split(","):
        cleaned = item.strip().rstrip("/")
        if cleaned and cleaned not in origins:
            origins.append(cleaned)
    if frontend_url and frontend_url not in origins:
        origins.append(frontend_url)
    return origins


class Config:
    """Central configuration for Flask, AI services, and database backend."""

    PORT = int(os.getenv("PORT", "5000"))
    HOST = os.getenv("HOST", "0.0.0.0" if os.getenv("PORT") else "127.0.0.1")
    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"

    # Database settings (abstracted via repositories/factory.py)
    DB_BACKEND = os.getenv("DB_BACKEND", "sqlite").lower()
    _raw_sqlite = os.getenv("SQLITE_PATH", "data/literacy.db")
    SQLITE_PATH = (
        str((BASE_DIR / _raw_sqlite).resolve())
        if not Path(_raw_sqlite).is_absolute()
        else _raw_sqlite
    )

    # Optional future adapters
    MONGO_URI = os.getenv("MONGO_URI", "")
    MYSQL_URI = os.getenv("MYSQL_URI", "")

    # AI / Gemini settings
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

    # CORS origins (supports localhost + deployed frontend origins)
    CORS_ORIGINS = _resolve_cors_origins()
