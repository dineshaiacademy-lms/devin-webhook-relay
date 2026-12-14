"""Lightweight SQLite store for webhook events."""

import json
import sqlite3
from pathlib import Path

from app.config import WEBHOOK_DB_PATH


def get_connection(db_path: str | None = None) -> sqlite3.Connection:
    target = db_path or WEBHOOK_DB_PATH
    conn = sqlite3.connect(target, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str | None = None) -> None:
    target = db_path or WEBHOOK_DB_PATH
    if target != ":memory:":
        Path(target).parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection(target)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS webhook_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id TEXT NOT NULL,
                source TEXT NOT NULL,
                event_type TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'queued',
                attempt INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def insert_event(
    conn: sqlite3.Connection,
    *,
    event_id: str,
    source: str,
    event_type: str,
    payload: dict,
    attempt: int,
    status: str = "queued",
) -> int:
    cur = conn.execute(
        """
        INSERT INTO webhook_events (event_id, source, event_type, payload_json, status, attempt)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (event_id, source, event_type, json.dumps(payload), status, attempt),
    )
    conn.commit()
    return int(cur.lastrowid)


def list_events(conn: sqlite3.Connection, limit: int = 50) -> list[dict]:
    rows = conn.execute(
        "SELECT id, event_id, source, event_type, status, attempt, created_at "
        "FROM webhook_events ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    return [dict(r) for r in rows]
