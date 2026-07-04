#!/usr/bin/env python3
import json
from datetime import datetime
from pathlib import Path

INPUT_FILE = Path(__file__).resolve().parents[1] / "output" / "kali_normalized_risk_events.json"
REPORT_FILE = Path(__file__).resolve().parents[1] / "output" / "kali_schema_validation_report.json"

REQUIRED_TOP_LEVEL_FIELDS = [
    "event_id",
    "timestamp",
    "source_system",
    "event_type",
    "asset",
    "identity",
    "detection",
    "governance",
    "risk",
    "evidence",
    "status",
    "source_event_hash"
]

REQUIRED_ASSET_FIELDS = [
    "asset_id",
    "asset_name",
    "asset_type",
    "asset_criticality",
    "network_zone"
]

REQUIRED_RISK_FIELDS = [
    "risk_category",
    "likelihood_score",
    "impact_score",
    "inherent_risk_score",
    "control_effectiveness_percent",
    "confidence_percent",
    "residual_risk_score",
    "residual_risk_rating",
    "remediation_urgency",
    "risk_rationale"
]

REQUIRED_EVIDENCE_FIELDS = [
    "evidence_id",
    "evidence_type",
    "evidence_reference",
    "collection_date",
    "validator",
    "integrity_notes"
]


def validate_timestamp(value):
    if not value:
        return False

    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def validate_event(event):
    errors = []

    for field in REQUIRED_TOP_LEVEL_FIELDS:
        if field not in event or event[field] in ("", None):
            errors.append(f"missing_top_level_field:{field}")

    for field in REQUIRED_ASSET_FIELDS:
        if field not in event.get("asset", {}) or event["asset"][field] in ("", None):
            errors.append(f"missing_asset_field:{field}")

    for field in REQUIRED_RISK_FIELDS:
        if field not in event.get("risk", {}) or event["risk"][field] in ("", None):
            errors.append(f"missing_risk_field:{field}")

    for field in REQUIRED_EVIDENCE_FIELDS:
        if field not in event.get("evidence", {}) or event["evidence"][field] in ("", None):
            errors.append(f"missing_evidence_field:{field}")

    if not validate_timestamp(event.get("timestamp")):
        errors.append("invalid_timestamp")

    risk = event.get("risk", {})

    for score_field in ["likelihood_score", "impact_score"]:
        value = risk.get(score_field)
        if not isinstance(value, int) or not 1 <= value <= 5:
            errors.append(f"invalid_{score_field}")

    for percentage_field in ["control_effectiveness_percent", "confidence_percent"]:
        value = risk.get(percentage_field)
        if not isinstance(value, (int, float)) or not 0 <= value <= 100:
            errors.append(f"invalid_{percentage_field}")

    if not event.get("governance", {}).get("control_id", "").startswith("LT-"):
        errors.append("invalid_control_id")

    if not event.get("evidence", {}).get("evidence_id", "").startswith("EV-"):
        errors.append("invalid_evidence_id")

    if len(event.get("source_event_hash", "")) != 64:
        errors.append("invalid_source_event_hash")

    return errors


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Missing normalized data: {INPUT_FILE}. Run the normalizer first."
        )

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        events = json.load(file)

    validation_results = []
    valid_count = 0
    invalid_count = 0
    seen_event_ids = set()
    seen_hashes = set()

    for event in events:
        errors = validate_event(event)

        if event.get("event_id") in seen_event_ids:
            errors.append("duplicate_event_id")
        seen_event_ids.add(event.get("event_id"))

        if event.get("source_event_hash") in seen_hashes:
            errors.append("duplicate_source_event_hash")
        seen_hashes.add(event.get("source_event_hash"))

        is_valid = len(errors) == 0

        if is_valid:
            valid_count += 1
        else:
            invalid_count += 1

        validation_results.append({
            "event_id": event.get("event_id", "unknown"),
            "valid": is_valid,
            "errors": errors
        })

    report = {
        "validation_scope": "Domain 4 canonical risk-event schema",
        "input_file": str(INPUT_FILE),
        "total_events": len(events),
        "valid_events": valid_count,
        "invalid_events": invalid_count,
        "validation_results": validation_results,
        "overall_status": "passed" if invalid_count == 0 else "failed"
    }

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print("[+] Canonical schema validation completed")
    print(f"[+] Total events: {report['total_events']}")
    print(f"[+] Valid events: {report['valid_events']}")
    print(f"[+] Invalid events: {report['invalid_events']}")
    print(f"[+] Overall status: {report['overall_status']}")
    print(f"[+] Report written to: {REPORT_FILE}")


if __name__ == "__main__":
    main()
