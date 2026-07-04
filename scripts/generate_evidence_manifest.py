#!/usr/bin/env python3
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

ARTIFACTS = [
    "data/raw/kali_auth.log",
    "output/kali_normalized_risk_events.json",
    "output/kali_schema_validation_report.json",
    "output/kali_enriched_risk_events.json",
    "output/kali_enrichment_report.json",
    "output/kali_framework_coverage_summary.json",
    "output/enterprise_risk_register.csv",
    "output/evidence_register.csv",
    "output/control_status_summary.json",
    "output/governance_output_report.json",
    "output/TASK-1-EXECUTIVE-GOVERNANCE-SUMMARY.md",
    "docs/PHASE-A-SOURCE-INVENTORY.md",
    "docs/PHASE-B-TELEMETRY-COLLECTION.md",
    "docs/PHASE-C-NORMALIZATION-SCHEMA-VALIDATION.md",
    "docs/PHASE-D-ENRICHMENT.md",
    "docs/PHASE-E-RISK-SCORING-EVIDENCE-GOVERNANCE-OUTPUTS.md"
]

OUTPUT_FILE = BASE_DIR / "output" / "task1_evidence_manifest.json"


def sha256_file(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            digest.update(chunk)

    return digest.hexdigest()


def classify_artifact(relative_path):
    if relative_path.startswith("data/raw/"):
        return "source_telemetry"
    if relative_path.startswith("output/"):
        return "generated_governance_output"
    if relative_path.startswith("docs/"):
        return "engineering_documentation"
    return "other"


def main():
    records = []
    missing_artifacts = []

    for relative_path in ARTIFACTS:
        artifact_path = BASE_DIR / relative_path

        if not artifact_path.exists():
            missing_artifacts.append(relative_path)
            continue

        records.append({
            "evidence_id": f"T1-EVID-{len(records) + 1:03d}",
            "artifact_path": relative_path,
            "artifact_type": classify_artifact(relative_path),
            "file_name": artifact_path.name,
            "file_size_bytes": artifact_path.stat().st_size,
            "sha256": sha256_file(artifact_path),
            "collection_timestamp": datetime.now(timezone.utc).isoformat(),
            "collection_method": "Task 1 automated evidence manifest generation",
            "integrity_status": "verified",
            "retention_classification": "portfolio_evidence"
        })

    manifest = {
        "manifest_name": "Task 1 Enterprise Risk Telemetry Engineering Evidence Manifest",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "Domain 4 — Enterprise GRC Intelligence, Risk Analytics & Cyber Resilience Engineering",
        "task": "Task 1 — Enterprise Risk Telemetry Engineering",
        "evidence_records": records,
        "artifact_count": len(records),
        "missing_artifacts": missing_artifacts,
        "manifest_status": "complete" if not missing_artifacts else "partial"
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=2)

    print("[+] Evidence manifest generated")
    print(f"[+] Evidence records: {len(records)}")
    print(f"[+] Missing artifacts: {len(missing_artifacts)}")
    print(f"[+] Output: {OUTPUT_FILE}")

    if missing_artifacts:
        print("\n[!] Missing artifacts:")
        for item in missing_artifacts:
            print(f"    - {item}")


if __name__ == "__main__":
    main()
