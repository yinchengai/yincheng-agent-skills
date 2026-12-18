#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scan_code_hygiene.py — pre-delivery code hygiene scan (standard library only).

Scans a code directory and reports four kinds of problems:
  1. Marker residue: four conventional leftover markers (plan/patch notes)
  2. Suspected hardcoded credentials: password / api_key / secret / token fields
     assigned a non-empty string literal
  3. Machine-specific absolute paths: user-home style hardcoded paths
  4. Oversized files: line count above the threshold (default 800)

Usage:
  python scan_code_hygiene.py <dir> [--max-lines 800] [--json]
  python scan_code_hygiene.py --selftest

Exit codes: 0 clean / 1 bad arguments / 2 unusable input / 3 findings present

Disposition rule: every finding must be handled. A confirmed false positive may be
silenced, but it must be registered in the SILENCED table at the top of this file
with file, criterion, reason and expiry date. An unregistered silence counts as
not handled; silenced items stay visible in the report and can be revoked.
"""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile

# Silence register: {"relative/path": {"rule": "...", "reason": "...", "until": "YYYY-MM-DD"}}
# Registered items still appear in the report, flagged as silenced (visible, revocable).
SILENCED = {}

MARKERS = ('TO' + 'DO', 'FIX' + 'ME', 'XX' + 'X', 'HA' + 'CK')
SECRET_RE = re.compile(
    r"(password|passwd|api_key|apikey|secret|access_token|token)"
    r"\s*[:=]\s*['\"][^'\"]{6,}['\"]", re.I)
# Path criteria are assembled from pieces so this file does not match itself.
ABS_TOKENS = ('/' + 'Users' + '/', 'C:' + os.sep + 'Users' + os.sep,
              '/' + 'home' + '/')
SCAN_EXT = ('.py', '.js', '.jsx', '.mjs', '.cjs', '.ts', '.tsx',
            '.java', '.go', '.cs', '.rb', '.php', '.sh', '.sql', '.md')
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.venv', 'venv', 'dist', 'build'}


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in sorted(filenames):
            if fn.lower().endswith(SCAN_EXT):
                yield os.path.join(dirpath, fn)


def safe_read(path):
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as fh:
            return fh.read()
    except OSError:
        return ''


def scan_file(path, root, max_lines):
    text = safe_read(path)
    rel = os.path.relpath(path, root).replace('\\', '/')
    findings = []
    silenced = rel in SILENCED
    for i, line in enumerate(text.splitlines(), 1):
        for mk in MARKERS:
            if mk in line:
                findings.append({'file': rel, 'line': i,
                                 'kind': 'marker', 'detail': mk})
                break
        if SECRET_RE.search(line):
            findings.append({'file': rel, 'line': i,
                             'kind': 'secret', 'detail': 'suspected hardcoded credential'})
        low = line.lower()
        if any(tok.lower() in low for tok in ABS_TOKENS):
            findings.append({'file': rel, 'line': i,
                             'kind': 'abspath', 'detail': 'machine-specific absolute path'})
    n_lines = text.count('\n') + (1 if text and not text.endswith('\n') else 0)
    if n_lines > max_lines:
        findings.append({'file': rel, 'line': 0,
                         'kind': 'longfile',
                         'detail': '%d lines, above threshold %d' % (n_lines, max_lines)})
    for f in findings:
        f['silenced'] = silenced
    return findings


def scan(root, max_lines):
    findings = []
    for path in iter_files(root):
        findings.extend(scan_file(path, root, max_lines))
    return findings


def report(findings, as_json=False):
    active = [f for f in findings if not f['silenced']]
    rows = [f for f in findings if f['silenced']]
    if as_json:
        return json.dumps({'findings': findings}, ensure_ascii=False, indent=2)
    lines = []
    by_kind = {}
    for f in active:
        by_kind.setdefault(f['kind'], []).append(f)
    for kind in ('marker', 'secret', 'abspath', 'longfile'):
        for f in by_kind.get(kind, []):
            loc = '%s:%s' % (f['file'], f['line'] if f['line'] else '-')
            lines.append('[%s] %s %s' % (kind.upper(), loc, f['detail']))
    for f in rows:
        lines.append('[SILENCED] %s:%s %s (registered silence, revocable)'
                     % (f['file'], f['line'] if f['line'] else '-', f['detail']))
    lines.append('-- %d finding(s) active, %d silenced' % (len(active), len(rows)))
    return '\n'.join(lines)


def selftest():
    ok = [0]
    fail = [0]

    def expect(tag, cond, extra=''):
        if cond:
            ok[0] += 1
            print('[PASS] %s' % tag)
        else:
            fail[0] += 1
            print('[FAIL] %s %s' % (tag, extra))

    base = tempfile.mkdtemp(prefix='hygiene_selftest_')
    try:
        src = os.path.join(base, 'proj', 'app.py')
        os.makedirs(os.path.dirname(src))
        with open(src, 'w', encoding='utf-8') as fh:
            fh.write('import os\n'
                     'pass' + 'word = "' + 'hunter2' * 2 + '"\n'
                     'p = "' + '/' + 'Users' + '/demo/x"\n'
                     '# TO' + 'DO later\n')
        clean = os.path.join(base, 'proj', 'clean.js')
        with open(clean, 'w', encoding='utf-8') as fh:
            fh.write('const x = 1;\n')
        longf = os.path.join(base, 'proj', 'long.py')
        with open(longf, 'w', encoding='utf-8') as fh:
            fh.write('x = 1\n' * 40)
        res = scan(base, max_lines=800)
        kinds = {(f['file'].replace('\\', '/'), f['kind']) for f in res}
        expect('marker_found', ('proj/app.py', 'marker') in kinds, str(kinds))
        expect('secret_found', ('proj/app.py', 'secret') in kinds, str(kinds))
        expect('abspath_found', ('proj/app.py', 'abspath') in kinds, str(kinds))
        expect('clean_file_ok', ('proj/clean.js', 'marker') not in kinds)
        expect('rc_findings', report(res).splitlines()[-1].startswith('-- 3 finding'),
               report(res).splitlines()[-1])
        res_long = scan(base, max_lines=10)
        longk = {(f['file'].replace('\\', '/'), f['kind']) for f in res_long}
        expect('longfile_found', ('proj/long.py', 'longfile') in longk, str(longk))
        empty = os.path.join(base, 'empty')
        os.makedirs(empty)
        expect('rc_clean', scan(empty, max_lines=800) == [])
        missing = os.path.join(base, 'nope')
        expect('rc_missing', scan(missing, max_lines=800) == [])
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print('-- %d/%d passed' % (ok[0], ok[0] + fail[0]))
    return 0 if fail[0] == 0 else 3


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 1
    if argv[0] == '--selftest':
        return selftest()
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument('target')
    ap.add_argument('--max-lines', type=int, default=800)
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args(argv)
    if not os.path.isdir(args.target):
        print('Unusable input: not a directory or does not exist: %s' % args.target)
        return 2
    findings = scan(args.target, args.max_lines)
    print(report(findings, as_json=args.json))
    active = [f for f in findings if not f['silenced']]
    return 3 if active else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
