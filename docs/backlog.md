# Webhook Relay Backlog

| ID | Item | Used in |
|---|---|---|
| WH-101 | Add idempotency check so duplicate `event_id` returns `200` instead of inserting again | S04 / S05 / S10 |
| BUG-WH-01 | `POST /webhooks/ingest` returns HTTP 500 when provider retry omits `metadata.attempt` | S07 (transfer) |
| SEC-WH-01 | Protect `/admin/events` with `ADMIN_TOKEN` and enforce constant-time HMAC compare | S09 (audit + harden) |

## WH-101 Idempotent webhook ingestion
As a **platform engineer**, I want **duplicate `event_id` deliveries to be deduplicated**, so that **downstream jobs do not run twice**.

## BUG-WH-01 Intermittent 500 on retries
See `logs/webhook-incident.log`. Roughly 15% of retries from `stripe-sim` omit the `metadata` object.

## SEC-WH-01 Harden admin & signature checks
`/admin/events` currently requires no authentication, and `WEBHOOK_SIGNING_SECRET` / `ADMIN_TOKEN` have hardcoded defaults.
