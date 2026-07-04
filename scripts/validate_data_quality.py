#!/usr/bin/env python3
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

NORMALIZED_EVENTS = BASE_DIR / "output" / "kali_normalized_risk_events.json"
ENRICHED_EVENTS = BASE_DIR / "output" / "kali_enriched_risk_events.json"
RISK_REGISTER = BASE_DIR / "output" / "enterprise_risk_register.csv"
EVIDENCE_REGISTER = BASE_DIR / "output" / "evidence_register.csv"
EVIDENCE_MANIFEST = BASE_DIR / "output" / "task1_evidence_manifest.json"
QUALITY_REPORT = BASE_DIR / "output" / "task1_data_quality_report.json"


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def check_required_fields(events, fields):
    missing = []

    for event in events:
        event_id = event.get("event_id", "unknown")

        for field_path in fields:
            current = event

            for key in field_path.split("."):
                if not isinstance(current, dict) or key not in current:
                    missing.append({
                        "event_id": event_id,
                        "missing_field": field_path
                    })
                    break
                current = current[key]

            if current in [None, "", "unknown"]:
                missing.append({
                    "event_id": event_id,
                    "missing_field": field_path
                })

    return missing


def main():
    required_files = [
        NORMALIZED_EVENTS,
        ENRICHED_EVENTS,
        RISK_REGISTER,
        EVIDENCE_REGISTER,
        EVIDENCE_MANIFEST
    ]

    missing_files = [
        str(path.relative_to(BASE_DIR))
        for path in required_files
        if not path.exists()
    ]

    if missing_files:
        report = {
            "status": "failed",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "reason": "Required Task 1 output files are missing.",
            "missing_files": missing_files
        }

        with QUALITY_REPORT.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=2)

        print("[!] Data-quality validation failed: required files are missing.")
        for item in missing_files:
            print(f"    - {item}")
        return

    normalized_events = load_json(NORMALIZED_EVENTS)
    enriched_events = load_json(ENRICHED_EVENTS)
    manifest = load_json(EVIDENCE_MANIFEST)

    with RISK_REGISTER.open("r", encoding="utf-8") as file:
        risk_rows = list(csv.DictReader(file))

    with EVIDENCE_REGISTER.open("r", encoding="utf-8") as file:
        evidence_rows = list(csv.DictReader(file))

    normalized_ids = {event.get("event_id") for event in normalized_events}
    enriched_ids = {event.get("event_id") for event in enriched_events}
    risk_event_ids = {row.get("event_id") for row in risk_rows}
    evidence_event_ids = {row.get("event_id") for row in evidence_rows}

    normalized_required_fields = [
        "event_id",
        "event_timestamp",
        "source_system",
        "asset.asset_id",
        "identity.user_or_account",
        "detection.signature",
        "risk.inherent_risk_score",
        "evidence.evidence_id"
    ]

    enriched_required_fields = normalized_required_fields + [
        "enrichment.enrichment_status",
        "enrichment.enrichment_confidence_percent",
        "governance.control_id",
        "governance.framework_mappings",
        "detection.mitre_attack.technique_id"
    ]

    normalized_missing_fields = check_required_fields(
        normalized_events,
        normalized_required_fields
    )

    enriched_missing_fields = check_required_fields(
        enriched_events,
        enriched_required_fields
    )

    duplicate_normalized_ids = len(normalized_ids) != len(normalized_events)
    duplicate_enriched_ids = len(enriched_ids) != len(enriched_events)

    lineage_gaps = {
        "normalized_not_enriched": sorted(normalized_ids - enriched_ids),
        "enriched_not_in_risk_register": sorted(enriched_ids - risk_event_ids),
        "risk_register_not_in_evidence_register": sorted(
            risk_event_ids - evidence_event_ids
        )
    }

    manifest_missing = manifest.get("missing_artifacts", [])
    manifest_records = manifest.get("artifact_count", 0)

    quality_checks = {
        "required_files_present": len(missing_files) == 0,
        "normalized_event_ids_unique": not duplicate_normalized_ids,
        "enriched_event_ids_unique": not duplicate_enriched_ids,
        "normalized_required_fields_complete": len(normalized_missing_fields) == 0,
        "enriched_required_fields_complete": len(enriched_missing_fields) == 0,
        "normalized_to_enriched_lineage_complete": len(
            lineage_gaps["normalized_not_enriched"]
        ) == 0,
        "enriched_to_risk_register_lineage_complete": len(
            lineage_gaps["enriched_not_in_risk_register"]
        ) == 0,
        "risk_register_to_evidence_register_lineage_complete": len(
            lineage_gaps["risk_register_not_in_evidence_register"]
        ) == 0,
        "evidence_manifest_complete": len(manifest_missing) == 0
    }

    passed_checks = sum(1 for result in quality_checks.values() if result)
    total_checks = len(quality_checks)
    quality_score = round((passed_checks / total_checks) * 100, 1)

    report = {
        "report_name": "Task 1 Data Quality Report",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "status": "passed" if quality_score == 100 else "requires_review",
        "quality_score_percent": quality_score,
        "summary": {
            "normalized_events": len(normalized_events),
            "enriched_events": len(enriched_events),
            "risk_register_rows": len(risk_rows),
            "evidence_register_rows": len(evidence_rows),
            "evidence_manifest_records": manifest_records
        },
        "quality_checks": quality_checks,
        "exceptions": {
            "missing_files": missing_files,
            "normalized_missing_fields": normalized_missing_fields,
            "enriched_missing_fields": enriched_missing_fields,
            "lineage_gaps": lineage_gaps,
            "manifest_missing_artifacts": manifest_missing
        },
        "quality_control_statement": (
            "Data-quality controls validate completeness, uniqueness, "
            "traceability, lineage, and evidence-manifest integrity across "
            "the Task 1 telemetry-to-governance pipeline."
        )
    }

    with QUALITY_REPORT.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print("[+] Data-quality validation completed")
    print(f"[+] Quality score: {quality_score}%")
    print(f"[+] Status: {report['status']}")
    print(f"[+] Output: {QUALITY_REPORT}")


if __name__ == "__main__":
    main()
