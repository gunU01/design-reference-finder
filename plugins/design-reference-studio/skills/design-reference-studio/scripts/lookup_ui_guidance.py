#!/usr/bin/env python3
"""Bounded, optional UI UX Pro Max lookup; never installs or persists anything."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

DOMAINS = ('ux', 'product', 'style', 'color', 'typography')


def candidates():
    home = Path.home()
    code = Path(os.environ.get('CODEX_HOME', home / '.codex'))
    return [Path.cwd()/'.agents/skills/ui-ux-pro-max',
            Path.cwd()/'.codex/skills/ui-ux-pro-max',
            home/'.agents/skills/ui-ux-pro-max', code/'skills/ui-ux-pro-max']


def lookup(query, domain='ux', skill_dir=None, timeout=15, roots=None):
    result = {'status': 'error', 'domain': domain, 'evidence': 'local_guidance', 'results': []}

    def failure(reason, status='error'):
        return dict(result, status=status, reason=reason)

    if not isinstance(query, str) or not query.strip() or len(query) > 400 or '\x00' in query:
        return failure('invalid_query')
    if domain not in DOMAINS:
        return failure('invalid_domain')
    paths = [Path(skill_dir)] if skill_dir is not None else (candidates() if roots is None else roots)
    root = next((Path(p).resolve() for p in paths if (Path(p)/'scripts/search.py').is_file()), None)
    if root is None:
        return failure('dependency_missing', 'unavailable')
    result['source'] = str(root/'scripts/search.py')
    command = [sys.executable, str(root/'scripts/search.py'), query,
               '--domain', domain, '--max-results', '3', '--json']
    try:
        completed = subprocess.run(command, cwd=str(root), capture_output=True,
                                   text=True, encoding='utf-8', timeout=timeout)
    except subprocess.TimeoutExpired:
        return failure('timeout')
    except (OSError, UnicodeError):
        return failure('backend_failed')
    if completed.returncode:
        return failure('backend_failed')
    if len(completed.stdout) > 1_000_000:
        return failure('response_too_large')
    try:
        data = json.loads(completed.stdout)
    except (ValueError, RecursionError):
        return failure('invalid_response')
    if not isinstance(data, dict):
        return failure('invalid_response')
    if data.get('error'):
        return failure('backend_error')
    if data.get('domain') != domain:
        return failure('domain_mismatch')
    rows = data.get('results')
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        return failure('invalid_response')
    if not rows:
        return failure('no_results', 'empty')
    clean = []
    truncated = len(rows) > 3
    for row in rows[:3]:
        entry = {}
        truncated |= len(row) > 8
        for key, value in list(row.items())[:8]:
            if not isinstance(value, (str, int, float, bool, type(None))):
                return failure('invalid_response')
            key, value = str(key), str(value)
            truncated |= len(key) > 80 or len(value) > 300
            entry[key[:80]] = value[:300]
        clean.append(entry)
    return dict(result, status='ok', results=clean, truncated=bool(truncated))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', help='One non-sensitive design concern, up to 400 characters')
    parser.add_argument('--domain', choices=DOMAINS, default='ux')
    parser.add_argument('--skill-dir', type=Path, help='Known installed UI UX Pro Max skill directory')
    args = parser.parse_args()
    print(json.dumps(lookup(args.query, args.domain, args.skill_dir), ensure_ascii=False))
    # Missing/failed optional guidance must not block the main research workflow.
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
