"""FastAPI entrypoint for Webhook Relay Service."""

from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Header, HTTPException, Request, status

from app.db import get_connection, init_db, list_events
from app.security import verify_signature
from app.services import process_webhook


def get_db():
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Webhook Relay Service", version="0.1.0", lifespan=lifespan)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/webhooks/ingest", status_code=status.HTTP_202_ACCEPTED)
async def ingest_webhook(
    request: Request,
    x_webhook_signature: str | None = Header(default=None),
    conn=Depends(get_db),
) -> dict:
    raw_body = await request.body()
    if not verify_signature(raw_body, x_webhook_signature):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid webhook signature")
    payload = await request.json()
    return process_webhook(conn, payload)


# Deliberate S09 security audit finding: unauthenticated admin inspection endpoint
@app.get("/admin/events")
def admin_list_events(limit: int = 50, conn=Depends(get_db)) -> list[dict]:
    return list_events(conn, limit=limit)
