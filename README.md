# Elbekjon’s cybersecurity and AI automation portfolio

I am Mamatkarimov Elbekjon, a student from Jizzakh, Uzbekistan, learning cybersecurity, Python, AI automation, and practical security workflows.

This public portfolio contains six small, explainable products:

1. `log_analyzer.py` — parses OpenSSH authentication lines and flags repeated failures.
2. `lab_readiness.py` — checks local memory, disk, operating system, and Python information before a lab.
3. `event_triage.py` — applies transparent rules to a security event and recommends human review when signals combine.
4. `phishing_url_checker.py` — performs a local pre-check for risky URL patterns without visiting the URL.
5. `incident_reporter.py` — turns structured incident data into a consistent Markdown report.
6. `security_metrics.py` — summarizes alert severity, actions, and human-review volume from JSON data.

## Run the products

```bash
python3 log_analyzer.py sample_auth.log --threshold 5
python3 lab_readiness.py
python3 event_triage.py sample_event.json
python3 phishing_url_checker.py https://example.com/login
python3 incident_reporter.py sample_incident.json
python3 security_metrics.py sample_alerts.json
python3 -m unittest discover -s tests
```

## Design principles

The projects are deliberately understandable and safe. They do not scan networks, visit submitted URLs, block traffic, install software, change system settings, or replace human investigation. They are learning products that show how I am turning cybersecurity and AI-automation concepts into tested tools.
