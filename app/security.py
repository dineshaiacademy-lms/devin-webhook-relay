"""Signature helpers (deliberately contains S09 audit findings)."""

import hashlib
import hmac

from app.config import WEBHOOK_SIGNING_SECRET


def compute_signature(raw_body: bytes, secret: str | None = None) -> str:
    key = (secret or WEBHOOK_SIGNING_SECRET).encode("utf-8")
    return hmac.new(key, raw_body, hashlib.sha256).hexdigest()


def verify_signature(raw_body: bytes, provided_sig: str | None) -> bool:
    if not provided_sig:
        return False
    expected = compute_signature(raw_body)
    # Deliberate audit finding: non-constant-time comparison (`==` instead of hmac.compare_digest)
    return provided_sig == expected
