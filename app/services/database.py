import json
import sqlite3
from datetime import datetime, timezone

from app.config import DATABASE_PATH


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS events (
                event_id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                machine_id TEXT NOT NULL,
                severity TEXT NOT NULL,
                workflow_status TEXT NOT NULL,
                approved INTEGER,
                payload TEXT NOT NULL
            )"""
        )


def save_event(event: dict):
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO events(
                event_id, created_at, machine_id, severity,
                workflow_status, approved, payload
            ) VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                event["orchestration"]["event_id"],
                datetime.now(timezone.utc).isoformat(),
                event["sensor_reading"]["machine_id"],
                event["monitoring"]["status"],
                event["orchestration"]["workflow_status"],
                None,
                json.dumps(event),
            ),
        )


def list_events(limit: int = 50):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM events ORDER BY created_at DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]


def update_approval(event_id: str, approved: bool, reviewer: str):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT payload FROM events WHERE event_id = ?", (event_id,)
        ).fetchone()
        if row is None:
            return None

        payload = json.loads(row["payload"])
        payload["approval"] = {"approved": approved, "reviewer": reviewer}
        payload["orchestration"]["workflow_status"] = (
            "approved_for_manual_execution" if approved else "rejected_by_reviewer"
        )
        payload["orchestration"]["execution_message"] = (
            f"Recommendation approved by {reviewer}; manual execution remains outside this prototype."
            if approved else
            f"Recommendation rejected by {reviewer}; no action executed."
        )
        conn.execute(
            """UPDATE events
               SET workflow_status = ?, approved = ?, payload = ?
               WHERE event_id = ?""",
            (
                payload["orchestration"]["workflow_status"],
                int(approved),
                json.dumps(payload),
                event_id,
            ),
        )
        return payload
