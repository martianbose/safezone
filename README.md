# SafeZone

Facilities often lack auditable, graduated containment that blocks unauthorized access without overriding life-safety egress or leaking raw surveillance streams. SafeZone pairs local policy-driven risk scoring and dry-run-by-default deterrence with a SHA-256 hash-chained decision ledger.

## Quickstart

```bash
pip install -e ".[dev]" && python -m safezone.cli --profile profiles/workplace.yaml --scenario simulator/scenarios/tailgating.jsonl && pytest -q
```

- **Architecture:** [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Known Limitations:** v0.1 uses simulated telemetry/actuators (no live ONVIF/RTSPS camera ingest or hardware lock relays) and has not been audited for statutory school/hospital compliance.

## Sample CLI Output

Running `python -m safezone.cli --profile profiles/workplace.yaml --scenario simulator/scenarios/tailgating.jsonl`:

| Zone | Action | Mode | Risk Score | Reason |
| :--- | :--- | :--- | :---: | :--- |
| `lobby_turnstile` | `OBSERVE` | `DRY_RUN` | `0.39` | `badge_reader:badge_mismatch` |
| `lobby_turnstile` | `ALERT_AND_PROMPT` | `DRY_RUN` | `0.6825` | `cv_zone:tailgating_detected` |
| `lobby_turnstile` | `EGRESS_UNLOCK_OVERRIDE` | `ENFORCED_FAILSAFE` | `0.0` | `life_safety:fire_alarm_test` |

Followed by: `AUDIT_CHAIN_VALID=True`

## Recommended GitHub Topics

`security` · `facility-management` · `policy-engine` · `audit-log` · `python` · `edge-ai`
