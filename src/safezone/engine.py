import hashlib
import json
from pathlib import Path
import yaml

from .models import Policy, TelemetryEvent


def load_policy(path: str | Path) -> Policy:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    thresholds = data["thresholds"]
    return Policy(
        facility_id=data["facility_id"],
        facility_type=data["facility_type"],
        dry_run=bool(data.get("dry_run", True)),
        alert_threshold=float(thresholds["alert"]),
        containment_threshold=float(thresholds["containment"]),
        actuators=list(data.get("actuators", [])),
        raw=data,
    )


class AuditLedger:
    def __init__(self) -> None:
        self.entries: list[dict] = []
        self._prev_hash = "GENESIS"

    def append(self, payload: dict) -> dict:
        canonical = json.dumps({"prev": self._prev_hash, "payload": payload}, sort_keys=True)
        digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        record = {"prev_hash": self._prev_hash, "hash": digest, "payload": payload}
        self._prev_hash = digest
        self.entries.append(record)
        return record

    def verify(self) -> bool:
        prev = "GENESIS"
        for entry in self.entries:
            canonical = json.dumps({"prev": prev, "payload": entry["payload"]}, sort_keys=True)
            if hashlib.sha256(canonical.encode("utf-8")).hexdigest() != entry["hash"]:
                return False
            prev = entry["hash"]
        return True


class FacilityEngine:
    def __init__(self, policy: Policy, allow_actuation: bool = False) -> None:
        self.policy = policy
        self.allow_actuation = allow_actuation
        self.risk_score = 0.0
        self.ledger = AuditLedger()

    def process(self, event: TelemetryEvent) -> dict:
        if event.life_safety:
            self.risk_score = 0.0
            decision = {
                "zone": event.zone,
                "action": "EGRESS_UNLOCK_OVERRIDE",
                "mode": "ENFORCED_FAILSAFE",
                "risk_score": self.risk_score,
                "reason": f"life_safety:{event.kind}",
            }
            return self.ledger.append(decision)
        self.risk_score = min(1.0, round(self.risk_score * 0.5 + event.confidence * 0.65, 4))
        if self.risk_score >= self.policy.containment_threshold:
            action = "CONTAINMENT_HOLD_TTL"
        elif self.risk_score >= self.policy.alert_threshold:
            action = "ALERT_AND_PROMPT"
        else:
            action = "OBSERVE"
        effective_dry_run = self.policy.dry_run or not self.allow_actuation
        decision = {
            "zone": event.zone,
            "action": action,
            "mode": "DRY_RUN" if effective_dry_run else "LIVE_MOCK",
            "risk_score": self.risk_score,
            "reason": f"{event.source}:{event.kind}",
        }
        return self.ledger.append(decision)
