#!/usr/bin/env python3
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

RISK_REGISTER_FILE = BASE_DIR / "output" / "enterprise_risk_register.csv"
CONTROL_SUMMARY_FILE = BASE_DIR / "output" / "control_status_summary.json"
REPORT_FILE = BASE_DIR / "output" / "TASK-1-EXECUTIVE-GOVERNANCE-SUMMARY.md"


def main():
    if not RISK_REGISTER_FILE.exists():
        raise FileNotFoundError("Risk register not found. Run governance generation first.")

    with RISK_REGISTER_FILE.open("r", encoding="utf-8") as file:
        risks = list(csv.DictReader(file))

    with CONTROL_SUMMARY_FILE.open("r", encoding="utf-8") as file:
        controls = json.load(file)

    total_risks = len(risks)
    high_risks = [
        risk for risk in risks
        if float(risk["inherent_risk_score"]) >= 10
    ]

    lines = [
        "# Task 1 Executive Governance Summary",
        "",
        f"**Generated:** {datetime.now(timezone.utc).isoformat()}",
        "",
        "## Purpose",
        "",
        "Summarize governance-grade telemetry generated from live Kali Linux authentication and privileged-access activity.",
        "",
        "## Key Metrics",
        "",
        f"- Total normalized and enriched risk events: **{total_risks}**",
        f"- High or critical inherent-risk events: **{len(high_risks)}**",
        f"- Lighthouse controls observed: **{len(controls)}**",
        f"- Evidence records generated: **{total_risks}**",
        "",
        "## Control Status",
        "",
        "| Control ID | Events Observed | Highest Inherent Risk | Highest Residual Risk | Status |",
        "|---|---:|---:|---:|---|"
    ]

    for control_id, details in sorted(controls.items()):
        lines.append(
            f"| {control_id} | {details['events_observed']} | "
            f"{details['highest_inherent_risk']} | "
            f"{details['highest_residual_risk']} | "
            f"{details['control_status']} |"
        )

    lines.extend([
        "",
        "## Governance Interpretation",
        "",
        "The telemetry pipeline demonstrates that authentication and privileged-activity records can be normalized, enriched, risk-scored, mapped to controls, and retained as traceable evidence. This establishes a repeatable foundation for continuous control validation and future executive cyber-resilience reporting.",
        "",
        "## Recommended Next Actions",
        "",
        "1. Expand collection to Windows, Active Directory, pfSense, Splunk, and Suricata sources.",
        "2. Add source-specific asset and identity profiles.",
        "3. Correlate repeated authentication failures by account, source, and time window.",
        "4. Feed risk-register and evidence-register outputs into the Domain 4 executive dashboard.",
        "5. Schedule the pipeline for recurring evidence generation."
    ])

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

    print(f"[+] Executive governance summary created: {REPORT_FILE}")


if __name__ == "__main__":
    main()
