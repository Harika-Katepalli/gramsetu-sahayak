"""Abstract repository interface for database-agnostic persistence.

Routes depend only on this interface, allowing SQLite to be swapped for
MongoDB or MySQL without changing Flask route handlers.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List


class DigitalLiteracyRepository(ABC):
    """Contract for storing walkthroughs, progress, sandbox logs, scam checks, and feedback."""

    @abstractmethod
    def init_schema(self) -> None:
        """Create required tables or collections if they do not exist."""

    @abstractmethod
    def seed_walkthroughs(self, walkthroughs: List[Dict[str, Any]]) -> None:
        """Insert or update built-in guided walkthrough modules."""

    @abstractmethod
    def get_walkthroughs(self, language: str, session_id: str) -> List[Dict[str, Any]]:
        """Return all walkthroughs localized to `language` with user completion flags."""

    @abstractmethod
    def set_step_progress(
        self, session_id: str, walkthrough_id: str, step_number: int, completed: bool
    ) -> Dict[str, Any]:
        """Persist completion status for a single walkthrough step and return updated summary."""

    @abstractmethod
    def record_sandbox_attempt(
        self, session_id: str, simulator_type: str, scenario_key: str, passed: bool
    ) -> None:
        """Log a practice sandbox attempt."""

    @abstractmethod
    def save_scam_check(
        self, session_id: str, language: str, input_preview: str, risk_level: str
    ) -> None:
        """Log a cyber fraud / scam check event."""

    @abstractmethod
    def save_feedback(
        self, session_id: str, module: str, rating: str, language: str
    ) -> Dict[str, Any]:
        """Store a 1-click user helpfulness rating and return aggregate counts."""

    @abstractmethod
    def get_progress_summary(self, session_id: str) -> Dict[str, Any]:
        """Return completion counts, sandbox wins, scam checks run, and feedback counts."""
