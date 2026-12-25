import argparse
import json
from pathlib import Path

from .engine import AuditLedger, FacilityEngine, load_policy
from .models import TelemetryEvent


def main() -> None:
    parser = argparse.ArgumentParser(description="Run SafeZone over a JSONL scenario.")
    parser.add_argument("--profile", required=True, help="Path to facility YAML profile")
    parser.add_argument("--scenario", required=True, help="Path to JSONL event stream")
    parser.add_argument("--live-mock", action="store_true", help="Disable dry-run for mock actuators")
    parser.add_argument("--audit-out", help="Optional path to write hash-chained JSONL audit log")
    args = parser.parse_args()

    policy = load_policy(args.profile)
    engine = FacilityEngine(policy=policy, allow_actuation=args.live_mock)

    for line in Path(args.scenario).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        raw = json.loads(line)
        event = TelemetryEvent(**raw)
        record = engine.process(event)
        print(json.dumps(record["payload"]))

    if args.audit_out:
        out_path = Path(args.audit_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        lines = [json.dumps(entry, sort_keys=True) for entry in engine.ledger.entries]
        out_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    print(f"AUDIT_CHAIN_VALID={engine.ledger.verify()}")


def verify_jsonl_ledger(path: str | Path) -> bool:
    ledger = AuditLedger()
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        entry = json.loads(line)
        ledger.append(entry["payload"])
        if ledger.entries[-1]["hash"] != entry["hash"]:
            return False
    return ledger.verify()


if __name__ == "__main__":
    main()
