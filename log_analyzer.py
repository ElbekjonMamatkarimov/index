from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from pathlib import Path

FAILED = re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\S+)")
ACCEPTED = re.compile(r"Accepted \S+ for (?P<user>\S+) from (?P<ip>\S+)")

def analyze(lines: list[str], threshold: int = 5) -> dict:
    failed_ips, failed_users, accepted = Counter(), Counter(), []
    for line in lines:
        if match := FAILED.search(line):
            failed_users[match['user']] += 1
            failed_ips[match['ip']] += 1
        if match := ACCEPTED.search(line):
            accepted.append({'user': match['user'], 'ip': match['ip']})
    return {
        'failed_attempts': sum(failed_ips.values()),
        'accepted_logins': len(accepted),
        'failed_by_ip': dict(failed_ips),
        'failed_by_user': dict(failed_users),
        'suspicious_ips': [
            {'ip': ip, 'failed_attempts': count, 'reason': 'threshold_exceeded'}
            for ip, count in failed_ips.items() if count >= threshold
        ],
    }

def main() -> None:
    parser = argparse.ArgumentParser(description='Analyze OpenSSH authentication logs.')
    parser.add_argument('logfile', type=Path)
    parser.add_argument('--threshold', type=int, default=5)
    args = parser.parse_args()
    print(json.dumps(analyze(args.logfile.read_text(errors='replace').splitlines(), args.threshold), indent=2))

if __name__ == '__main__':
    main()
