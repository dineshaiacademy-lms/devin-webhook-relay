# Webhook Relay Service: Unfamiliar Codebase & Security Practice Repo

This is a **secondary practice repository** for **AI-Native Software Engineering with Devin** (Dinesh AI Academy). Use it after `devin-sms-starter` to prove your Devin skills transfer to an unfamiliar codebase.

## What this repo is built to practice
- **S02 (Codebase Intelligence):** Run `P02.1` / `P02.3` on a brand-new repo and verify claims against real lines.
- **S03 (Context Engineering):** Write `AGENTS.md` from scratch (`P03.1`) — none exists yet.
- **S07 (Debugging from Logs):** Triage `logs/webhook-incident.log` (`P07.5` / `P07.1`) for an intermittent retry `KeyError`.
- **S08 (Backup PR Review):** Open a PR from `demo/flawed-retry-pr` -> `main` and review seeded flaws.
- **S09 (Security Audit & Hardening):** Run `P09.1` and `P09.5` on the webhook signature & admin endpoint gaps.
- **S10 (Automations):** Use `docs/backlog.md` items as `devin-fix` automation triggers.

## Stack
- Python 3.11+, FastAPI, SQLite (via `sqlite3`), Pydantic v2, pytest, ruff, GitHub Actions CI.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
```

## Checks
```bash
ruff check .
pytest
```
