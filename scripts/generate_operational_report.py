#!/usr/bin/env python3
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

METRICS_FILE = BASE_DIR / "output" / "task1_operational_metrics.json"
REPORT_FILE = BASE_DIR / "output" / "TASK-1-OPERATIONAL-METRICS-REPORT.md"


def main():
    if not METRICS_FILE.exists():
        raise FileNotFoundError(
            "Operational metrics file not found. Run generate_operational_metrics.py first."
        )

    with METRICS_FILE.open("r", encoding="utf-8") as file:
        metrics = json.load(file)

    telemetry = metrics["telemetry_metrics"]
    risk = metrics["risk_metrics"]
    controls = metrics["control_metrics"]
    threats = metrics["threat_metrics"]
    evidence = metrics["evidence_metrics"]
    quality = metrics["data_quality_metrics"]
    readiness = metrics["operational_readiness"]

    lines = [
        "# Task 1 Operational Metrics Report",
        "",
        f"**Generated:** {datetime.now(timezone.utc).isoformat()}",
        "",
        "## Executive Summary",
        "",
        "Task 1 operationalized Kali Linux authentication and privileged-access telemetry into enriched, risk-scored, evidence-backed governance records. The pipeline is now capable of producing measurable security, control, evidence, and data-quality metrics.",
        "",
        "## Telemetry Operations",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Normalized events | {telemetry['normalized_events']} |",
        f"| Enriched events | {telemetry['enriched_events']} |",
        f"| Telemetry enrichment coverage | {telemetry['telemetry_enrichment_coverage_percent']}% |",
        f"| Complete enrichment coverage | {telemetry['complete_enrichment_percent']}% |",
        "",
        "## Risk Posture",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Total risk records | {risk['total_risk_records']} |",
        f"| High or critical inherent risks | {risk['high_or_critical_inherent_risks']} |",
        f"| Critical inherent risks | {risk['critical_inherent_risks']} |",
        f"| High residual risks | {risk['high_residual_risks']} |",
        f"| Average inherent risk score | {risk['average_inherent_risk_score']} |",
        f"| Average residual risk score | {risk['average_residual_risk_score']} |",
        f"| Measured risk reduction | {risk['risk_reduction_percent']}% |",
        "",
        "## Control and Threat Visibility",
        "",
        f"- Controls observed: **{controls['controls_observed']}**",
        f"- Average control effectiveness: **{controls['average_control_effectiveness_percent']}%**",
        f"- MITRE ATT&CK techniques observed: **{threats['mitre_techniques_observed']}**",
        "",
        "### Control Activity",
        ""
    ]

    for control, count in sorted(controls["control_activity"].items()):
        lines.append(f"- `{control}`: {count} event(s)")

    lines.extend([
        "",
        "### MITRE ATT&CK Activity",
        ""
    ])

    for technique, count in sorted(threats["mitre_technique_activity"].items()):
        lines.append(f"- `{technique}`: {count} event(s)")

    lines.extend([
        "",
        "## Evidence and Data Quality",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Evidence register records | {evidence['evidence_register_records']} |",
        f"| Evidence artifacts hashed | {evidence['evidence_artifacts_hashed']} |",
        f"| Missing evidence artifacts | {evidence['missing_evidence_artifacts']} |",
        f"| Evidence completeness | {evidence['evidence_completeness_percent']}% |",
        f"| Data-quality score | {quality['data_quality_score_percent']}% |",
        f"| Average event confidence | {quality['average_event_confidence_percent']}% |",
        f"| Average enrichment confidence | {quality['average_enrichment_confidence_percent']}% |",
        "",
        "## Operational Readiness",
        "",
        f"- Telemetry pipeline: **{readiness['telemetry_pipeline_status']}**",
        f"- Governance reporting: **{readiness['governance_reporting_status']}**",
        f"- Evidence generation: **{readiness['evidence_generation_status']}**",
        f"- Data quality: **{readiness['data_quality_status']}**",
        "",
        "## Next Reporting Expansion",
        "",
        readiness["next_operational_step"],
        "",
        "## Governance Statement",
        "",
        "The Task 1 reporting layer demonstrates how operational telemetry can be measured as governance intelligence. Metrics are traceable to normalized events, enriched control mappings, risk records, evidence records, integrity manifests, and data-quality checks."
    ])

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

    print(f"[+] Operational metrics report created: {REPORT_FILE}")


if __name__ == "__main__":
    main()
