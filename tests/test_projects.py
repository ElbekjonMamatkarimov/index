import json
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parents[1]))
from log_analyzer import analyze
from lab_readiness import run_checks
from event_triage import triage

class PortfolioTests(unittest.TestCase):
    def test_log_analyzer_flags_repeated_failures(self):
        result = analyze(['Failed password for admin from 192.0.2.10'] * 3, threshold=3)
        self.assertEqual(result['suspicious_ips'][0]['ip'], '192.0.2.10')

    def test_lab_checks_are_read_only(self):
        names = {item['name'] for item in run_checks(0, 0)}
        self.assertTrue({'operating_system', 'memory', 'disk', 'python'} <= names)

    def test_triage_explains_high_signal(self):
        result = triage({'failed_attempts': 12, 'source_reputation': 'high_risk'})
        self.assertEqual(result['action'], 'escalate_for_human_review')
        self.assertEqual(len(result['reasons']), 2)

if __name__ == '__main__':
    unittest.main()
