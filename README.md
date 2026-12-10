# Elbekjon’s cybersecurity and AI automation portfolio

I am Mamatkarimov Elbekjon, a student from Jizzakh, Uzbekistan, learning cybersecurity, Python, AI automation, and practical security workflows.

This public portfolio contains ten small, explainable products:

1. `log_analyzer.py` — parses OpenSSH authentication lines and flags repeated failures.
2. `lab_readiness.py` — checks local memory, disk, operating system, and Python information before a lab.
3. `event_triage.py` — applies transparent rules to security events and recommends human review.
4. `phishing_url_checker.py` — performs a local pre-check for risky URL patterns without visiting the URL.
5. `incident_reporter.py` — turns structured incident data into a consistent Markdown report.
6. `security_metrics.py` — summarizes alert severity, actions, and human-review volume from JSON data.
7. `secret_hygiene_scanner.py` — detects likely credential patterns while redacting values from output.
8. `config_auditor.py` — audits JSON service settings for common security weaknesses.
9. `ioc_normalizer.py` — normalizes and deduplicates defensive indicators without external lookups.
10. `security_playbook.py` — generates response checklists that require human approval for disruptive actions.

## Run the products

```bash
python3 log_analyzer.py sample_auth.log --threshold 5
python3 lab_readiness.py
python3 event_triage.py sample_event.json
python3 phishing_url_checker.py https://example.com/login
python3 incident_reporter.py sample_incident.json
python3 security_metrics.py sample_alerts.json
python3 secret_hygiene_scanner.py sample_secrets.txt
python3 config_auditor.py sample_config.json
python3 ioc_normalizer.py sample_iocs.txt
python3 security_playbook.py high
python3 -m unittest discover -s tests
```

## Design principles

The projects are deliberately understandable and safe. They do not scan networks, visit submitted URLs, block traffic, install software, change system settings, or replace human investigation. They show how I am turning cybersecurity and AI-automation concepts into tested tools with clear limits and human approval gates.
