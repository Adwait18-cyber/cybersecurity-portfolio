"""Analyse synthetic authentication logs for repeated failed-login patterns.

Expected log format:
2026-01-01T09:00:00Z user=alex ip=192.0.2.10 status=FAIL
2026-01-01T09:01:00Z user=alex ip=192.0.2.10 status=SUCCESS

The example IP addresses use documentation-only ranges.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import re

LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\S+)\s+user=(?P<user>\S+)\s+"
    r"ip=(?P<ip>\S+)\s+status=(?P<status>SUCCESS|FAIL)$"
)

@dataclass(frozen=True)
class AuthEvent:
    timestamp: str
    user: str
    ip: str
    status: str

def parse_line(line: str) -> AuthEvent | None:
    """Parse one well-formed event; return None for malformed lines."""
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None
    return AuthEvent(**match.groupdict())

def load_events(path: str | Path) -> tuple[list[AuthEvent], int]:
    """Load events and return (valid_events, malformed_line_count)."""
    events: list[AuthEvent] = []
    malformed = 0
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        event = parse_line(line)
        if event is None:
            malformed += 1
        else:
            events.append(event)
    return events, malformed

def detect_repeated_failures(
    events: list[AuthEvent], threshold: int = 3
) -> list[dict[str, str | int]]:
    """Flag user/IP pairs with at least threshold failed events.

    This simple educational detector counts the whole input file; it does not
    implement time windows, geo-location, or production alerting.
    """
    if threshold < 1:
        raise ValueError("threshold must be at least 1")
    failures = Counter(
        (event.user, event.ip)
        for event in events
        if event.status == "FAIL"
    )
    return [
        {"user": user, "ip": ip, "failed_attempts": count}
        for (user, ip), count in sorted(failures.items())
        if count >= threshold
    ]

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Path to a sample log file")
    parser.add_argument("--threshold", type=int, default=3)
    args = parser.parse_args()
    events, malformed = load_events(args.input)
    alerts = detect_repeated_failures(events, args.threshold)
    print(f"Events parsed: {len(events)}")
    print(f"Malformed lines skipped: {malformed}")
    print(f"Threshold: {args.threshold}")
    if not alerts:
        print("No repeated-failure patterns found.")
    for alert in alerts:
        print(
            f"ALERT user={alert['user']} ip={alert['ip']} "
            f"failed_attempts={alert['failed_attempts']}"
        )

if __name__ == "__main__":
    main()
