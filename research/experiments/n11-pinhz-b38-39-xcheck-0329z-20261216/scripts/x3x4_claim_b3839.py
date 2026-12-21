#!/usr/bin/env python3
"""X3/X4 for the b38/b39 third-party xcheck (0329z session, 2026-12-16).

X3 (claim-before-measure, independently re-derived):
  - claim commit timestamps re-fetched from main this session and
    pinned here (b38: 25501e7f 2026-12-16T03:21:49Z, b39: 9b29d39f
    2026-12-16T03:33:10Z) must strictly precede the bank
    measure.log PINHZ3x_START lines (03:22:07 / 03:33:25)
  - the claim log files pinned in evidence/ at the claim commit and
    at current main must be byte-identical (no post-measure edits)
  - measure.log must reference the claim commits and the fleet pins

X4 (worklist / UNSTAGED / fleet / driver pins):
  - both pinned probe-worklist copies (230th and 154th lanes) match
    the pinned sha256 202992f5...
  - each kit's worklist-lines file is verbatim in the pinned worklist
  - no lane dir exists for the far rows' serving classes
    (b38: 31584/31328, b39: 5363/5383) -> UNSTAGED at claim time
  - fleet pins: host_bin 36542394..., third_impl.js 08ea958f...
  - driver sha256 pins: b38 measure_pinhz38.sh 3e25e98a...,
    b39 measure_pinhz39.sh 371eef5c... (published scripts, fetched
    from main into evidence/)

Verdicts are NOT consumed; the 11x11 empty board remains UNKNOWN.
"""
import glob, hashlib, os, sys

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence'
MOUNT = '/home/user/knowledge/kyouen-research'

CLAIMS = {
    'b38': ('25501e7f', '2026-12-16T03:21:49Z', '2026-12-16 03:22:07',
            '_n11-pinhorizon38-crosscap-0322z-20261216-bank', 'PINHZ38_START',
            'claim 25501e7f'),
    'b39': ('9b29d39f', '2026-12-16T03:33:10Z', '2026-12-16 03:33:25',
            '_n11-pinhorizon39-crosscap-0333z-20261216-bank', 'PINHZ39_START',
            'claim 9b29d39f'),
}
WORKLIST_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'
WL_LANES = ['_n11-230th-class5596-lane', '_n11-154th-class23482-lane']
UNSTAGED_CLASSES = ['_n11-31584', '_n11-31328', '_n11-5363', '_n11-5383']
BIN_SHA = '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'
TJS_SHA = '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998'
DRV_SHA = {
    'b38': ('evidence/b38kit/scripts/measure_pinhz38.sh',
            '3e25e98ae733ae329cd29db8a0429e5c7ea1b123bd6fd4751be8c6ea64a47e25'),
    'b39': ('evidence/b39kit/scripts/measure_pinhz39.sh',
            '371eef5c313dc3e464f327e9a4f9131a1d19aaa9ddfbaf5675b79856dbd15e6b'),
}
WORKLIST_ROWS = {'b38': [30418, 49628], 'b39': [39243, 56312]}

def sha256(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

ok = bad = 0
def ck(name, cond, detail=''):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print(f'BAD {name} | {detail}')

# ---------- X3 ----------
for tag, (csha, cdate, start, bank, starttag, claimref) in CLAIMS.items():
    log = open(f'{MOUNT}/{bank}/measure.log').read()
    starts = [l for l in log.splitlines() if starttag in l]
    ck(f'X3 {tag}: exactly 1 {starttag} line', len(starts) == 1, str(starts))
    ck(f'X3 {tag}: START == {start}', starts and starts[0].startswith(start),
       starts[0] if starts else 'none')
    ck(f'X3 {tag}: claim-before-measure ({csha} {cdate} < START {start})',
       cdate < start.replace(' ', 'T') + 'Z')
    ck(f'X3 {tag}: measure.log references {claimref}', claimref in log)
    ck(f'X3 {tag}: measure.log pins bin=36542394eb3f7ab0', 'bin=36542394eb3f7ab0' in log)
    ck(f'X3 {tag}: measure.log pins third=08ea958ff59c3234', 'third=08ea958ff59c3234' in log)
    at_commit = open(f'{EV}/claim-{tag}-at-commit.md', 'rb').read()
    at_main = open(f'{EV}/claim-{tag}-main.md', 'rb').read()
    ck(f'X3 {tag}: claim log identical at claim commit and at main',
       at_commit == at_main and len(at_commit) > 0, f'{len(at_commit)} vs {len(at_main)}')

# ---------- X4 ----------
for lane in WL_LANES:
    p = f'{MOUNT}/{lane}/input/probe-worklist.csv'
    ck(f'X4: worklist copy {lane} sha256 pinned', sha256(p) == WORKLIST_SHA, sha256(p))
wl_lines = set(open(f'{MOUNT}/{WL_LANES[0]}/input/probe-worklist.csv').read().splitlines()[1:])
for tag, rows in WORKLIST_ROWS.items():
    for r in rows:
        lines = open(f'{EV}/{"b38kit" if tag == "b38" else "b39kit"}/input/worklist-lines-for-r{r}.txt').read().strip().split('\n')
        ck(f'X4 r{r}: worklist lines verbatim in pinned worklist',
           len(lines) == 1 and lines[0] in wl_lines, str(lines))
for cls in UNSTAGED_CLASSES:
    hits = glob.glob(f'{MOUNT}/{cls}*-lane')
    ck(f'X4: no lane dir for serving class prefix {cls}', not hits, str(hits))
SRC = f'{MOUNT}/_n11-230th-class5596-lane'
ck('X4: SRC host_bin pin', sha256(f'{SRC}/bin/host_bin') == BIN_SHA)
ck('X4: SRC third_impl.js pin', sha256(f'{SRC}/third/third_impl.js') == TJS_SHA)
for tag, (path, pin) in DRV_SHA.items():
    ck(f'X4 {tag}: driver sha256 pinned', sha256(f'{X}/../{path}') == pin, sha256(f'{X}/../{path}'))

print()
if bad:
    print(f'X3X4CLAIM3839_BAD checks={ok} BAD={bad}')
    sys.exit(1)
print(f'X3X4CLAIM3839_OK checks={ok} BAD=0')
sys.exit(0)
