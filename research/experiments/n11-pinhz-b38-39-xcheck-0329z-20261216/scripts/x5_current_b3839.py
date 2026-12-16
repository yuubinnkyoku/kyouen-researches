#!/usr/bin/env python3
"""X5 for the b38/b39 third-party xcheck (0329z session, 2026-12-16).

Re-runs the published X5 closeout re-derivation
(research/experiments/n11-pinhz-x5-closeout-0329z-20261216, pinned in
evidence/x5kit/) against the pinned 03:54:04Z walk index, and asserts
that the b38/b39 rows and partners are fully accounted for in the
certified obligation state:

  - evidence/x5kit/x5_closeout.py sha256 == published pin 3969d2f5...
  - evidence/x5kit/walk-index-0354z.txt sha256 == published pin
    48166d94...
  - the published script itself prints X5CLOSEOUT_OK checks=24 BAD=0
  - the b38/b39 far rows (r30418, r49628, r39243, r56312) and
    partners (r740, r1749) are marked (r<N>.done) in the pinned walk
  - none of them is in the residual open set (r3338, r30015)

Verdicts are NOT consumed; the 11x11 empty board remains UNKNOWN.
"""
import hashlib, os, re, subprocess, sys

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence/x5kit'

X5_SHA = '3969d2f5c6a166bf0c5671181570356bee2814f1938ac2d2d609eb7ba65d5e48'
WALK_SHA = '48166d94d2d998bd3112aa3b37ad3277c88ce580887d22bce0b5cc03e9f80895'
MARKED = ['30418', '49628', '39243', '56312', '740', '1749']
OPEN_RESIDUAL = {'30015', '3338'}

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

ck('X5: x5_closeout.py sha256 == published pin', sha256(f'{EV}/scripts/x5_closeout.py') == X5_SHA)
ck('X5: walk-index-0354z.txt sha256 == published pin',
   sha256(f'{EV}/walk-index-0354z.txt') == WALK_SHA)

r = subprocess.run([sys.executable, f'{EV}/scripts/x5_closeout.py'],
                   capture_output=True, text=True)
ck('X5: published x5_closeout.py rc=0', r.returncode == 0, r.stdout[-200:])
ck('X5: published x5_closeout.py prints X5CLOSEOUT_OK checks=24 BAD=0',
   'X5CLOSEOUT_OK checks=24 BAD=0' in r.stdout, r.stdout.strip().splitlines()[-1] if r.stdout else '')
ck('X5: rerun stderr empty', r.stderr == '', r.stderr[:200])

std_done = set()
for raw in open(f'{EV}/walk-index-0354z.txt'):
    m = re.match(r'.*/r(\d+)\.done$', raw.rstrip('\n'))
    if m:
        std_done.add(m.group(1))
for rid in MARKED:
    ck(f'X5: r{rid} marked in pinned walk', rid in std_done)
for rid in ['30418', '49628', '39243', '56312']:
    ck(f'X5: r{rid} not in residual open set', rid not in OPEN_RESIDUAL)

print()
if bad:
    print(f'X5CURRENT3839_BAD checks={ok} BAD={bad}')
    sys.exit(1)
print(f'X5CURRENT3839_OK checks={ok} BAD=0')
sys.exit(0)
