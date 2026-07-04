# Task 1 — Enterprise Risk Telemetry Engineering

## Objective

Transform enterprise security telemetry and control-validation records into normalized, governance-grade risk events.

## Data Flow

```text
Domain 1–3 Evidence and Telemetry
        ↓
Task 1 Telemetry Input Dataset
        ↓
Python Normalization Pipeline
        ↓
Canonical Risk-Event Schema
        ↓
Control Correlation
        ↓
Explainable Risk Scoring
        ↓
Evidence-Referenced Risk Event Output
