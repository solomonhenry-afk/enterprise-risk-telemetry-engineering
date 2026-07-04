#!/usr/bin/env python3
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

MANIFEST_FILE = BASE_DIR / "output" / "task1_evidence_manifest.json"
QUALITY_FILE = BASE_DIR / "output" / "task1_data_quality_report.json"
SUMMARY_FILE = BASE_DIR / "output" / "TASK-1-EVIDENCE-AND-DATA-QUALITY-SUMMARY.md"


def main():
    with MANIFEST_FILE.open("r", encoding="utf-8") as file:
        manifest = json.load(file)

    with QUALITY_FILE.open("r", encoding="utf-8") as file:
        quality = json.load(file)

    lines = [
        "# Task 1 Evidence and Data-Quality Summary",
        "",
        f"**Generated:** {datetime.now(timezone.utc).isoformat()}",
        "",
        "## Evidence Integrity",
        "",
        f"- Evidence artifacts inventoried: **{manifest.get('artifact_count', 0)}**",
        f"- Missing artifacts: **{len(manifest.get('missing_artifacts', []))}**",
        f"- Manifest status: **{manifest.get('manifest_status', 'unknown')}**",
        "- Integrity method: **SHA-256 file hashing**",
        "",
        "## Data Quality",
        "",
        f"- Quality score: **{quality.get('quality_score_percent', 0)}%**",
        f"- Validation status: **{quality.get('status', 'unknown')}**",
        f"- Normalized events validated: **{quality.get('summary', {}).get('normalized_events', 0)}**",
        f"- Enriched events validated: **{quality.get('summary', {}).get('enriched_events', 0)}**",
        f"- Risk-register records validated: **{quality.get('summary', {}).get('risk_register_rows', 0)}**",
        f"- Evidence-register records validated: **{quality.get('summary', {}).get('evidence_register_rows', 0)}**",
        "",
        "## Controls Validated",
        ""
    ]

    for check, passed in quality.get("quality_checks", {}).items():
        status = "PASS" if passed else "REVIEW"
        lines.append(f"- **{status}** — `{check}`")

    lines.extend([
        "",
        "## Assurance Statement",
        "",
        "Task 1 artifacts are governed through evidence hashing, manifest generation, field-completeness checks, unique-event validation, and lineage checks from normalized telemetry through enriched events, risk records, and evidence records."
    ])

    with SUMMARY_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

    print(f"[+] Phase F summary created: {SUMMARY_FILE}")


if __name__ == "__main__":
    main()
