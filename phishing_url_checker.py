from __future__ import annotations
import argparse
import json
from urllib.parse import urlparse

SUSPICIOUS_WORDS = {'login', 'verify', 'secure', 'account', 'password', 'wallet', 'update'}

def inspect_url(value: str) -> dict:
    parsed = urlparse(value)
    reasons: list[str] = []
    host = (parsed.hostname or '').lower()
    if parsed.scheme != 'https':
        reasons.append('not_https')
    if not host:
        reasons.append('missing_hostname')
    if host.replace('.', '').isdigit():
        reasons.append('numeric_host')
    if 'xn--' in host:
        reasons.append('punycode_host')
    if parsed.username or parsed.password:
        reasons.append('embedded_credentials')
    if any(word in (parsed.path + '?' + parsed.query).lower() for word in SUSPICIOUS_WORDS):
        reasons.append('sensitive_keyword_in_path_or_query')
    return {'url': value, 'host': host, 'risk': 'review' if reasons else 'low', 'reasons': reasons}

def main() -> None:
    parser = argparse.ArgumentParser(description='Perform a local, explainable phishing-URL pre-check.')
    parser.add_argument('url')
    args = parser.parse_args()
    print(json.dumps(inspect_url(args.url), indent=2))

if __name__ == '__main__':
    main()
