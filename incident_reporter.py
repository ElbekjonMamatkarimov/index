from __future__ import annotations
import argparse
import json
from pathlib import Path

def render_report(incident: dict) -> str:
    indicators = incident.get('indicators', [])
    timeline = incident.get('timeline', [])
    lines = [f"# Incident report: {incident.get('title', 'Untitled incident')}", '', f"- **Severity:** {incident.get('severity', 'unknown')}", f"- **Status:** {incident.get('status', 'open')}", f"- **Owner:** {incident.get('owner', 'unassigned')}", '', '## Summary', '', incident.get('summary', 'No summary provided.'), '', '## Indicators', '']
    lines += [f'- `{item}`' for item in indicators] or ['- None recorded.']
    lines += ['', '## Timeline', '']
    lines += [f"- **{entry.get('time', 'unknown')}** — {entry.get('event', 'unspecified')}" for entry in timeline] or ['- No events recorded.']
    lines += ['', '## Next actions', '', '- Preserve relevant logs and evidence.', '- Validate the scope with a human reviewer.', '- Record containment and recovery decisions.', '']
    return '\n'.join(lines)

def main() -> None:
    parser = argparse.ArgumentParser(description='Turn incident JSON into a consistent Markdown report.')
    parser.add_argument('input', type=Path)
    parser.add_argument('-o', '--output', type=Path)
    args = parser.parse_args()
    report = render_report(json.loads(args.input.read_text()))
    if args.output:
        args.output.write_text(report)
    else:
        print(report)

if __name__ == '__main__':
    main()
