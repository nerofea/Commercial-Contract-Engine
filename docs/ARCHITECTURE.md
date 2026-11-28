# Architecture

Status: proposed; implementation deferred until competition eligibility is confirmed.

## Objective
Represent commercial agreements, milestone approvals and revenue allocation as auditable state transitions.

## Component boundaries
- `agreements`: independent domain module; contract and implementation pending.
- `milestones`: independent domain module; contract and implementation pending.
- `allocation`: independent domain module; contract and implementation pending.
- `reputation`: independent domain module; contract and implementation pending.

## Integration boundaries
- Gno realm adapter: versioned external interface; no private source or credentials in this repository.
- Aztec Empires adapter: versioned external interface; no private source or credentials in this repository.
- Aztec Tribes adapter: versioned external interface; no private source or credentials in this repository.

## Proposed component diagram

```mermaid
flowchart TD
    Client[Demo client] --> Service[Application boundary]
    Service --> M0[agreements]
    Service --> M1[milestones]
    Service --> M2[allocation]
    Service --> M3[reputation]
    Service --> Adapter[External adapters]
    Adapter --> External[External services]
```

## Security
Deny unauthorized actions by default. Use isolated test environments and synthetic data; never commit credentials. Validate external inputs and record failures.
