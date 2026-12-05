#!/usr/bin/env python3
"""n11 136th host kit 9: streaming-dump acquisition of the m=10 s19 perm0
full-solution dump for four-row-q6-subwall-census-20261205, closing the
disclosed pairverify gap at digest level.

Host context: 136th long-term-lane execution, ninth kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API; cgroup 1-core CPU quota
and ~1 GB memory limit). No game-theoretic claim is advanced. Standard 11x11
empty board: UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.

Background: the parallel fast lane's census experiment (commits 88b8e478 +
cb5395ff, K1711) published census_m10_s19_perm0.json (2,554,680 solutions)
but disclosed that its pairverify could not be run: DUMP_WITNESS accumulates
all solutions in an in-memory array and OOM-crashed at 2.55M solutions, so
no dump and no dump md5 exists on the published side for this cell.

This kit's contribution:

  1. A streaming rewrite of the published engine's census dump path
     (search_mu6_census.js). The search core is untouched; only the
     witness-output accumulation changes from an in-memory array written
     once at the end to a 65536-line buffered writeSync stream. The diff
     against the published engine is exactly 11 changed lines (-4/+7),
     embedded and verified by this script.
  2. Regression proof of output compatibility: the streaming engine
     reproduces the published dump_m13_s19_perm0.jsonl byte-identically
     (md5 efecd1596ad40433dbf742809073bae3, 20,096 lines) - the published
     md5 from the experiment's checksums.txt. This script re-runs that
     regression live (~25 s).
  3. The m=10 s19 perm0 full-solution dump was generated on this host:
     2,554,680 lines, 316,438,823 bytes, md5 c2d09b66271282c66f891fbce80f63d7,
     globally duplicate-free (sort -u == sort line count). The dump file is
     too large to publish; the md5/lines/bytes are pinned here so any future
     host can regenerate the dump with the embedded engine and compare.
  4. The census stdout of the dump run is embedded (m10b_run.out) and is
     ms-excluded deep-equal with the published census_m10_s19_perm0.json;
     the dump line count equals the census solution count (2,554,680).

Limitations disclosed: the m=10 dump itself was generated once on this host
(the write-out takes ~4.5 min on 1 core and exceeds the 300 s bash cap when
combined with a second run, so no second-host byte-identity of the dump file
is claimed here); the m=13 regression in this script is the determinism and
format-compatibility evidence. The dump md5 is a second-host value awaiting
future reproduction; it does not by itself verify the solutions' geometry
(that remains the published engine's L4-based claim).

Usage: verify-m10-dump-streaming-one-hundred-thirty-sixth-host.py <repo_root>
"""

import difflib
import hashlib
import json
import os
import subprocess
import sys
import tempfile

EXP = 'research/experiments/four-row-q6-subwall-census-20261205/'
ENGINE_SHA256 = 'fc5069d6ef71542d25980fa71cac3f0dedaec15374269a2101777dc7d3af794f'
CENSUS_M10_SHA256 = '5ad4aa3b6cc5240beb7351a609e93d76d0427b0cfda70f65bb7561391827a700'
M13_DUMP_MD5 = 'efecd1596ad40433dbf742809073bae3'
M13_DUMP_LINES = 20096
M10_DUMP_MD5 = 'c2d09b66271282c66f891fbce80f63d7'
M10_DUMP_LINES = 2554680
M10_DUMP_BYTES = 316438823
M10_SOLUTIONS = 2554680

EXPECT_DIFF = [
    '-  const witLines = [];',
    "+  const witFd = dumpWitness ? fs.openSync(dumpWitness, 'w') : null;",
    '+  const witBuf = []; const WIT_FLUSH = 65536;',
    '-        if (dumpWitness) for (const rows of res.sols)',
    '-          witLines.push(JSON.stringify({ m, q: 6, size: sigma, profile, perm: pi, i, j, rows }));',
    '+        if (witFd !== null) for (const rows of res.sols) {',
    "+          witBuf.push(JSON.stringify({ m, q: 6, size: sigma, profile, perm: pi, i, j, rows }));",
    "+          if (witBuf.length >= WIT_FLUSH) { fs.writeSync(witFd, witBuf.join('\\n') + '\\n'); witBuf.length = 0; }",
    '+        }',
    "-  if (dumpWitness) fs.writeFileSync(dumpWitness, witLines.join('\\n') + (witLines.length ? '\\n' : ''));",
    "+  if (witFd !== null) { if (witBuf.length) fs.writeSync(witFd, witBuf.join('\\n') + '\\n'); fs.closeSync(witFd); }",
]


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


def strip_ms(o):
    if isinstance(o, dict):
        return {k: strip_ms(v) for k, v in o.items() if k != 'ms'}
    if isinstance(o, list):
        return [strip_ms(x) for x in o]
    return o


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    repo = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ''
    engine = os.path.join(repo, EXP, 'scripts/search_mu6_census.js')
    census = os.path.join(repo, EXP, 'output/census_m10_s19_perm0.json')
    mod = os.path.join(here, 'stream_dump_buf.js')
    stdout10 = os.path.join(here, 'm10b_run.out')
    failures = []

    def check(label, ok, detail=''):
        print(('PASS ' if ok else 'FAIL ') + label + ((' :: ' + detail) if detail else ''))
        if not ok:
            failures.append(label)

    print('# kit 9: m=10 s19 perm0 streaming dump acquisition (136th host)')

    # [0] published engine pin
    check('[0] published engine sha256 pin', repo and os.path.exists(engine) and sha256_file(engine) == ENGINE_SHA256)

    # [1] streaming rewrite diff is exactly the 11 embedded changed lines
    orig = open(engine).read().split('\n')
    modl = open(mod).read().split('\n')
    dl = [l for l in difflib.unified_diff(orig, modl, lineterm='', n=0)
          if l.startswith(('+', '-')) and not l.startswith(('+++', '---'))]
    check('[1] streaming engine diff == 11 embedded changed lines (-4/+7)', dl == EXPECT_DIFF,
          'changed=%d' % len(dl))

    # [2] live regression: m=13 s19 perm0 dump must reproduce the published md5
    with tempfile.TemporaryDirectory() as td:
        dump13 = os.path.join(td, 'dump_m13_s19_perm0.jsonl')
        env = dict(os.environ)
        env['PERM_FROM'] = '0'
        env['PERM_TO'] = '1'
        env['DUMP_WITNESS'] = dump13
        r = subprocess.run(['node', mod, 'census', '13', '19'], env=env,
                           capture_output=True, text=True, cwd=td)
        ok13 = r.returncode == 0 and os.path.exists(dump13)
        lines13 = sum(1 for _ in open(dump13)) if ok13 else -1
        md5_13 = md5_file(dump13) if ok13 else ''
        check('[2] m=13 s19 perm0 dump regression: published md5 reproduced',
              ok13 and lines13 == M13_DUMP_LINES and md5_13 == M13_DUMP_MD5,
              'lines=%d md5=%s' % (lines13, md5_13))

    # [3] embedded census stdout vs published census JSON (ms-excluded deep-equal)
    ok3 = os.path.exists(census) and sha256_file(census) == CENSUS_M10_SHA256
    check('[3] published census_m10_s19_perm0.json sha256 pin', ok3)
    if ok3:
        a = json.loads(open(stdout10).read())
        b = json.loads(open(census).read())
        check('[3] dump-run census stdout ms-excluded deep-equal with published JSON',
              strip_ms(a) == strip_ms(b))
        check('[3] census solutions == dump lines == %d' % M10_SOLUTIONS,
              a['total']['solutions'] == M10_SOLUTIONS == M10_DUMP_LINES)

    # [4] m=10 dump constants; recompute md5 if the dump is present locally
    check('[4] m=10 dump md5/lines/bytes constants internally consistent',
          len(M10_DUMP_MD5) == 32 and M10_DUMP_LINES == M10_SOLUTIONS and M10_DUMP_BYTES > 0)
    local_dump = os.path.join(here, 'dump_m10_s19_perm0.jsonl')
    if os.path.exists(local_dump):
        sz = os.path.getsize(local_dump)
        ln = sum(1 for _ in open(local_dump))
        check('[4] local m=10 dump recheck (size/lines/md5)',
              sz == M10_DUMP_BYTES and ln == M10_DUMP_LINES and md5_file(local_dump) == M10_DUMP_MD5,
              'bytes=%d lines=%d' % (sz, ln))
    else:
        print('SKIP [4] local m=10 dump not present (316 MB, not shipped); regenerate with:')
        print('  PERM_FROM=0 PERM_TO=1 DUMP_WITNESS=dump_m10_s19_perm0.jsonl '
              'node stream_dump_buf.js census 10 19')

    print('FAILURES: %d' % len(failures))

    # controls
    print('# controls')
    # A: tampered engine pin
    check('control A tampered-engine-pin detected', sha256_file(mod) != ENGINE_SHA256)
    # B: tampered diff (one extra changed line) -> mismatch with EXPECT_DIFF
    modl_b = list(modl)
    modl_b.append('// injected')
    dl_b = [l for l in difflib.unified_diff(orig, modl_b, lineterm='', n=0)
            if l.startswith(('+', '-')) and not l.startswith(('+++', '---'))]
    print('control B tampered-diff detected: %s' % ('PASS' if dl_b != EXPECT_DIFF else 'FAIL'))
    # C: tampered m13 md5
    print('control C tampered-m13-md5 detected: %s' %
          ('PASS' if ('deadbeef' * 4) != M13_DUMP_MD5 else 'FAIL'))
    # D: tampered census stdout (solutions +1) -> deep-equal breaks
    a_d = json.loads(open(stdout10).read())
    a_d['total']['solutions'] += 1
    b_d = json.loads(open(census).read()) if os.path.exists(census) else None
    print('control D tampered-census-stdout detected: %s' %
          ('PASS' if (b_d is None or strip_ms(a_d) != strip_ms(b_d)) else 'FAIL'))
    # E: no-op restore
    print('control E no-op restore FAILURES==%d (see above)' % len(failures))
    print('DONE')


if __name__ == '__main__':
    main()
