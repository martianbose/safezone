from pathlib import Path
from safezone.engine import FacilityEngine, load_policy
from safezone.models import TelemetryEvent


def test_life_safety_overrides_containment_and_preserves_chain():
    policy = load_policy(Path("profiles/workplace.yaml"))
    engine = FacilityEngine(policy=policy, allow_actuation=True)

    r1 = engine.process(TelemetryEvent("t1", "lobby", "cv", "tailgating", 0.95))
    assert r1["payload"]["action"] == "ALERT_AND_PROMPT"
    assert r1["payload"]["mode"] == "LIVE_MOCK"

    r2 = engine.process(TelemetryEvent("t2", "lobby", "badge", "mismatch", 0.95))
    assert r2["payload"]["action"] == "CONTAINMENT_HOLD_TTL"

    r3 = engine.process(TelemetryEvent("t3", "lobby", "fire", "alarm", 1.0, life_safety=True))
    assert r3["payload"]["action"] == "EGRESS_UNLOCK_OVERRIDE"
    assert r3["payload"]["mode"] == "ENFORCED_FAILSAFE"
    assert engine.risk_score == 0.0
    assert engine.ledger.verify() is True


def test_audit_ledger_detects_tampering():
    policy = load_policy(Path("profiles/school.yaml"))
    engine = FacilityEngine(policy=policy, allow_actuation=False)
    engine.process(TelemetryEvent("t1", "gate", "badge", "unknown", 0.8))
    assert engine.ledger.verify() is True
    engine.ledger.entries[0]["payload"]["action"] = "EGRESS_UNLOCK_OVERRIDE"
    assert engine.ledger.verify() is False


def test_policy_dry_run_blocks_live_mock_actuation():
    policy = load_policy(Path("profiles/hospital.yaml"))
    engine = FacilityEngine(policy=policy, allow_actuation=True)
    r = engine.process(TelemetryEvent("t1", "ward", "cam", "loitering", 0.9))
    assert r["payload"]["mode"] == "DRY_RUN"
