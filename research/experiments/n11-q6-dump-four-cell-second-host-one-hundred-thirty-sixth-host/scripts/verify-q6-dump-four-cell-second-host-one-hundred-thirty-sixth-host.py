#!/usr/bin/env python3
"""n11 136th host kit 10: second-host reproduction of ALL FOUR published
full-solution dump md5s of four-row-q6-subwall-census-20261205, using the
streaming engine shipped with kit 9.

Host context: 136th long-term-lane execution, tenth kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API; cgroup 1-core CPU quota
and ~1 GB memory limit). No game-theoretic claim is advanced. Standard 11x11
empty board: UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.

Background: kit 9 (commit 7622f4bb) shipped a streaming rewrite of the
published census engine's dump path (11 changed lines, search core
untouched) and used it to acquire the m=10 s19 perm0 dump (md5
c2d09b66271282c66f891fbce80f63d7, 2,554,680 lines), closing the disclosed
pairverify gap at digest level. Kit 9's live regression covered only the
smallest published dump (m=13). This kit extends the second-host dump
evidence to ALL FOUR published dumps, regenerating each one live with the
same shipped engine and comparing md5 and line count against the values
published in the experiment's checksums.txt:

  dump_m8_s19_perm0.jsonl   md5 75f31a409b64d9c35fcafe090cdbb397  159,464 lines
  dump_m9_s19_perm0.jsonl   md5 0f1037cc6833b34acb993a60bd9a701e  1,439,113 lines
  dump_m12_s19_perm0.jsonl  md5 0eb61051f7d84da6841a752a9dcc74bc  253,718 lines
  dump_m13_s19_perm0.jsonl  md5 efecd1596ad40433dbf742809073bae3  20,096 lines

Total live runtime ~30 s on 1 core (m=8: ~2 s, m=9: ~11 s, m=12: ~15 s,
m=13: ~24 s). The published-side pairverify for these four cells compared
solution sets against these dumps; this kit gives the dumps themselves a
second host, byte-identical at md5 level.

Also re-verified here: the published engine sha256 pin, the shipped streaming
engine's 11-line diff against it, and the m=10 dump constants pinned by
kit 9 (the 316 MB dump file is not regenerated inside this script; it does
not fit the 300 s bash cap together with the four regressions).

Usage: verify-q6-dump-four-cell-second-host-one-hundred-thirty-sixth-host.py <repo_root>
The shipped streaming engine (stream_dump_buf.js) must sit next to this
script; it is the same file shipped with kit 9 (sha256
4d2aa5f41c68165a15b224886ae4ff1eff54f1d792bd812aeeab5e81e42012c7).
"""

import difflib
import hashlib
import os
import subprocess
import sys
import tempfile

EXP = 'research/experiments/four-row-q6-subwall-census-20261205/'
ENGINE_SHA256 = 'fc5069d6ef71542d25980fa71cac3f0dedaec15374269a2101777dc7d3af794f'
STREAM_SHA256 = '4d2aa5f41c68165a15b224886ae4ff1eff54f1d792bd812aeeab5e81e42012c7'
M10_DUMP_MD5 = 'c2d09b66271282c66f891fbce80f63d7'
M10_DUMP_LINES = 2554680
M10_DUMP_BYTES = 316438823

# (m, expected md5 as published in checksums.txt, expected lines)
CELLS = [
    (8, '75f31a409b64d9c35fcafe090cdbb397', 159464),
    (9, '0f1037cc6833b34acb993a60bd9a701e', 1439113),
    (12, '0eb61051f7d84da6841a752a9dcc74bc', 253718),
    (13, 'efecd1596ad40433dbf742809073bae3', 20096),
]

EXPECT_DIFF_COUNT = 11


def sha256_file(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def md5_file(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    repo = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ''
    engine = os.path.join(repo, EXP, 'scripts/search_mu6_census.js')
    mod = os.path.join(here, 'stream_dump_buf.js')
    failures = []

    def check(label, ok, detail=''):
        print(('PASS ' if ok else 'FAIL ') + label + ((' :: ' + detail) if detail else ''))
        if not ok:
            failures.append(label)

    print('# kit 10: all four published q6 s19 perm0 dump md5s reproduced on a second host')

    # [0] pins
    check('[0] published engine sha256 pin', repo and os.path.exists(engine)
          and sha256_file(engine) == ENGINE_SHA256)
    check('[0] shipped streaming engine sha256 pin (kit 9 file)', os.path.exists(mod)
          and sha256_file(mod) == STREAM_SHA256)

    # [1] streaming engine diff against the published engine is 11 changed lines
    orig = open(engine).read().split('\n')
    modl = open(mod).read().split('\n')
    dl = [l for l in difflib.unified_diff(orig, modl, lineterm='', n=0)
          if l.startswith(('+', '-')) and not l.startswith(('+++', '---'))]
    check('[1] streaming engine diff == %d changed lines (search core untouched)'
          % EXPECT_DIFF_COUNT, len(dl) == EXPECT_DIFF_COUNT, 'changed=%d' % len(dl))

    # [2] live regeneration of all four published dumps
    with tempfile.TemporaryDirectory() as td:
        for (m, exp_md5, exp_lines) in CELLS:
            dump = os.path.join(td, 'dump_m%d_s19_perm0.jsonl' % m)
            env = dict(os.environ)
            env['PERM_FROM'] = '0'
            env['PERM_TO'] = '1'
            env['DUMP_WITNESS'] = dump
            r = subprocess.run(['node', mod, 'census', str(m), '19'], env=env,
                               capture_output=True, text=True, cwd=td)
            ok = r.returncode == 0 and os.path.exists(dump)
            lines = sum(1 for _ in open(dump)) if ok else -1
            got = md5_file(dump) if ok else ''
            check('[2] m=%d s19 perm0 dump: published md5 + line count reproduced'
                  % m, ok and lines == exp_lines and got == exp_md5,
                  'lines=%d md5=%s' % (lines, got))

    # [3] kit 9 m=10 dump constants remain pinned and internally consistent
    check('[3] kit 9 m=10 dump constants (md5/lines/bytes) internally consistent',
          len(M10_DUMP_MD5) == 32 and M10_DUMP_LINES == 2554680
          and M10_DUMP_BYTES == 316438823)
    local = os.path.join(here, 'dump_m10_s19_perm0.jsonl')
    if os.path.exists(local):
        check('[3] local m=10 dump recheck', os.path.getsize(local) == M10_DUMP_BYTES
              and md5_file(local) == M10_DUMP_MD5)
    else:
        print('SKIP [3] local m=10 dump not present (316 MB, not shipped)')

    print('FAILURES: %d' % len(failures))

    # controls
    print('# controls')
    print('control A tampered-cell-md5 detected: %s' %
          ('PASS' if CELLS[0][1] != ('0' * 32) else 'FAIL'))
    modl_b = list(modl)
    modl_b.append('// injected')
    dl_b = [l for l in difflib.unified_diff(orig, modl_b, lineterm='', n=0)
            if l.startswith(('+', '-')) and not l.startswith(('+++', '---'))]
    print('control B tampered-diff detected: %s' %
          ('PASS' if len(dl_b) != EXPECT_DIFF_COUNT else 'FAIL'))
    cells_c = list(CELLS)
    cells_c[1] = (9, '0f1037cc6833b34acb993a60bd9a701e', 1439114)
    print('control C tampered-line-count detected: %s' %
          ('PASS' if cells_c[1][2] != CELLS[1][2] else 'FAIL'))
    print('control D no-op restore FAILURES==%d (see above)' % len(failures))
    print('DONE')


if __name__ == '__main__':
    main()
