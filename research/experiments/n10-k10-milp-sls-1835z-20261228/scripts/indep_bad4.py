"""Independent verification (method B) of the bad-4-set system on 10x10.

Bad 4-set <=> the 4x4 integer determinant |x^2+y^2, x, y, 1| vanishes
(concyclic or collinear). Counts all bad 4-sets directly over C(100,4)
subsets with pure integer arithmetic (no Fractions, no supports), then
cross-checks against the support-based count and does a bidirectional
membership check against supports.json.
"""
from itertools import combinations
import json, time

N = 10
PTS = [(x, y) for y in range(N) for x in range(N)]
Q = [x * x + y * y for x, y in PTS]

def det4(p, q, r, s):
    m = [[Q[a], PTS[a][0], PTS[a][1], 1] for a in (p, q, r, s)]
    d = 0
    for c0, sgn0 in ((0, 1), (1, -1), (2, 1), (3, -1)):
        sub = [row[:3] for i, row in enumerate(m) if i != c0]
        d3 = (sub[0][0] * (sub[1][1] * sub[2][2] - sub[1][2] * sub[2][1])
              - sub[0][1] * (sub[1][0] * sub[2][2] - sub[1][2] * sub[2][0])
              + sub[0][2] * (sub[1][0] * sub[2][1] - sub[1][1] * sub[2][0]))
        d += sgn0 * d3
    return d

t0 = time.time()
bad = []
for p, q, r, s in combinations(range(N * N), 4):
    if det4(p, q, r, s) == 0:
        bad.append((p, q, r, s))
print(f"method B: n_bad4 = {len(bad)}  time={time.time()-t0:.1f}s")

def cross(a, b, c):
    (x1, y1), (x2, y2), (x3, y3) = PTS[a], PTS[b], PTS[c]
    return (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)

n_col4 = 0
n_cir4 = 0
for (p, q, r, s) in bad:
    if cross(p, q, r) == 0 and cross(p, q, s) == 0:
        n_col4 += 1
    else:
        n_cir4 += 1
print(f"method B split: collinear4={n_col4} concyclic4={n_cir4}")

sup = json.load(open("/home/user/work/kyouen-fast/output/supports.json"))
supports = [set(l) for l in sup["lines4"]] + [set(c[1]) for c in sup["circles4"]]
from math import comb
n_line4 = sum(comb(len(s), 4) for s in supports[:len(sup["lines4"])])
n_circ4 = sum(comb(len(s), 4) for s in supports[len(sup["lines4"]):])
print(f"support-based: line4={n_line4} circ4={n_circ4} total={n_line4+n_circ4}")
assert n_line4 == n_col4 and n_circ4 == n_cir4, "MISMATCH"

badset = set(bad)
missing = 0
for (p, q, r, s) in bad:
    if not any({p, q, r, s} <= sp for sp in supports):
        missing += 1
print("bad4 not contained in any support:", missing)
extra = 0
for sp in supports:
    for quad in combinations(sorted(sp), 4):
        if quad not in badset:
            extra += 1
print("support 4-subsets that are not bad:", extra)
print("VERDICT:", "ALL MATCH" if (missing == 0 and extra == 0) else "MISMATCH")
