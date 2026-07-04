import json
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[4]
INPUT_FILE = Path(__file__).resolve().parents[1] / "data" / "sample_telemetry.json"
OUTPUT_FILE = Path(__file__).resolve().parents[1] / "output" / "normalized_risk_events.json"


def severity_to_scores(severity: str) -> tuple[int, int]:
    mapping = {
        "informational": (1, 1),
        "low": (2, 2),
        "medium": (3, 3),
        "high": (4, 4),
        "critical": (5, 5)
    }
    return mapping.get(severity.lower(), (3, 3))


def control_defaults(control_id: str) -> tuple[int, int, float, float, str]:
    defaults = {
        "LT-DET-002": (2, 2, 85, 90, "low"),
        "LT-IAM-001": (2, 5, 80, 85, "medium"),
        "LT-NET-002": (2, 4, 75, 85, "low")
    }
    return defaults.get(control_id, (3, 3, 50, 60, "medium"))


def risk_rating(score: float) -> str:
    if score <= 4:
        return "low"
    if score <= 9:
        return "medium"
    if score <= 16:
        return "high"
    return "critical"


def normalize_event(raw: dict, sequence: int) -> dict:
    control_id = raw.get("control_id", "LT-DET-002")

    if raw["event_type"] == "detection":
        likelihood, impact = severity_to_scores(raw.get("severity", "medium"))
        control_effectiveness = 85
        confidence = 90
        urgency = "low"
    else:
        likelihood, impact, control_effectiveness, confidence, urgency = control_defaults(control_id)

    inherent_risk = likelihood * impact
    residual_risk = round(
        inherent_risk * (1 - control_effectiveness / 100),
        1
    )

    detection = {}
    if raw["event_type"] == "detection":
        detection = {
            "signature": raw.get("signature", "Unknown"),
            "category": raw.get("category", "Unknown"),
            "severity": raw.get("severity", "medium"),
            "mitre_attack": {
                "tactic": "Unknown",
                "technique": "Unknown",
                "technique_id": "Unknown"
            }
        }

    identity = {}
    if raw.get("account"):
        identity = {
            "user_or_account": raw["account"],
            "identity_type": raw.get("identity_type", "unknown"),
            "privilege_tier": raw.get("privilege_tier", "unknown")
        }

    return {
        "event_id": f"RISK-2026-{sequence:06d}",
        "timestamp": raw["timestamp"],
        "source_system": raw["source_system"],
        "event_type": raw["event_type"],
        "asset": {
            "asset_id": raw["asset_id"],
            "asset_name": raw["asset_name"],
            "asset_type": raw["asset_type"],
            "asset_criticality": raw["asset_criticality"],
            "network_zone": raw["network_zone"]
        },
        "identity": identity,
        "detection": detection,
        "governance": {
            "control_id": control_id,
            "framework_mappings": {
                "nist_csf": [],
                "iso_27001": [],
                "cis_controls": [],
                "soc_2": [],
                "pci_dss": []
            },
            "control_status": "validated"
        },
        "risk": {
            "risk_category": "detection" if raw["event_type"] == "detection" else "compliance",
            "likelihood_score": likelihood,
            "impact_score": impact,
            "inherent_risk_score": inherent_risk,
            "control_effectiveness_percent": control_effectiveness,
            "confidence_percent": confidence,
            "residual_risk_score": residual_risk,
            "residual_risk_rating": risk_rating(residual_risk),
            "remediation_urgency": urgency,
            "risk_rationale": raw.get(
                "validation_name",
                "Normalized telemetry event correlated to a Lighthouse Technology control."
            )
        },
        "evidence": {
            "evidence_id": raw["evidence_id"],
            "evidence_type": "script_output",
            "evidence_reference": raw["evidence_reference"],
            "collection_date": datetime.now(timezone.utc).date().isoformat(),
            "validator": "Bassey Solomon Henry",
            "integrity_notes": "Generated from a controlled Task 1 telemetry normalization workflow."
        },
        "status": "validated",
        "notes": f"Source event normalized from {raw['source_system']}."
    }


def main():
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        telemetry = json.load(file)

    normalized_events = [
        normalize_event(event, index)
        for index, event in enumerate(telemetry, start=1)
    ]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(normalized_events, file, indent=2)

    print(f"[+] Input telemetry records: {len(telemetry)}")
    print(f"[+] Normalized risk events: {len(normalized_events)}")
    print(f"[+] Output written to: {OUTPUT_FILE}")

    for event in normalized_events:
        print("=" * 65)
        print(f"Event ID: {event['event_id']}")
        print(f"Source: {event['source_system']}")
        print(f"Control: {event['governance']['control_id']}")
        print(f"Residual risk: {event['risk']['residual_risk_score']} ({event['risk']['residual_risk_rating']})")
        print(f"Evidence: {event['evidence']['evidence_id']}")


if __name__ == "__main__":
    main()
