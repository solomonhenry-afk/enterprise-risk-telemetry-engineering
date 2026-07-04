#!/usr/bin/env python3
import json
import re
from datetime import datetime, timezone
from pathlib import Path

AUTH_LOG_CANDIDATES = [Path("/var/log/auth.log"), Path("/var/log/secure")]
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
OUTPUT_FILE = OUTPUT_DIR / "kali_auth_events.jsonl"

PATTERNS = [
    ("ssh_success", re.compile(r"sshd.*Accepted (?:password|publickey) for (\S+) from (\S+)")),
    ("ssh_failure", re.compile(r"sshd.*Failed password for (?:invalid user )?(\S+) from (\S+)")),
    ("sudo_command", re.compile(r"sudo:.*USER=(\S+).*COMMAND=(.+)")),
    ("sudo_failure", re.compile(r"sudo:.*authentication failure")),
    ("su_session", re.compile(r"su:.*session (opened|closed) for user (\S+)")),
]


def find_auth_log():
    for candidate in AUTH_LOG_CANDIDATES:
        if candidate.exists():
            return candidate
    raise FileNotFoundError("No supported authentication log found.")


def parse_event(line, source_file):
    for event_type, pattern in PATTERNS:
        match = pattern.search(line)
        if not match:
            continue

        event = {
            "timestamp_collected": datetime.now(timezone.utc).isoformat(),
            "source_system": "kali_linux",
            "source_file": str(source_file),
            "event_type": event_type,
            "raw_event": line.strip(),
            "host": "kali-linux",
            "evidence_type": "live_log_export"
        }

        if event_type in ("ssh_success", "ssh_failure"):
            event["account"] = match.group(1)
            event["source_ip"] = match.group(2)

        elif event_type == "sudo_command":
            event["target_account"] = match.group(1)
            event["command"] = match.group(2)

        elif event_type == "su_session":
            event["session_action"] = match.group(1)
            event["target_account"] = match.group(2)

        return event

    return None


def main():
    source_log = find_auth_log()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    collected = []
    with source_log.open("r", encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            event = parse_event(line, source_log)
            if event:
                collected.append(event)

    with OUTPUT_FILE.open("w", encoding="utf-8") as output:
        for event in collected:
            output.write(json.dumps(event) + "\n")

    print(f"[+] Source log: {source_log}")
    print(f"[+] Authentication events collected: {len(collected)}")
    print(f"[+] Export created: {OUTPUT_FILE}")

    for event in collected[-10:]:
        print("-" * 70)
        print(f"Type: {event['event_type']}")
        print(f"Raw: {event['raw_event']}")


if __name__ == "__main__":
    main()
