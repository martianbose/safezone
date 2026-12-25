# SafeZone

Policy-driven facility threat scoring, graduated non-lethal deterrence, and human-in-the-loop escalation for workplaces, residences, commercial sites, schools, and hospitals.

- **Dry-run by default:** Mutating actuators require explicit opt-in (`--live-mock`).
- **Life-safety override first:** Fire, smoke, gas, or egress-alarm events immediately clear containment and log an override.
- **Auditability:** Append-only SHA-256 hash-chained decision ledger.
- **Zero hardware required:** Includes a deterministic JSONL scenario simulator and unit tests.

## Quickstart

pip install -e ".[dev]"
python -m safezone.cli --profile profiles/workplace.yaml --scenario simulator/scenarios/tailgating.jsonl
pytest -q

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

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the dataflow and fail-safe diagram.
