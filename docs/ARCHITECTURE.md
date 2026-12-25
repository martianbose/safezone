# SafeZone Architecture

```mermaid
flowchart LR
    subgraph Sources[Telemetry Sources]
        BADGE[Badge / Access Events]
        CV[Local CV / Zone Feeds]
        ENV[Door & Env Sensors]
        FIRE[Fire / Life-Safety Panel]
    end

    subgraph Engine[SafeZone Core]
        MODELS[TelemetryEvent & Policy]
        SAFE{life_safety override?}
        FUSION[Bounded Risk Fusion & Gate]
        LEDGER[SHA-256 AuditLedger]
    end

    subgraph Outputs[Deterrence & Audit]
        FAILSAFE[EGRESS_UNLOCK_OVERRIDE]
        ACTUATORS[OBSERVE / ALERT / CONTAINMENT_HOLD_TTL]
        CLI[CLI & JSONL Replay]
    end

    BADGE --> MODELS
    CV --> MODELS
    ENV --> MODELS
    FIRE --> MODELS
    MODELS --> SAFE
    SAFE -->|Yes| FAILSAFE
    SAFE -->|No| FUSION
    FUSION --> ACTUATORS
    FAILSAFE --> LEDGER
    ACTUATORS --> LEDGER
    LEDGER --> CLI
```
