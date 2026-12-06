#!/usr/bin/env python3
"""Auth / firewall log analyser — flags brute-force patterns.

Parses sshd-style 'Failed password' lines and UFW-style DENY lines from a
log file you supply, aggregates by source IP, and flags sources at or
above a configurable failure threshold. Read-only: it never blocks,
modifies, or contacts anything. Stdlib only.
"""
import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass

FAILED_RE = re.compile(
    r"Failed password for (?:invalid user )?\S+ from "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) port \d+"
)
DENY_RE = re.compile(r"SRC=(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\b.*DPT=(?P<dpt>\d+)")


@dataclass
class Finding:
    ip: str
    failed_logins: int
    denied_connections: int
    flagged: bool


def analyse_lines(lines, threshold: int = 5):
    if threshold < 1:
        raise ValueError("threshold must be >= 1")
    failed, denied = Counter(), Counter()
    for line in lines:
        m = FAILED_RE.search(line)
        if m:
            failed[m.group("ip")] += 1
            continue
        m = DENY_RE.search(line)
        if m:
            denied[m.group("ip")] += 1
    ips = sorted(set(failed) | set(denied))
    return [
        Finding(ip=ip, failed_logins=failed[ip], denied_connections=denied[ip],
                flagged=failed[ip] >= threshold)
        for ip in ips
    ]


def analyse_file(path, threshold: int = 5):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return analyse_lines(fh, threshold=threshold)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("logfile")
    p.add_argument("--threshold", type=int, default=5)
    args = p.parse_args(argv)
    try:
        findings = analyse_file(args.logfile, threshold=args.threshold)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    for f in findings:
        mark = "  <-- FLAGGED: possible brute-force" if f.flagged else ""
        print(f"{f.ip}: failed_logins={f.failed_logins} denied={f.denied_connections}{mark}")
    if not findings:
        print("No failed-login or denied-connection events found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
