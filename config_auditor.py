from __future__ import annotations
import argparse
import json
from pathlib import Path

def audit(config: dict) -> list[dict]:
    findings = []
    if config.get('debug') is True:
        findings.append({'severity': 'medium', 'key': 'debug', 'message': 'Debug mode is enabled'})
    if config.get('bind_address') in {'0.0.0.0', '::'}:
        findings.append({'severity': 'review', 'key': 'bind_address', 'message': 'Service listens on every interface'})
    if config.get('password_authentication') is True:
        findings.append({'severity': 'review', 'key': 'password_authentication', 'message': 'Password authentication is enabled'})
    if config.get('tls_enabled') is False:
        findings.append({'severity': 'high', 'key': 'tls_enabled', 'message': 'Transport encryption is disabled'})
    return findings

def main() -> None:
    parser = argparse.ArgumentParser(description='Audit a JSON service configuration.')
    parser.add_argument('file', type=Path)
    args = parser.parse_args()
    findings = audit(json.loads(args.file.read_text()))
    print(json.dumps({'finding_count': len(findings), 'findings': findings}, indent=2))

if __name__ == '__main__':
    main()
