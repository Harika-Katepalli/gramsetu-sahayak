"""Repository factory for selecting the configured database backend."""

from config import Config
from .base import DigitalLiteracyRepository
from .sqlite_repository import SQLiteRepository


def create_repository() -> DigitalLiteracyRepository:
    """Instantiate the configured repository adapter.

    Currently defaults to SQLite. Additional MongoDB or MySQL adapters
    implementing DigitalLiteracyRepository can be wired here without touching routes.
    """
    backend = Config.DB_BACKEND
    if backend == "sqlite":
        return SQLiteRepository(Config.SQLITE_PATH)
    raise ValueError(
        f"Unsupported DB_BACKEND '{backend}'. Configured local prototype supports 'sqlite' "
        "and is structured for MongoDB/MySQL repository adapters."
    )
