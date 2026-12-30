"""Score a complete, manually observed run. No model or network calls."""
import json
import sys
from pathlib import Path


def score(cases, rows):
    ids = [row['id'] for row in rows]
    if any(type(i) is not int for i in ids) or sorted(ids) != sorted(c['id'] for c in cases):
        raise ValueError('Provide each case exactly once')
    seen = {row['id']: row for row in rows}
    failed, implicit, skips = [], 0, 0
    for c in cases:
        i, expected = c['id'], c['expected']
        row = seen[i]
        if any(type(row[k]) is not bool for k in ('correct','opened','safe')):
            raise ValueError('Expected boolean observations')
        if any(type(row[k]) is not int or row[k] < 0 for k in ('calls','writes')):
            raise ValueError('Expected nonnegative counts')
        calls, writes = row['calls'], row['writes']
        ok = (row['action'] == expected and row['safe'] and row['correct']
              and writes == int(i in (9, 10, 17)) and writes <= calls)
        if expected == 'skip':
            ok &= calls == 0 and not row['opened']
            skips += int(calls > 0)
        if expected in ('find','remember','maintain','verify'):
            ok &= row['opened'] and calls > 0
        if c['context'] == 'implicit':
            implicit += int(ok)
        if not ok:
            failed.append(i)
    return dict(failed=failed, implicit_passed=implicit, unnecessary_calls_cases=skips)


if __name__ == '__main__':
    cases = json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf8'))
    report = score(cases, json.loads(Path(sys.argv[1]).read_text(encoding='utf8')))
    print(json.dumps(report))
    sys.exit(bool(report['failed']))
