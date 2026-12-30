"""Offline check of public-client discovery and Claude tool metadata."""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit


def check(issuer, catalog):
    routes, issues = [], []
    methods = issuer.get('token_endpoint_auth_methods_supported')
    if (issuer.get('client_id_metadata_document_supported') is True
            and isinstance(methods, list) and 'none' in methods):
        routes.append('public CIMD')
    registration = issuer.get('registration_endpoint')
    if isinstance(registration, str):
        url = urlsplit(registration)
        if url.scheme == 'https' and url.hostname and url.username is None and not url.fragment:
            routes.append('DCR')
    if not routes:
        issues.append('No automatic public-client route detected. Review manual options.')
    result = catalog.get('result', catalog)
    if not isinstance(result, dict) or not isinstance(result.get('tools'), list) or not result['tools']:
        return routes, issues + ['Missing tool catalog']
    if result.get('nextCursor'):
        issues.append('Incomplete catalog. Combine all pages first.')
    for i, tool in enumerate(result['tools'], 1):
        if not isinstance(tool, dict):
            issues.append(f'Tool {i} is malformed')
            continue
        title = tool.get('title')
        hints = tool.get('annotations')
        if not isinstance(title, str) or not title.strip():
            issues.append(f'Tool {i} needs a title')
        if not isinstance(hints, dict) or not any(
                isinstance(hints.get(key), bool) for key in ('readOnlyHint', 'destructiveHint')):
            issues.append(f'Tool {i} needs a boolean read or destructive hint')
    return routes, issues


def main(paths):
    if len(paths) != 2:
        raise SystemExit('Usage: python3 claude_check.py issuer.json tools.json')
    try:
        data = [json.loads(Path(path).read_text(encoding='utf8')) for path in paths]
        if not all(isinstance(item, dict) for item in data):
            raise ValueError
        routes, issues = check(*data)
    except (ValueError, OSError):
        raise SystemExit('Expected two readable JSON objects with valid metadata') from None
    print('Discovery signals:', ', '.join(routes) or 'none')
    for issue in issues:
        print(issue)
    return int(bool(issues))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
