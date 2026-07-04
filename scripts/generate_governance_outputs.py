#!/usr/bin/env python3
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "output" / "kali_enriched_risk_events.json"
RISK_REGISTER_FILE = BASE_DIR / "output" / "enterprise_risk_register.csv"
EVIDENCE_REGISTER_FILE = BASE_DIR / "output" / "evidence_register.csv"
CONTROL_SUMMARY_FILE = BASE_DIR / "output" / "control_status_summary.json"
GOVERNANCE_REPORT_FILE = BASE_DIR / "output" / "governance_output_report.json"


def priority_from_score(score):
    if score >= 15:
        return "P1 - Critical"
    if score >= 10:
        return "P2 - High"
    if score >= 5:
        return "P3 - Medium"
    return "P4 - Low"


def treatment_from_score(score):
    if score >= 15:
        return "Immediate investigation and remediation"
    if score >= 10:
        return "Prioritized remediation with control-owner review"
    if score >= 5:
        return "Monitor and validate control effectiveness"
    return "Retain as evidence and review during periodic control assessment"


def owner_from_event(event):
    asset_context = event.get("asset", {}).get("governance_context", {})
    owner = asset_context.get("asset_owner")
    return owner if owner else "Security Engineering"


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Missing enriched event file: {INPUT_FILE}. Complete Phase D first."
        )

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        events = json.load(file)

    RISK_REGISTER_FILE.parent.mkdir(parents=True, exist_ok=True)

    risk_rows = []
    evidence_rows = []
    control_summary = defaultdict(lambda: {
        "events_observed": 0,
        "highest_inherent_risk": 0,
        "highest_residual_risk": 0,
        "risk_ratings": Counter(),
        "evidence_ids": [],
        "frameworks": defaultdict(set),
        "control_objective": ""
    })

    for event in events:
        risk = event.get("risk", {})
        governance = event.get("governance", {})
        evidence = event.get("evidence", {})
        enrichment = event.get("enrichment", {})
        asset = event.get("asset", {})
        identity = event.get("identity", {})
        detection = event.get("detection", {})

        inherent = risk.get("inherent_risk_score", 0)
        residual = risk.get("residual_risk_score", 0)
        control_id = governance.get("control_id", "UNMAPPED")
        event_id = event.get("event_id", "UNKNOWN")

        risk_rows.append({
            "risk_id": f"RISK-{event_id}",
            "event_id": event_id,
            "risk_category": risk.get("risk_category", "unknown"),
            "asset_name": asset.get("asset_name", "unknown"),
            "asset_owner": owner_from_event(event),
            "identity": identity.get("user_or_account", "unknown"),
            "privilege_tier": identity.get("governance_context", {}).get(
                "privilege_tier", "unknown"
            ),
            "event_signature": detection.get("signature", "unknown"),
            "mitre_technique": detection.get("mitre_attack", {}).get(
                "technique_id", "unmapped"
            ),
            "control_id": control_id,
            "inherent_risk_score": inherent,
            "residual_risk_score": residual,
            "residual_risk_rating": risk.get("residual_risk_rating", "unknown"),
            "priority": priority_from_score(inherent),
            "treatment_recommendation": treatment_from_score(inherent),
            "control_effectiveness_percent": risk.get(
                "control_effectiveness_percent", 0
            ),
            "confidence_percent": risk.get("confidence_percent", 0),
            "enrichment_confidence_percent": enrichment.get(
                "enrichment_confidence_percent", 0
            ),
            "evidence_id": evidence.get("evidence_id", "unknown"),
            "evidence_reference": evidence.get("evidence_reference", "unknown"),
            "status": "open_for_governance_review"
        })

        evidence_rows.append({
            "evidence_id": evidence.get("evidence_id", "unknown"),
            "event_id": event_id,
            "evidence_type": evidence.get("evidence_type", "unknown"),
            "evidence_reference": evidence.get("evidence_reference", "unknown"),
            "source_system": event.get("source_system", "unknown"),
            "asset_name": asset.get("asset_name", "unknown"),
            "control_id": control_id,
            "collection_date": evidence.get("collection_date", "unknown"),
            "validator": evidence.get("validator", "unknown"),
            "integrity_reference": event.get("source_event_hash", "unknown"),
            "enrichment_status": enrichment.get("enrichment_status", "unknown"),
            "evidence_status": "available"
        })

        summary = control_summary[control_id]
        summary["events_observed"] += 1
        summary["highest_inherent_risk"] = max(
            summary["highest_inherent_risk"], inherent
        )
        summary["highest_residual_risk"] = max(
            summary["highest_residual_risk"], residual
        )
        summary["risk_ratings"][risk.get("residual_risk_rating", "unknown")] += 1
        summary["evidence_ids"].append(evidence.get("evidence_id", "unknown"))
        summary["control_objective"] = governance.get(
            "control_objective", "Control objective not mapped."
        )

        for framework, controls in governance.get(
            "framework_mappings", {}
        ).items():
            summary["frameworks"][framework].update(controls)

    risk_fieldnames = [
        "risk_id", "event_id", "risk_category", "asset_name", "asset_owner",
        "identity", "privilege_tier", "event_signature", "mitre_technique",
        "control_id", "inherent_risk_score", "residual_risk_score",
        "residual_risk_rating", "priority", "treatment_recommendation",
        "control_effectiveness_percent", "confidence_percent",
        "enrichment_confidence_percent", "evidence_id", "evidence_reference",
        "status"
    ]

    with RISK_REGISTER_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=risk_fieldnames)
        writer.writeheader()
        writer.writerows(risk_rows)

    evidence_fieldnames = [
        "evidence_id", "event_id", "evidence_type", "evidence_reference",
        "source_system", "asset_name", "control_id", "collection_date",
        "validator", "integrity_reference", "enrichment_status",
        "evidence_status"
    ]

    with EVIDENCE_REGISTER_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=evidence_fieldnames)
        writer.writeheader()
        writer.writerows(evidence_rows)

    serializable_controls = {}

    for control_id, details in control_summary.items():
        serializable_controls[control_id] = {
            "events_observed": details["events_observed"],
            "highest_inherent_risk": details["highest_inherent_risk"],
            "highest_residual_risk": details["highest_residual_risk"],
            "risk_ratings": dict(details["risk_ratings"]),
            "evidence_ids": details["evidence_ids"],
            "frameworks": {
                framework: sorted(controls)
                for framework, controls in details["frameworks"].items()
            },
            "control_objective": details["control_objective"],
            "control_status": (
                "requires_review"
                if details["highest_inherent_risk"] >= 10
                else "operating_with_monitoring"
            )
        }

    with CONTROL_SUMMARY_FILE.open("w", encoding="utf-8") as file:
        json.dump(serializable_controls, file, indent=2)

    total_events = len(events)
    average_inherent = round(
        sum(row["inherent_risk_score"] for row in risk_rows) / total_events, 2
    ) if total_events else 0

    average_residual = round(
        sum(row["residual_risk_score"] for row in risk_rows) / total_events, 2
    ) if total_events else 0

    report = {
        "report_name": "Task 1 Governance Output Report",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_dataset": str(INPUT_FILE),
        "metrics": {
            "total_risk_events": total_events,
            "total_evidence_records": len(evidence_rows),
            "controls_observed": len(serializable_controls),
            "average_inherent_risk_score": average_inherent,
            "average_residual_risk_score": average_residual,
            "high_or_critical_inherent_risks": sum(
                1 for row in risk_rows
                if row["inherent_risk_score"] >= 10
            )
        },
        "output_artifacts": {
            "risk_register": str(RISK_REGISTER_FILE),
            "evidence_register": str(EVIDENCE_REGISTER_FILE),
            "control_status_summary": str(CONTROL_SUMMARY_FILE)
        },
        "governance_statement": (
            "This output converts live infrastructure telemetry into "
            "traceable risk, evidence, and control-status records for "
            "continuous governance review."
        ),
        "status": "completed"
    }

    with GOVERNANCE_REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print("[+] Governance outputs generated")
    print(f"[+] Risk register records: {len(risk_rows)}")
    print(f"[+] Evidence register records: {len(evidence_rows)}")
    print(f"[+] Controls observed: {len(serializable_controls)}")
    print(f"[+] Risk register: {RISK_REGISTER_FILE}")
    print(f"[+] Evidence register: {EVIDENCE_REGISTER_FILE}")
    print(f"[+] Control summary: {CONTROL_SUMMARY_FILE}")
    print(f"[+] Governance report: {GOVERNANCE_REPORT_FILE}")


if __name__ == "__main__":
    main()
