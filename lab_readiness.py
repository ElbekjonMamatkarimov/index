from __future__ import annotations
import argparse
import json
import os
import platform
import shutil

def run_checks(min_free_gb: float = 20.0, min_memory_gb: float = 8.0) -> list[dict]:
    checks = [{'name': 'operating_system', 'status': 'info', 'detail': platform.platform()}]
    try:
        memory_gb = os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_PHYS_PAGES') / 1024**3
        checks.append({'name': 'memory', 'status': 'pass' if memory_gb >= min_memory_gb else 'warn', 'detail': f'{memory_gb:.1f} GiB detected'})
    except (AttributeError, ValueError, OSError):
        checks.append({'name': 'memory', 'status': 'unknown', 'detail': 'Memory was not readable on this platform'})
    free_gb = shutil.disk_usage(os.getcwd()).free / 1024**3
    checks.append({'name': 'disk', 'status': 'pass' if free_gb >= min_free_gb else 'warn', 'detail': f'{free_gb:.1f} GiB free'})
    checks.append({'name': 'python', 'status': 'pass', 'detail': platform.python_version()})
    return checks

def main() -> None:
    parser = argparse.ArgumentParser(description='Check readiness for a local cybersecurity lab.')
    parser.add_argument('--min-free-gb', type=float, default=20.0)
    parser.add_argument('--min-memory-gb', type=float, default=8.0)
    args = parser.parse_args()
    print(json.dumps({'checks': run_checks(args.min_free_gb, args.min_memory_gb)}, indent=2))

if __name__ == '__main__':
    main()
