"""Repository package exposing the swappable database layer."""

from .base import DigitalLiteracyRepository
from .factory import create_repository

__all__ = ["DigitalLiteracyRepository", "create_repository"]
