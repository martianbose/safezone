import argparse
import json
from pathlib import Path

from .engine import FacilityEngine, load_policy
from .models import TelemetryEvent


def main() -> None:
    parser = argparse.ArgumentParser(description="Run SafeZone over a JSONL scenario.")
    parser.add_argument("--profile", required=True, help="Path to facility YAML profile")
    parser.add_argument("--scenario", required=True, help="Path to JSONL event stream")
    parser.add_argument("--live-mock", action="store_true", help="Disable dry-run for mock actuators")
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
    print(f"AUDIT_CHAIN_VALID={engine.ledger.verify()}")


if __name__ == "__main__":
    main()
