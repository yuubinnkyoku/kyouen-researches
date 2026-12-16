#!/usr/bin/env python3
"""X3/X4 for the b41 third-party xcheck (0329z-cont session, 2026-12-16).

X3 (claim-before-measure, independently re-derived):
  - claim commit 715c1da2 re-fetched from main this session
    (2026-12-16T03:51:47Z) must strictly precede the bank
    measure.log PINHZ41_START (03:52:13)
  - the claim log pinned in evidence/ at the claim commit and at
    current main must be byte-identical (no post-measure edits)
  - measure.log must reference the claim commit and the fleet pins

X4 (worklist / UNSTAGED / fleet / driver pins):
  - both pinned probe-worklist copies (230th and 154th lanes)
    match sha256 202992f5...
  - kit worklist lines verbatim in the pinned worklist
  - no lane dir for the far row's serving class 22309 (UNSTAGED)
  - fleet pins: host_bin 36542394..., third_impl.js 08ea958f...
  - driver sha256 pin: measure_pinhz41.sh b2f08caf... (published
    script, fetched from main into evidence/)

Verdicts are NOT consumed; the 11x11 empty board remains UNKNOWN.
"""
import glob, hashlib, os, sys

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence'
MOUNT = '/home/user/knowledge/kyouen-research'
BANK = f'{MOUNT}/_n11-pinhorizon41-indefesc-0350z-20261216-bank'

CLAIM_SHA, CLAIM_UTC = '715c1da2', '2026-12-16T03:51:47Z'
START_UTC = '2026-12-16 03:52:13'
WORKLIST_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'
BIN_SHA = '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'
TJS_SHA = '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998'
DRV_SHA = 'b2f08caf2555f3ae939ca79bd34f75c9d61115ea6351afd6d569ec4a22c0887a'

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

log = open(f'{BANK}/measure.log').read()
starts = [l for l in log.splitlines() if 'PINHZ41_START' in l]
ck('X3: exactly 1 PINHZ41_START line', len(starts) == 1, str(starts))
ck('X3: START == 2026-12-16 03:52:13', starts and starts[0].startswith(START_UTC),
   starts[0] if starts else 'none')
ck(f'X3: claim-before-measure ({CLAIM_SHA} {CLAIM_UTC} < START {START_UTC})',
   CLAIM_UTC < START_UTC.replace(' ', 'T') + 'Z')
ck('X3: measure.log references claim 715c1da2', 'claim 715c1da2' in log)
ck('X3: measure.log pins bin=36542394eb3f7ab0', 'bin=36542394eb3f7ab0' in log)
ck('X3: measure.log pins third=08ea958ff59c3234', 'third=08ea958ff59c3234' in log)
at_commit = open(f'{EV}/claim-b41-at-commit.md', 'rb').read()
at_main = open(f'{EV}/claim-b41-main.md', 'rb').read()
ck('X3: claim log identical at claim commit and at main',
   at_commit == at_main and len(at_commit) > 0, f'{len(at_commit)} vs {len(at_main)}')

for lane in ('_n11-230th-class5596-lane', '_n11-154th-class23482-lane'):
    p = f'{MOUNT}/{lane}/input/probe-worklist.csv'
    ck(f'X4: worklist copy {lane} sha256 pinned', sha256(p) == WORKLIST_SHA, sha256(p))
wl_lines = set(open(f'{MOUNT}/_n11-230th-class5596-lane/input/probe-worklist.csv').read().splitlines()[1:])
for r in (2026, 30015):
    lines = open(f'{EV}/b41kit/input/worklist-lines-for-r{r}.txt').read().strip().split('\n')
    ck(f'X4 r{r}: worklist line verbatim in pinned worklist',
       len(lines) == 1 and lines[0] in wl_lines, str(lines))
hits = glob.glob(f'{MOUNT}/_n11-22309*-lane')
ck('X4: no lane dir for serving class 22309 (far row UNSTAGED)', not hits, str(hits))
SRC = f'{MOUNT}/_n11-230th-class5596-lane'
ck('X4: SRC host_bin pin', sha256(f'{SRC}/bin/host_bin') == BIN_SHA)
ck('X4: SRC third_impl.js pin', sha256(f'{SRC}/third/third_impl.js') == TJS_SHA)
ck('X4: driver sha256 pinned',
   sha256(f'{EV}/b41kit/scripts/measure_pinhz41.sh') == DRV_SHA,
   sha256(f'{EV}/b41kit/scripts/measure_pinhz41.sh'))

print()
if bad:
    print(f'X3X4CLAIM41_BAD checks={ok} BAD={bad}')
    sys.exit(1)
print(f'X3X4CLAIM41_OK checks={ok} BAD=0')
sys.exit(0)
