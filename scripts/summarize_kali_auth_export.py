#!/usr/bin/env python3
import json
from collections import Counter
from pathlib import Path

INPUT_FILE = Path(__file__).resolve().parents[1] / "data" / "raw" / "kali_auth_events.jsonl"
OUTPUT_FILE = Path(__file__).resolve().parents[1] / "data" / "exports" / "kali_auth_export_summary.json"


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Missing input export: {INPUT_FILE}")

    events = []
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                events.append(json.loads(line))

    event_counts = Counter(event["event_type"] for event in events)
    source_ips = Counter(
        event["source_ip"]
        for event in events
        if event.get("source_ip")
    )

    summary = {
        "source_system": "kali_linux",
        "telemetry_type": "authentication_and_privileged_activity",
        "total_events": len(events),
        "event_type_counts": dict(event_counts),
        "top_source_ips": dict(source_ips.most_common(10)),
        "evidence_reference": str(INPUT_FILE),
        "collection_status": "completed"
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    print("[+] Kali authentication export summary")
    print(f"[+] Total events: {summary['total_events']}")
    print(f"[+] Event types: {dict(event_counts)}")
    print(f"[+] Summary written to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
