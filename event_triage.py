from __future__ import annotations
import argparse
import json
from pathlib import Path

def triage(event: dict) -> dict:
    reasons = []
    if event.get('failed_attempts', 0) >= 10:
        reasons.append('many_failed_attempts')
    if event.get('source_reputation') == 'high_risk':
        reasons.append('high_risk_source')
    if event.get('privileged_account') is True:
        reasons.append('privileged_account')
    if len(reasons) >= 2:
        return {'severity': 'high', 'action': 'escalate_for_human_review', 'reasons': reasons}
    if reasons:
        return {'severity': 'medium', 'action': 'collect_more_context', 'reasons': reasons}
    return {'severity': 'low', 'action': 'record_and_monitor', 'reasons': ['no_high_confidence_signal']}

def main() -> None:
    parser = argparse.ArgumentParser(description='Apply transparent rules to a security event JSON file.')
    parser.add_argument('event', type=Path)
    args = parser.parse_args()
    print(json.dumps(triage(json.loads(args.event.read_text())), indent=2))

if __name__ == '__main__':
    main()
