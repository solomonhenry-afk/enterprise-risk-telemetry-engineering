#!/usr/bin/env python3
import json
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "output" / "kali_enriched_risk_events.json"
OUTPUT_FILE = BASE_DIR / "output" / "kali_framework_coverage_summary.json"


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Missing enriched event file: {INPUT_FILE}. Run Phase D enrichment first."
        )

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        events = json.load(file)

    framework_counts = {
        "nist_csf_2_0": Counter(),
        "iso_27001_2022": Counter(),
        "cis_controls_v8": Counter(),
        "soc_2": Counter(),
        "pci_dss_v4": Counter()
    }

    mitre_techniques = Counter()
    control_ids = Counter()

    for event in events:
        governance = event.get("governance", {})
        mappings = governance.get("framework_mappings", {})

        for framework, controls in mappings.items():
            if framework in framework_counts:
                framework_counts[framework].update(controls)

        mitre = event.get("detection", {}).get("mitre_attack", {})
        technique_id = mitre.get("technique_id")
        if technique_id:
            mitre_techniques[technique_id] += 1

        control_id = governance.get("control_id")
        if control_id:
            control_ids[control_id] += 1

    summary = {
        "source": "kali_enriched_risk_events",
        "total_enriched_events": len(events),
        "framework_control_observations": {
            key: dict(value) for key, value in framework_counts.items()
        },
        "mitre_technique_observations": dict(mitre_techniques),
        "lighthouse_control_observations": dict(control_ids)
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    print("[+] Framework coverage summary created")
    print(f"[+] Total enriched events: {len(events)}")
    print(f"[+] Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
