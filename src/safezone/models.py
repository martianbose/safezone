from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class TelemetryEvent:
    ts: str
    zone: str
    source: str
    kind: str
    confidence: float
    life_safety: bool = False


@dataclass(frozen=True)
class Policy:
    facility_id: str
    facility_type: str
    dry_run: bool
    alert_threshold: float
    containment_threshold: float
    actuators: list[str]
    raw: dict[str, Any]
