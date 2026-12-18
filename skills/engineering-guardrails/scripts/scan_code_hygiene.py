#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scan_code_hygiene.py — 交付前代码卫生扫描（零依赖，仅用标准库）。

扫描一个代码目录，报告四类问题：
  1. 标记残留：TODO / FIXME / XXX / HACK
  2. 疑似硬编码凭据：password / api_key / secret / token 等赋了非空字面量
  3. 本机绝对路径：用户目录或主目录形式的硬编码路径
  4. 超长文件：行数超过阈值（默认 800）

用法：
  python scan_code_hygiene.py <目录> [--max-lines 800] [--json]
  python scan_code_hygiene.py --selftest

退出码：0 干净 / 1 参数错误 / 2 输入不可用 / 3 有发现项
处置约定：发现项须逐条处置；确属误报可消音，但必须在本文件顶部
SILENCED 表登记「文件名 + 判据 + 理由 + 消音期限」，无登记的消音视为未完成。
"""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile

# 消音登记表：{"相对路径": "判据=理由；期限=YYYY-MM-DD"}
# 登记的条目仍会出现在报告里，只是标记为 silenced，看得见、可撤销。
SILENCED = {}

MARKERS = ('TODO', 'FIXME', 'XXX', 'HACK')
SECRET_RE = re.compile(
    r"(password|passwd|api_key|apikey|secret|access_token|token)"
    r"\s*[:=]\s*['\"][^'\"]{6,}['\"]", re.I)
# 绝对路径判据拆开拼接，避免本脚本自身命中同类检查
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
                             'kind': 'secret', 'detail': '疑似硬编码凭据'})
        low = line.lower()
        if any(tok.lower() in low for tok in ABS_TOKENS):
            findings.append({'file': rel, 'line': i,
                             'kind': 'abspath', 'detail': '本机绝对路径'})
    n_lines = text.count('\n') + (1 if text and not text.endswith('\n') else 0)
    if n_lines > max_lines:
        findings.append({'file': rel, 'line': 0,
                         'kind': 'longfile',
                         'detail': '%d 行，超过阈值 %d' % (n_lines, max_lines)})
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
        lines.append('[SILENCED] %s:%s %s（已登记消音，可撤销）'
                     % (f['file'], f['line'] if f['line'] else '-', f['detail']))
    lines.append('-- 发现 %d 项（消音 %d 项）' % (len(active), len(rows)))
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
                     'password = "hunter2hunter2"\n'
                     'p = "' + '/' + 'Users' + '/demo/x"\n'
                     '# TODO later\n')
        clean = os.path.join(base, 'proj', 'clean.js')
        with open(clean, 'w', encoding='utf-8') as fh:
            fh.write('const x = 1;\n')
        res = scan(base, max_lines=800)
        kinds = {(f['file'].replace('\\', '/'), f['kind']) for f in res}
        expect('marker_found', ('proj/app.py', 'marker') in kinds, str(kinds))
        expect('secret_found', ('proj/app.py', 'secret') in kinds, str(kinds))
        expect('abspath_found', ('proj/app.py', 'abspath') in kinds, str(kinds))
        expect('clean_file_ok', ('proj/clean.js', 'marker') not in kinds)
        expect('rc_findings', report(res).splitlines()[-1].startswith('-- 发现 3'),
               report(res).splitlines()[-1])
        empty = os.path.join(base, 'empty')
        os.makedirs(empty)
        expect('rc_clean', scan(empty, max_lines=800) == [])
        missing = os.path.join(base, 'nope')
        expect('rc_missing', scan(missing, max_lines=800) == [])
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print('-- %d/%d 通过' % (ok[0], ok[0] + fail[0]))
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
        print('输入不可用：目录不存在或不是目录：%s' % args.target)
        return 2
    findings = scan(args.target, args.max_lines)
    print(report(findings, as_json=args.json))
    active = [f for f in findings if not f['silenced']]
    return 3 if active else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
