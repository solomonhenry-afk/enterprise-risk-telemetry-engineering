#!/usr/bin/env python3
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "output" / "kali_normalized_risk_events.json"
REFERENCE_FILE = BASE_DIR / "data" / "reference" / "enrichment_reference.json"
OUTPUT_FILE = BASE_DIR / "output" / "kali_enriched_risk_events.json"
REPORT_FILE = BASE_DIR / "output" / "kali_enrichment_report.json"


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def calculate_confidence(asset_found, identity_found, event_mapping_found):
    matched = sum([asset_found, identity_found, event_mapping_found])
    return round((matched / 3) * 100, 1)


def enrich_event(event, reference):
    enriched = dict(event)

    asset_id = event.get("asset", {}).get("asset_id", "unknown")
    account = event.get("identity", {}).get("user_or_account", "unknown")
    signature = event.get("detection", {}).get("signature", "unknown")

    asset_profile = reference["assets"].get(asset_id)
    identity_profile = reference["identity_profiles"].get(
        account,
        reference["identity_profiles"]["unknown"]
    )
    event_profile = reference["event_enrichment"].get(signature)

    asset_found = asset_profile is not None
    identity_found = account in reference["identity_profiles"]
    event_mapping_found = event_profile is not None

    enriched["asset"]["governance_context"] = (
        asset_profile if asset_profile else {
            "asset_owner": "unassigned",
            "business_service": "unmapped",
            "data_classification": "unknown",
            "asset_risk_notes": "Asset profile requires enrichment."
        }
    )

    enriched["identity"]["governance_context"] = identity_profile

    if event_profile:
        enriched["detection"]["mitre_attack"] = event_profile["mitre_attack"]
        enriched["governance"]["framework_mappings"] = event_profile["framework_controls"]
        enriched["governance"]["control_objective"] = event_profile["control_objective"]

    enrichment_confidence = calculate_confidence(
        asset_found,
        identity_found,
        event_mapping_found
    )

    enriched["enrichment"] = {
        "enrichment_timestamp": datetime.now(timezone.utc).isoformat(),
        "asset_profile_matched": asset_found,
        "identity_profile_matched": identity_found,
        "event_mapping_matched": event_mapping_found,
        "enrichment_confidence_percent": enrichment_confidence,
        "enrichment_status": "complete" if enrichment_confidence == 100 else "partial",
        "enrichment_notes": (
            "Asset, identity, MITRE ATT&CK, and framework control context "
            "applied during Task 1 Phase D."
        )
    }

    return enriched


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Missing normalized event file: {INPUT_FILE}. Complete Phase C first."
        )

    if not REFERENCE_FILE.exists():
        raise FileNotFoundError(
            f"Missing enrichment reference file: {REFERENCE_FILE}"
        )

    events = load_json(INPUT_FILE)
    reference = load_json(REFERENCE_FILE)

    enriched_events = [enrich_event(event, reference) for event in events]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(enriched_events, file, indent=2)

    complete = sum(
        1 for event in enriched_events
        if event["enrichment"]["enrichment_status"] == "complete"
    )

    report = {
        "phase": "Task 1 Phase D",
        "input_events": len(events),
        "enriched_events": len(enriched_events),
        "complete_enrichment": complete,
        "partial_enrichment": len(enriched_events) - complete,
        "reference_file": str(REFERENCE_FILE),
        "output_file": str(OUTPUT_FILE),
        "status": "completed"
    }

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print("[+] Phase D enrichment completed")
    print(f"[+] Input events: {report['input_events']}")
    print(f"[+] Enriched events: {report['enriched_events']}")
    print(f"[+] Complete enrichment: {report['complete_enrichment']}")
    print(f"[+] Partial enrichment: {report['partial_enrichment']}")
    print(f"[+] Output: {OUTPUT_FILE}")
    print(f"[+] Report: {REPORT_FILE}")


if __name__ == "__main__":
    main()
