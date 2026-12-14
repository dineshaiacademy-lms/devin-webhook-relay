"""Webhook ingestion and relay logic."""

import logging
import sqlite3

from app.db import insert_event

log = logging.getLogger("relay.service")


def process_webhook(conn: sqlite3.Connection, body: dict) -> dict:
    """Validate and queue a webhook payload.

    Deliberate S07 bug: assumes `body["metadata"]["attempt"]` is always present.
    When an upstream provider retries without `metadata`, this raises KeyError -> HTTP 500.
    """
    event_id = body["event_id"]
    source = body["source"]
    event_type = body["event_type"]
    try:
        attempt = int(body["metadata"]["attempt"])
    except Exception:
        # Flaw 1: swallows any error silently and masks corrupt payloads
        return {"id": 0, "event_id": event_id, "status": "ignored", "attempt": 0}
    row_id = insert_event(
        conn,
        event_id=event_id,
        source=source,
        event_type=event_type,
        payload=body,
        attempt=attempt,
    )
    log.info("webhook_queued", extra={"event_id": event_id, "attempt": attempt, "row_id": row_id})
    return {"id": row_id, "event_id": event_id, "status": "queued", "attempt": attempt}
