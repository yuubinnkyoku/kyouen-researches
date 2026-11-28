#!/usr/bin/env python3
"""Characterize the G=2 4-caps of AG(2,5) s=2 (3000 of 6500).
Hypothesis (K1336/K1338 mechanism): G(C)=2 iff C has BOTH a maximal
5-cap extension (child with G=0) and a 6-cap extension (forces a
non-maximal 5-child with G=1)."""
import sys
sys.path.insert(0, '.')
from grundy import build_ag, popcount, design_check

n, lines = build_ag(5)
design_check(n, lines, 5)
full = (1 << n) - 1
lt = [[] for _ in range(n)]
for li, m in enumerate(lines):
    for p in range(n):
        if (m >> p) & 1:
            lt[p].append(li)

def safe_add(m, p):
    return all(popcount((m | (1 << p)) & lines[li]) <= 2 for li in lt[p])

# enumerate all caps with DFS
caps = []
def rec(last, cur):
    caps.append(cur)
    for p in range(last, n):
        if safe_add(cur, p):
            rec(p + 1, cur | (1 << p))
rec(0, 0)
bysize = {}
for m in caps:
    bysize.setdefault(popcount(m), []).append(m)

maximal = {}
for m in caps:
    sz = popcount(m)
    mx = not any(safe_add(m, p) for p in range(n) if not (m >> p) & 1)
    maximal[m] = mx

caps6 = set(bysize[6])
max5 = set(m for m in bysize[5] if maximal[m])

# for each 4-cap: has a maximal-5 superset? has a 6-cap superset?
kids5 = {}  # 4cap -> list of 5-cap children
for m4 in bysize[4]:
    kids5[m4] = [m4 | (1 << p) for p in range(n) if not (m4 >> p) & 1 and safe_add(m4, p)]

# compute G for 5-caps: 0 if maximal else mex of 6-cap children (all 6-caps are maximal G=0? verify)
nonmax5_has6 = {}
for m5 in bysize[5]:
    if maximal[m5]:
        g5 = 0
    else:
        kids6 = [m5 | (1 << p) for p in range(n) if not (m5 >> p) & 1 and safe_add(m5, p)]
        # any 6-cap child non-maximal?
        for k in kids6:
            assert maximal[k], '6-cap non-maximal!?'
        g5 = 1 if kids6 else 0  # children all G0 -> mex=1; no children impossible (non-max)
    nonmax5_has6[m5] = g5
# verify all 6-caps maximal
assert all(maximal[m] for m in bysize[6])

stats = {'both': 0, 'max5only': 0, '6only': 0, 'neither': 0}
mismatch = []
for m4 in bysize[4]:
    hasM5 = any(k in max5 for k in kids5[m4])
    has6 = False
    for k in kids5[m4]:
        for p in range(n):
            if not (k >> p) & 1 and safe_add(k, p):
                if (k | (1 << p)) in caps6:
                    has6 = True
    # child G values
    gvals = set(nonmax5_has6[k] for k in kids5[m4])
    # note: maximal-5 child -> 0 ; nonmax-5 child -> 1 (it has a 6 child) or... nonmax5 without 6 child -> 0?
    pred2 = (0 in gvals) and (1 in gvals)
    key = ('both' if (hasM5 and has6) else 'max5only' if hasM5 else '6only' if has6 else 'neither')
    stats[key] += 1
    # ground truth G=2 for m4: recompute mex from children g
    gm = 0
    while gm in gvals:
        gm += 1
    if pred2 != (gm == 2):
        mismatch.append((m4, key, sorted(gvals), gm))
print('4-caps:', len(bysize[4]))
print('stats:', stats)
print('G=2 4-caps predicted both:', stats['both'], '(expected 3000)')
print('mismatches:', len(mismatch), mismatch[:5])
