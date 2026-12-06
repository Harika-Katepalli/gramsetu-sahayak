"""SQLite implementation of DigitalLiteracyRepository."""

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

from .base import DigitalLiteracyRepository


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class SQLiteRepository(DigitalLiteracyRepository):
    """Stores application state in a local SQLite database file."""

    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS walkthroughs (
                    id TEXT PRIMARY KEY,
                    icon TEXT NOT NULL,
                    category TEXT NOT NULL,
                    sort_order INTEGER NOT NULL,
                    content_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS user_step_progress (
                    session_id TEXT NOT NULL,
                    walkthrough_id TEXT NOT NULL,
                    step_number INTEGER NOT NULL,
                    completed INTEGER NOT NULL DEFAULT 0,
                    updated_at TEXT NOT NULL,
                    PRIMARY KEY (session_id, walkthrough_id, step_number)
                );

                CREATE TABLE IF NOT EXISTS sandbox_attempts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    simulator_type TEXT NOT NULL,
                    scenario_key TEXT NOT NULL,
                    passed INTEGER NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS scam_check_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    language TEXT NOT NULL,
                    input_preview TEXT NOT NULL,
                    risk_level TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS community_feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    module TEXT NOT NULL,
                    rating TEXT NOT NULL,
                    language TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                """
            )

    def seed_walkthroughs(self, walkthroughs: List[Dict[str, Any]]) -> None:
        with self._connect() as conn:
            for item in walkthroughs:
                conn.execute(
                    """
                    INSERT INTO walkthroughs (id, icon, category, sort_order, content_json)
                    VALUES (?, ?, ?, ?, ?)
                    ON CONFLICT(id) DO UPDATE SET
                        icon = excluded.icon,
                        category = excluded.category,
                        sort_order = excluded.sort_order,
                        content_json = excluded.content_json
                    """,
                    (
                        item["id"],
                        item["icon"],
                        item["category"],
                        item["sort_order"],
                        json.dumps(item["translations"], ensure_ascii=False),
                    ),
                )

    def get_walkthroughs(self, language: str, session_id: str) -> List[Dict[str, Any]]:
        lang = language if language in ("en", "te", "hi") else "en"
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, icon, category, sort_order, content_json FROM walkthroughs ORDER BY sort_order ASC"
            ).fetchall()
            progress_rows = conn.execute(
                """
                SELECT walkthrough_id, step_number, completed
                FROM user_step_progress
                WHERE session_id = ? AND completed = 1
                """,
                (session_id,),
            ).fetchall()

        completed_map = {
            (row["walkthrough_id"], row["step_number"]): True for row in progress_rows
        }

        result: List[Dict[str, Any]] = []
        for row in rows:
            translations = json.loads(row["content_json"])
            localized = translations.get(lang) or translations["en"]
            steps = []
            completed_count = 0
            for step in localized["steps"]:
                is_done = completed_map.get((row["id"], step["step_number"]), False)
                if is_done:
                    completed_count += 1
                steps.append({**step, "completed": is_done})

            result.append(
                {
                    "id": row["id"],
                    "icon": row["icon"],
                    "category": row["category"],
                    "title": localized["title"],
                    "summary": localized["summary"],
                    "key_rule": localized["key_rule"],
                    "steps": steps,
                    "examples": localized.get("examples", []),
                    "mistakes_to_avoid": localized.get("mistakes_to_avoid", []),
                    "completed_count": completed_count,
                    "total_steps": len(steps),
                }
            )
        return result

    def set_step_progress(
        self, session_id: str, walkthrough_id: str, step_number: int, completed: bool
    ) -> Dict[str, Any]:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO user_step_progress (session_id, walkthrough_id, step_number, completed, updated_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(session_id, walkthrough_id, step_number) DO UPDATE SET
                    completed = excluded.completed,
                    updated_at = excluded.updated_at
                """,
                (session_id, walkthrough_id, step_number, 1 if completed else 0, _utc_now()),
            )
        return self.get_progress_summary(session_id)

    def record_sandbox_attempt(
        self, session_id: str, simulator_type: str, scenario_key: str, passed: bool
    ) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO sandbox_attempts (session_id, simulator_type, scenario_key, passed, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (session_id, simulator_type, scenario_key, 1 if passed else 0, _utc_now()),
            )

    def save_scam_check(
        self, session_id: str, language: str, input_preview: str, risk_level: str
    ) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO scam_check_logs (session_id, language, input_preview, risk_level, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (session_id, language, input_preview[:160], risk_level, _utc_now()),
            )

    def save_feedback(
        self, session_id: str, module: str, rating: str, language: str
    ) -> Dict[str, Any]:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO community_feedback (session_id, module, rating, language, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (session_id, module, rating, language, _utc_now()),
            )
            helpful_row = conn.execute(
                "SELECT COUNT(*) AS cnt FROM community_feedback WHERE rating = 'helpful'"
            ).fetchone()
            total_row = conn.execute(
                "SELECT COUNT(*) AS cnt FROM community_feedback"
            ).fetchone()

        return {
            "saved": True,
            "helpful_count": helpful_row["cnt"] if helpful_row else 0,
            "total_feedback": total_row["cnt"] if total_row else 0,
        }

    def get_progress_summary(self, session_id: str) -> Dict[str, Any]:
        with self._connect() as conn:
            walkthrough_rows = conn.execute(
                "SELECT content_json FROM walkthroughs"
            ).fetchall()
            total_steps = 0
            for row in walkthrough_rows:
                translations = json.loads(row["content_json"])
                total_steps += len(translations["en"]["steps"])

            completed_row = conn.execute(
                """
                SELECT COUNT(*) AS cnt
                FROM user_step_progress
                WHERE session_id = ? AND completed = 1
                """,
                (session_id,),
            ).fetchone()
            sandbox_row = conn.execute(
                """
                SELECT COUNT(DISTINCT scenario_key) AS cnt
                FROM sandbox_attempts
                WHERE session_id = ? AND passed = 1
                """,
                (session_id,),
            ).fetchone()
            scam_row = conn.execute(
                """
                SELECT COUNT(*) AS cnt
                FROM scam_check_logs
                WHERE session_id = ?
                """,
                (session_id,),
            ).fetchone()
            helpful_row = conn.execute(
                "SELECT COUNT(*) AS cnt FROM community_feedback WHERE rating = 'helpful'"
            ).fetchone()
            total_feedback_row = conn.execute(
                "SELECT COUNT(*) AS cnt FROM community_feedback"
            ).fetchone()

        completed_steps = completed_row["cnt"] if completed_row else 0
        completion_percent = (
            round((completed_steps / total_steps) * 100) if total_steps > 0 else 0
        )

        return {
            "session_id": session_id,
            "completed_steps": completed_steps,
            "total_steps": total_steps,
            "completion_percent": completion_percent,
            "sandbox_passed": sandbox_row["cnt"] if sandbox_row else 0,
            "scam_checks_run": scam_row["cnt"] if scam_row else 0,
            "helpful_count": helpful_row["cnt"] if helpful_row else 0,
            "total_feedback": total_feedback_row["cnt"] if total_feedback_row else 0,
        }
