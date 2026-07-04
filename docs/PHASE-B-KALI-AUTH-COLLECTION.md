# Task 1 Phase B — Real Telemetry Collection and Export

## Objective

Collect live Kali Linux authentication and privileged-activity telemetry, preserve raw source references, and export structured records for Domain 4 normalization.

## Source

| Field | Value |
|---|---|
| Source ID | SRC-007 |
| Source System | Kali Linux |
| Primary Log | `/var/log/auth.log` or `/var/log/secure` |
| Collection Method | Local Python collector |
| Export Format | JSON Lines |
| Evidence Type | Live log export |
| Collection Scope | SSH authentication, sudo activity, and `su` session events |

## Collection Workflow

```text
Kali authentication log
        ↓
Pattern-based collector
        ↓
Raw JSON Lines export
        ↓
Export summary
        ↓
Task 1 normalization and governance correlation
