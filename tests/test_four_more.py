import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
from secret_hygiene_scanner import scan_text
from config_auditor import audit
from ioc_normalizer import normalize
from security_playbook import playbook

def test_secret_scanner_redacts_findings():
    result = scan_text('API_KEY=training-placeholder-12345678')
    assert result and result[0]['preview'] == '[redacted]'

def test_config_auditor_finds_tls_issue():
    findings = audit({'tls_enabled': False})
    assert findings[0]['severity'] == 'high'

def test_ioc_normalizer_deduplicates():
    result = normalize(['192.0.2.10', '192.0.2.10'])
    assert len(result) == 1 and result[0]['type'] == 'ipv4'

def test_playbook_requires_human_approval():
    result = playbook('high')
    assert result['requires_human_approval'] is True
    assert 'isolate only with human approval' in result['actions']
