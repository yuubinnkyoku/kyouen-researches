#!/usr/bin/env python3
"""X5 for the b41 third-party xcheck (0329z-cont session, 2026-12-16).

Re-derives the post-b33 pin-horizon forward-side obligation set
from a fresh whole-mount marker walk (evidence/walk-index-0417z.txt,
taken 2026-12-16T04:17:07Z by this session) using the published
X5 closeout method (x5_closeout.py in the b38/b39 xcheck kit
evidence, criterion unchanged: the far row's probe order strictly
greater than the done partner's; lane-certified third rule).

Expected state after b41 (r2026 group resolved via third-cap
escalation, r30015 marked):
  - open groups == 1 / open far rows == 1 (r634 group: far r3338,
    partner gate-only)
  - qualifying (same-cap) == 0
  - exclusions == 1 (r634 gate-only)
  - r2026 and r30015 both marked; the b41 bank markers present
  - the 185th class-14102 lane is running (r3284 done inside the
    lane; r3338 still pending in its queue)

Verdicts are NOT consumed; the 11x11 empty board remains UNKNOWN.
"""
import hashlib, os, re, sys
from collections import defaultdict

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence'
MOUNT = '/home/user/knowledge/kyouen-research'
WLF = f'{MOUNT}/_n11-230th-class5596-lane/input/probe-worklist.csv'
INDEX = f'{EV}/walk-index-0417z.txt'

ok = bad = 0
def ck(name, cond, detail=''):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print(f'BAD {name} | {detail}')

ck('X5: pinned worklist sha256',
   hashlib.sha256(open(WLF, 'rb').read()).hexdigest()
   == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa')

rows = {}
for ln in open(WLF).read().splitlines()[1:]:
    p = ln.split(',')
    rows[p[0]] = {'lo': p[2], 'hi': p[3], 'cls': p[5]}
groups = defaultdict(list)
for rid, r in rows.items():
    groups[(r['lo'], r['hi'])].append(rid)
dup = {k: v for k, v in groups.items() if len(v) >= 2}
ck('X5: dup groups == 3597', len(dup) == 3597, str(len(dup)))

std_done = set(); third_done_dirs = {}; esc_done = set(); variant = []
n_std = n_third = n_esc = 0
for raw in open(INDEX):
    path = raw.rstrip('\n')
    if not path:
        continue
    dp, fn = os.path.split(path)
    m = re.match(r'^r(\d+)\.done$', fn)
    if m:
        std_done.add(m.group(1)); n_std += 1; continue
    m = re.match(r'^r(\d+)\.third\.done$', fn)
    if m:
        third_done_dirs[(dp, m.group(1))] = path; n_third += 1; continue
    m = re.match(r'^r(\d+)\.esc\.done$', fn)
    if m:
        esc_done.add(m.group(1)); n_esc += 1; continue
    if fn.endswith('.done') and fn.startswith('r'):
        variant.append(path)
total = n_std + n_third + n_esc + len(variant)
ck('X5: walk lines == 6567', total == 6567, str(total))
ck('X5: walk counts (std 3376, third 3173, esc 13, variant 5)',
   (n_std, n_third, n_esc, len(variant)) == (3376, 3173, 13, 5),
   str((n_std, n_third, n_esc, len(variant))))

open_groups = []; far_rows = []
for key, members in dup.items():
    done_m = [m for m in members if m in std_done]
    if not done_m:
        continue
    open_m = [m for m in members if m not in std_done
              and int(m) > min(int(d) for d in done_m)]
    if open_m:
        open_groups.append((key, done_m, open_m))
        far_rows.extend(open_m)
ck('X5: open groups == 1', len(open_groups) == 1, str(open_groups))
ck('X5: open far rows == [3338]', sorted(far_rows) == ['3338'], str(far_rows))
ck('X5: open partner == 634',
   sorted(d[0] for _, d, _ in open_groups) == ['634'])

# partner r634 certified caps (mount raws, lane-certified third rule)
gate_caps = defaultdict(set); third_caps = defaultdict(set); third_status = {}
import glob as _g
for path in _g.glob(f'{MOUNT}/**/r634.*.pp1.out', recursive=True):
    dp, fn = os.path.split(path)
    if os.path.exists(f'{dp}/r634.done'):
        m = re.match(r'^r634\.(\d+)\.pp1\.out$', fn)
        if m:
            gate_caps['634'].add(int(m.group(1)))
for (dp, rid), path in third_done_dirs.items():
    if rid != '634':
        continue
    content = open(f'{MOUNT}/{path.lstrip("./")}').read().split()
    if len(content) < 4:
        continue
    cap = int(content[2])
    if content[3] == 'indef':
        third_caps['634'].add(cap); third_status['634'] = (cap, 'indef')
        continue
    if os.path.exists(f'{dp}/r634.third.A.{cap}') and os.path.exists(f'{dp}/r634.third.B.{cap}'):
        third_caps['634'].add(cap); third_status['634'] = (cap, content[3])
ck('X5: r634 has gate caps but no certified third (gate-only)',
   len(gate_caps['634']) >= 1 and len(third_caps['634']) == 0,
   f'gates={sorted(gate_caps["634"])} thirds={sorted(third_caps["634"])}')

# b41 rows marked
for rid in ('2026', '30015'):
    ck(f'X5: r{rid} marked in walk', rid in std_done)
ck('X5: b41 bank markers in walk (r30015.done, r30015.third.done, r2026.third.esc.done)',
   any(p.endswith('_n11-pinhorizon41-indefesc-0350z-20261216-bank/r30015.done') for p in [l.rstrip('\n') for l in open(INDEX)])
   and any(p.endswith('_n11-pinhorizon41-indefesc-0350z-20261216-bank/r30015.third.done') for p in [l.rstrip('\n') for l in open(INDEX)])
   and any(p.endswith('_n11-pinhorizon41-indefesc-0350z-20261216-bank/r2026.third.esc.done') for p in [l.rstrip('\n') for l in open(INDEX)]))

# 185th class-14102 lane progress disclosure
lane = f'{MOUNT}/_n11-185th-class14102-lane'
ck('X5: 185th class-14102 lane exists', os.path.isdir(lane))
ck('X5: r3284 done inside the 185th lane (lane running)',
   os.path.exists(f'{lane}/output/r3284.done'))
ck('X5: r3338 still pending (not marked anywhere)',
   '3338' not in std_done)
q = f'{lane}/queue.txt'
ck('X5: r3338 in the 185th lane queue',
   os.path.exists(q) and '3338' in open(q).read().split())

print()
if bad:
    print(f'X5CURRENT41_BAD checks={ok} BAD={bad}')
    sys.exit(1)
print(f'X5CURRENT41_OK checks={ok} BAD=0')
sys.exit(0)
