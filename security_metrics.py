from __future__ import annotations
import argparse
import json
from collections import Counter
from pathlib import Path

def summarize(events: list[dict]) -> dict:
    severity = Counter(event.get('severity', 'unknown') for event in events)
    actions = Counter(event.get('action', 'unspecified') for event in events)
    return {'total_events': len(events), 'by_severity': dict(severity), 'by_action': dict(actions), 'human_review_count': sum(1 for event in events if event.get('action') == 'escalate_for_human_review')}

def main() -> None:
    parser = argparse.ArgumentParser(description='Summarize security events from a JSON array.')
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(json.loads(args.input.read_text())), indent=2, sort_keys=True))

if __name__ == '__main__':
    main()
