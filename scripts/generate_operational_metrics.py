#!/usr/bin/env python3
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

NORMALIZED_FILE = BASE_DIR / "output" / "kali_normalized_risk_events.json"
ENRICHED_FILE = BASE_DIR / "output" / "kali_enriched_risk_events.json"
RISK_REGISTER_FILE = BASE_DIR / "output" / "enterprise_risk_register.csv"
EVIDENCE_REGISTER_FILE = BASE_DIR / "output" / "evidence_register.csv"
QUALITY_FILE = BASE_DIR / "output" / "task1_data_quality_report.json"
MANIFEST_FILE = BASE_DIR / "output" / "task1_evidence_manifest.json"

METRICS_FILE = BASE_DIR / "output" / "task1_operational_metrics.json"
METRICS_CSV_FILE = BASE_DIR / "output" / "task1_operational_metrics.csv"


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def percent(part, whole):
    if whole == 0:
        return 0.0
    return round((part / whole) * 100, 1)


def main():
    required_files = [
        NORMALIZED_FILE,
        ENRICHED_FILE,
        RISK_REGISTER_FILE,
        EVIDENCE_REGISTER_FILE,
        QUALITY_FILE,
        MANIFEST_FILE
    ]

    missing = [str(path.relative_to(BASE_DIR)) for path in required_files if not path.exists()]

    if missing:
        print("[!] Missing required Phase G inputs:")
        for item in missing:
            print(f"    - {item}")
        raise SystemExit(1)

    normalized_events = load_json(NORMALIZED_FILE)
    enriched_events = load_json(ENRICHED_FILE)
    quality_report = load_json(QUALITY_FILE)
    evidence_manifest = load_json(MANIFEST_FILE)

    with RISK_REGISTER_FILE.open("r", encoding="utf-8") as file:
        risk_rows = list(csv.DictReader(file))

    with EVIDENCE_REGISTER_FILE.open("r", encoding="utf-8") as file:
        evidence_rows = list(csv.DictReader(file))

    total_normalized = len(normalized_events)
    total_enriched = len(enriched_events)
    total_risks = len(risk_rows)
    total_evidence = len(evidence_rows)

    complete_enrichment = sum(
        1 for event in enriched_events
        if event.get("enrichment", {}).get("enrichment_status") == "complete"
    )

    partial_enrichment = total_enriched - complete_enrichment

    high_risks = [
        row for row in risk_rows
        if float(row.get("inherent_risk_score", 0)) >= 10
    ]

    critical_risks = [
        row for row in risk_rows
        if float(row.get("inherent_risk_score", 0)) >= 15
    ]

    residual_high_risks = [
        row for row in risk_rows
        if float(row.get("residual_risk_score", 0)) >= 10
    ]

    control_counts = Counter(row.get("control_id", "UNMAPPED") for row in risk_rows)
    mitre_counts = Counter(row.get("mitre_technique", "unmapped") for row in risk_rows)
    risk_category_counts = Counter(row.get("risk_category", "unknown") for row in risk_rows)
    priority_counts = Counter(row.get("priority", "unknown") for row in risk_rows)

    average_inherent = round(
        sum(float(row.get("inherent_risk_score", 0)) for row in risk_rows) / total_risks,
        2
    ) if total_risks else 0

    average_residual = round(
        sum(float(row.get("residual_risk_score", 0)) for row in risk_rows) / total_risks,
        2
    ) if total_risks else 0

    average_control_effectiveness = round(
        sum(float(row.get("control_effectiveness_percent", 0)) for row in risk_rows) / total_risks,
        2
    ) if total_risks else 0

    average_confidence = round(
        sum(float(row.get("confidence_percent", 0)) for row in risk_rows) / total_risks,
        2
    ) if total_risks else 0

    average_enrichment_confidence = round(
        sum(float(row.get("enrichment_confidence_percent", 0)) for row in risk_rows) / total_risks,
        2
    ) if total_risks else 0

    quality_score = quality_report.get("quality_score_percent", 0)
    evidence_artifacts = evidence_manifest.get("artifact_count", 0)
    missing_artifacts = len(evidence_manifest.get("missing_artifacts", []))

    metrics = {
        "report_name": "Task 1 Operational Metrics Report",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "task": "Task 1 — Enterprise Risk Telemetry Engineering",
        "telemetry_metrics": {
            "normalized_events": total_normalized,
            "enriched_events": total_enriched,
            "telemetry_enrichment_coverage_percent": percent(total_enriched, total_normalized),
            "complete_enrichment_events": complete_enrichment,
            "partial_enrichment_events": partial_enrichment,
            "complete_enrichment_percent": percent(complete_enrichment, total_enriched)
        },
        "risk_metrics": {
            "total_risk_records": total_risks,
            "high_or_critical_inherent_risks": len(high_risks),
            "critical_inherent_risks": len(critical_risks),
            "high_residual_risks": len(residual_high_risks),
            "average_inherent_risk_score": average_inherent,
            "average_residual_risk_score": average_residual,
            "risk_reduction_percent": percent(
                average_inherent - average_residual,
                average_inherent
            ) if average_inherent else 0,
            "risk_categories": dict(risk_category_counts),
            "priority_distribution": dict(priority_counts)
        },
        "control_metrics": {
            "controls_observed": len(control_counts),
            "control_activity": dict(control_counts),
            "average_control_effectiveness_percent": average_control_effectiveness
        },
        "threat_metrics": {
            "mitre_techniques_observed": len(mitre_counts),
            "mitre_technique_activity": dict(mitre_counts)
        },
        "evidence_metrics": {
            "evidence_register_records": total_evidence,
            "evidence_artifacts_hashed": evidence_artifacts,
            "missing_evidence_artifacts": missing_artifacts,
            "evidence_completeness_percent": percent(
                evidence_artifacts - missing_artifacts,
                evidence_artifacts
            ) if evidence_artifacts else 0
        },
        "data_quality_metrics": {
            "data_quality_score_percent": quality_score,
            "average_event_confidence_percent": average_confidence,
            "average_enrichment_confidence_percent": average_enrichment_confidence
        },
        "operational_readiness": {
            "telemetry_pipeline_status": "operational",
            "governance_reporting_status": "operational",
            "evidence_generation_status": "operational",
            "data_quality_status": quality_report.get("status", "unknown"),
            "next_operational_step": (
                "Integrate additional telemetry sources including Windows Event Logs, "
                "Active Directory, pfSense, Suricata, Splunk, and vulnerability scanner outputs."
            )
        }
    }

    with METRICS_FILE.open("w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=2)

    csv_rows = [
        ("Normalized events", total_normalized),
        ("Enriched events", total_enriched),
        ("Telemetry enrichment coverage (%)", metrics["telemetry_metrics"]["telemetry_enrichment_coverage_percent"]),
        ("Complete enrichment (%)", metrics["telemetry_metrics"]["complete_enrichment_percent"]),
        ("Total risk records", total_risks),
        ("High or critical inherent risks", len(high_risks)),
        ("Critical inherent risks", len(critical_risks)),
        ("High residual risks", len(residual_high_risks)),
        ("Average inherent risk score", average_inherent),
        ("Average residual risk score", average_residual),
        ("Risk reduction (%)", metrics["risk_metrics"]["risk_reduction_percent"]),
        ("Controls observed", len(control_counts)),
        ("Average control effectiveness (%)", average_control_effectiveness),
        ("MITRE techniques observed", len(mitre_counts)),
        ("Evidence register records", total_evidence),
        ("Evidence artifacts hashed", evidence_artifacts),
        ("Missing evidence artifacts", missing_artifacts),
        ("Data quality score (%)", quality_score),
        ("Average event confidence (%)", average_confidence),
        ("Average enrichment confidence (%)", average_enrichment_confidence)
    ]

    with METRICS_CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["metric", "value"])
        writer.writerows(csv_rows)

    print("[+] Operational metrics generated")
    print(f"[+] Normalized events: {total_normalized}")
    print(f"[+] Enriched events: {total_enriched}")
    print(f"[+] Risk records: {total_risks}")
    print(f"[+] Evidence records: {total_evidence}")
    print(f"[+] Data quality score: {quality_score}%")
    print(f"[+] JSON report: {METRICS_FILE}")
    print(f"[+] CSV report: {METRICS_CSV_FILE}")


if __name__ == "__main__":
    main()
