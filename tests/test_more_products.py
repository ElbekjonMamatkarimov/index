import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
from phishing_url_checker import inspect_url
from incident_reporter import render_report
from security_metrics import summarize

def test_url_checker_flags_plain_http_and_keywords():
    result = inspect_url('http://example.test/login')
    assert result['risk'] == 'review'
    assert 'not_https' in result['reasons']

def test_incident_report_contains_evidence_sections():
    report = render_report({'title': 'Demo', 'summary': 'Example', 'indicators': ['192.0.2.1']})
    assert '# Incident report: Demo' in report
    assert '## Indicators' in report

def test_metrics_counts_review_events():
    result = summarize([{'severity': 'high', 'action': 'escalate_for_human_review'}, {'severity': 'low', 'action': 'record_and_monitor'}])
    assert result['total_events'] == 2
    assert result['human_review_count'] == 1
