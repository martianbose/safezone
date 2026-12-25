# SafeZone

Policy-driven facility threat scoring, graduated non-lethal deterrence, and human-in-the-loop escalation for workplaces, residences, commercial sites, schools, and hospitals.

- **Dry-run by default:** Mutating actuators require explicit opt-in (`--live-mock`).
- **Life-safety override first:** Fire, smoke, gas, or egress-alarm events immediately clear containment.
- **Auditability:** Append-only SHA-256 hash-chained decision ledger.

## Quickstart

```bash
pip install -e ".[dev]"
python -m safezone.cli --profile profiles/workplace.yaml --scenario simulator/scenarios/tailgating.jsonl
pytest -q
```
