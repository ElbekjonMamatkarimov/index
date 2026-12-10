from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

PATTERNS = {
    'github_token_like': re.compile(r'gh[pousr]_[A-Za-z0-9_]{20,}'),
    'aws_access_key_like': re.compile(r'AKIA[0-9A-Z]{16}'),
    'private_key_header': re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    'generic_secret_assignment': re.compile(r'(?i)(password|secret|token|api[_-]?key)\s*[:=]\s*[^\s]{8,}'),
}

def scan_text(text: str) -> list[dict]:
    findings = []
    for kind, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            findings.append({'type': kind, 'start': match.start(), 'preview': '[redacted]'})
    return findings

def main() -> None:
    parser = argparse.ArgumentParser(description='Find likely secrets without printing their values.')
    parser.add_argument('file', type=Path)
    args = parser.parse_args()
    findings = scan_text(args.file.read_text(errors='replace'))
    print(json.dumps({'file': str(args.file), 'finding_count': len(findings), 'findings': findings}, indent=2))

if __name__ == '__main__':
    main()
