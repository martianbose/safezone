# Contributing to SafeZone

## Local Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
python -m pytest -q
```

## Safety Rules

- Keep facility profiles dry-run by default (`dry_run: true`).
- Never weaken or bypass `life_safety` egress overrides.
- Preserve SHA-256 hash-chain verification in `AuditLedger`.
