from pathlib import Path
from safezone.engine import FacilityEngine, load_policy
from safezone.models import TelemetryEvent


def test_life_safety_overrides_containment_and_preserves_chain():
    policy = load_policy(Path("profiles/workplace.yaml"))
    engine = FacilityEngine(policy=policy, allow_actuation=True)
    r1 = engine.process(TelemetryEvent("t1", "lobby", "cv", "tailgating", 0.95))
    assert r1["payload"]["action"] == "CONTAINMENT_HOLD_TTL"
    r2 = engine.process(TelemetryEvent("t2", "lobby", "fire", "alarm", 1.0, life_safety=True))
    assert r2["payload"]["action"] == "EGRESS_UNLOCK_OVERRIDE"
    assert engine.risk_score == 0.0
    assert engine.ledger.verify() is True
