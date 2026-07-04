#!/usr/bin/env python3
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

INPUT_FILE = Path(__file__).resolve().parents[1] / "data" / "raw" / "kali_auth_events.jsonl"
OUTPUT_FILE = Path(__file__).resolve().parents[1] / "output" / "kali_normalized_risk_events.json"
REJECT_FILE = Path(__file__).resolve().parents[1] / "output" / "kali_rejected_events.json"


EVENT_MAPPING = {
    "ssh_success": {
        "control_id": "LT-IAM-002",
        "risk_category": "identity",
        "likelihood": 1,
        "impact": 2,
        "control_effectiveness": 80,
        "confidence": 85,
        "urgency": "low",
        "rationale": "Successful SSH authentication recorded from Kali Linux."
    },
    "ssh_failure": {
        "control_id": "LT-IAM-003",
        "risk_category": "identity",
        "likelihood": 3,
        "impact": 3,
        "control_effectiveness": 65,
        "confidence": 85,
        "urgency": "medium",
        "rationale": "Failed SSH authentication may indicate invalid access attempts or credential misuse."
    },
    "sudo_command": {
        "control_id": "LT-IAM-004",
        "risk_category": "privileged_access",
        "likelihood": 2,
        "impact": 4,
        "control_effectiveness": 75,
        "confidence": 90,
        "urgency": "medium",
        "rationale": "Privileged command execution recorded through sudo."
    },
    "sudo_failure": {
        "control_id": "LT-IAM-004",
        "risk_category": "privileged_access",
        "likelihood": 3,
        "impact": 4,
        "control_effectiveness": 70,
        "confidence": 80,
        "urgency": "medium",
        "rationale": "Failed sudo authentication may indicate an unauthorized privilege attempt."
    },
    "su_session": {
        "control_id": "LT-IAM-004",
        "risk_category": "privileged_access",
        "likelihood": 2,
        "impact": 4,
        "control_effectiveness": 75,
        "confidence": 85,
        "urgency": "medium",
        "rationale": "User-switch session activity recorded on Kali Linux."
    }
}


def risk_rating(score):
    if score <= 4:
        return "low"
    if score <= 9:
        return "medium"
    if score <= 16:
        return "high"
    return "critical"


def event_hash(event):
    material = "|".join([
        event.get("event_type", ""),
        event.get("raw_event", ""),
        event.get("source_file", "")
    ])
    return hashlib.sha256(material.encode("utf-8")).hexdigest()


def normalize_event(raw_event, sequence):
    event_type = raw_event.get("event_type")
    mapping = EVENT_MAPPING.get(event_type)

    if not mapping:
        raise ValueError(f"Unsupported event type: {event_type}")

    inherent_risk = mapping["likelihood"] * mapping["impact"]
    residual_risk = round(
        inherent_risk * (1 - mapping["control_effectiveness"] / 100),
        1
    )

    account = raw_event.get("account") or raw_event.get("target_account") or "unknown"

    return {
        "event_id": f"KALI-RISK-{sequence:06d}",
        "timestamp": raw_event.get("timestamp_collected"),
        "source_system": "kali_linux",
        "event_type": "security_telemetry",
        "asset": {
            "asset_id": "KALI-LINUX",
            "asset_name": raw_event.get("host", "kali-linux"),
            "asset_type": "security_workstation",
            "asset_criticality": "medium",
            "network_zone": "security"
        },
        "identity": {
            "user_or_account": account,
            "identity_type": "local_account",
            "privilege_tier": "standard"
        },
        "detection": {
            "signature": event_type,
            "category": "Linux Authentication and Privileged Activity",
            "severity": risk_rating(inherent_risk),
            "mitre_attack": {
                "tactic": "Credential Access",
                "technique": "Valid Accounts",
                "technique_id": "T1078"
            }
        },
        "governance": {
            "control_id": mapping["control_id"],
            "framework_mappings": {
                "nist_csf": ["PR.AA"],
                "iso_27001": ["A.5.15", "A.5.18"],
                "cis_controls": ["5", "6"],
                "soc_2": ["CC6.1"],
                "pci_dss": ["7", "8"]
            },
            "control_status": "observed"
        },
        "risk": {
            "risk_category": mapping["risk_category"],
            "likelihood_score": mapping["likelihood"],
            "impact_score": mapping["impact"],
            "inherent_risk_score": inherent_risk,
            "control_effectiveness_percent": mapping["control_effectiveness"],
            "confidence_percent": mapping["confidence"],
            "residual_risk_score": residual_risk,
            "residual_risk_rating": risk_rating(residual_risk),
            "remediation_urgency": mapping["urgency"],
            "risk_rationale": mapping["rationale"]
        },
        "evidence": {
            "evidence_id": f"EV-KALI-AUTH-{sequence:04d}",
            "evidence_type": "live_log_export",
            "evidence_reference": raw_event.get("source_file"),
            "collection_date": datetime.now(timezone.utc).date().isoformat(),
            "validator": "Bassey Solomon Henry",
            "integrity_notes": "Normalized from live Kali Linux authentication telemetry."
        },
        "status": "normalized",
        "source_event_hash": event_hash(raw_event),
        "raw_event": raw_event.get("raw_event"),
        "notes": "Generated during Domain 4 Task 1 Phase C."
    }


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Missing Phase B export: {INPUT_FILE}. Run the collector first."
        )

    normalized_events = []
    rejected_events = []
    seen_hashes = set()

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                raw_event = json.loads(line)
                source_hash = event_hash(raw_event)

                if source_hash in seen_hashes:
                    rejected_events.append({
                        "line_number": line_number,
                        "reason": "duplicate_source_event",
                        "event": raw_event
                    })
                    continue

                seen_hashes.add(source_hash)
                normalized_events.append(
                    normalize_event(raw_event, len(normalized_events) + 1)
                )

            except Exception as error:
                rejected_events.append({
                    "line_number": line_number,
                    "reason": str(error),
                    "raw_line": line
                })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(normalized_events, file, indent=2)

    with REJECT_FILE.open("w", encoding="utf-8") as file:
        json.dump(rejected_events, file, indent=2)

    print(f"[+] Raw events processed: {len(normalized_events) + len(rejected_events)}")
    print(f"[+] Normalized events: {len(normalized_events)}")
    print(f"[+] Rejected or duplicate events: {len(rejected_events)}")
    print(f"[+] Normalized output: {OUTPUT_FILE}")
    print(f"[+] Rejection output: {REJECT_FILE}")


if __name__ == "__main__":
    main()
