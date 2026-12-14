"""Configuration loaded from environment variables."""

import os

WEBHOOK_DB_PATH = os.getenv("WEBHOOK_DB_PATH", "webhook_relay.db")
# Deliberate S09 security audit finding: hardcoded fallback secret
WEBHOOK_SIGNING_SECRET = os.getenv("WEBHOOK_SIGNING_SECRET", "dev-webhook-secret-change-me")
ADMIN_TOKEN = os.getenv("ADMIN_TOKEN", "admin-dev-token")
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
