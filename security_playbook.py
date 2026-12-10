from __future__ import annotations
import argparse
import json

def playbook(severity: str) -> dict:
    severity = severity.lower()
    common = ['preserve relevant logs', 'record decisions and timestamps', 'validate scope with a human reviewer']
    if severity == 'high':
        actions = ['pause automated changes', 'escalate to an authorized responder', 'isolate only with human approval'] + common
    elif severity == 'medium':
        actions = ['collect more context', 'check related authentication events'] + common
    else:
        actions = ['record the event', 'continue monitoring'] + common
    return {'severity': severity, 'requires_human_approval': True, 'actions': actions}

def main() -> None:
    parser = argparse.ArgumentParser(description='Generate a safe, human-approved response checklist.')
    parser.add_argument('severity', choices=['low', 'medium', 'high'])
    args = parser.parse_args()
    print(json.dumps(playbook(args.severity), indent=2))

if __name__ == '__main__':
    main()
