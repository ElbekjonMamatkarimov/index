# Elbekjon’s cybersecurity and AI automation portfolio

I am Mamatkarimov Elbekjon, a student from Jizzakh, Uzbekistan, learning cybersecurity, Python, AI automation, and practical security workflows.

This repository contains three small, explainable projects built for safe learning:

- `log_analyzer.py` parses OpenSSH authentication lines and flags repeated failures.
- `lab_readiness.py` checks local memory, disk, operating system, and Python information before starting a lab.
- `event_triage.py` applies transparent rules to a security event and recommends a human-review action.

## Run the projects

```bash
python3 log_analyzer.py sample_auth.log --threshold 5
python3 lab_readiness.py
python3 event_triage.py sample_event.json
python3 -m unittest discover -s tests
```

These tools are intentionally safe and educational. They do not scan networks, block traffic, install software, change system settings, or replace human investigation.

## Learning goal

I am building a foundation for cybersecurity and AI automation through projects that are understandable, testable, and useful for documenting progress.
