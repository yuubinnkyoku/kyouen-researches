#!/usr/bin/env python3
"""k6farey.py — exact Farey sweep for conjecture C6 (k=6 failure criterion).

Zones (exact Fraction endpoints) are the Sturm-certified intervals of
k6bounds.py: failure predicted iff t in (a1, b1) or (a2, b2).

For every swept rational t = A/B (reduced, A > B >= 1):
  - W, D computed EXACTLY by WD_fast (candidate-span binary search, exact
    integers; cross-checked against the direct C(26,5) enumeration at spot
    points);
  - assert (W == D) iff t in a zone (0 mismatches);
  - at failures: assert the W- and D-winner is the failure subset
    S1 = {0, 11, 13, 22, 24} = {(0,H0), +-(x3,-H3), +-(x6,+H6)}   (interval 1)
    S2 = {0, 19, 21, 23, 25} = {(0,H0), +-(x5,-H5), +-(x6,-H6)}   (interval 2)
    i.e. W = D = max(xspan, yspan) = max(uspan, vspan) of that subset,
    and the value is the x-span 2*max(|x3|,|x6|) resp. 2*max(|x5|,|x6|);
  - (star) support: W != 2*|H_r| for r = 0..6 (K2653 definition);
  - (P3) support: pos = #{r : 2*|H_r| < W} <= 2; record pos=2 rung pairs;
  - (P0) support: 2*|H_0| > W;
  - mod 8: failures satisfy W = 0 mod 8 (K2623); record W mod 16.

Sweep: all reduced A/B with B <= 24 in (1, 8], B <= 12 in (8, 30], plus
near-1 point 10001/10000, large-t B=1 points 31, 50, 100, 200, and
near-boundary decimals (d = 4, 6, 8 digits) around a1, b1, a2, b2, sigma6,
sqrt(3) from both sides.

Deterministic. Outputs: k6farey-log.txt, k6farey-report.json.
"""
import sys, json
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from k6core import WD_fast, brute_WD_int, points_int, MP, NPTS, DEG

def ev(key, A, B):
    p = MP[key]; v = 0
    for i, c in enumerate(p): v += c * A**i * B**(DEG - i)
    return v

with open(__file__.rsplit('/', 1)[0] + '/../outputs/k6bounds-zones.json') as f:
    Z = json.load(f)
# Z[k] is the 1e-9-wide Sturm zone around the boundary ROOT; the failure
# interval is (mid(a1 zone), mid(b1 zone)) resp. (mid(a2), mid(b2)).
mid = {k: (Fr(Z[k][0]) + Fr(Z[k][1])) / 2 for k in ('a1', 'b1', 'a2', 'b2', 'sigma6')}
A1, B1 = mid['a1'], mid['b1']
A2, B2 = mid['a2'], mid['b2']
SQRT3 = Fr(1732050807568877295274463415059, 10**30)  # not used for zone test

S1 = (0, 11, 13, 22, 24)
S2 = (0, 19, 21, 23, 25)

def in_zone(t):
    return (A1 < t < B1) or (A2 < t < B2)

def which_zone(t):
    if A1 < t < B1: return 1
    if A2 < t < B2: return 2
    return 0

def subset_spans(idx, X, Y):
    xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
    us = [X[i] - Y[i] for i in idx]; vs = [X[i] + Y[i] for i in idx]
    return (max(xs) - min(xs), max(ys) - min(ys), max(us) - min(us), max(vs) - min(vs))

# ---------------- sweep point generation ----------------
pts = []
seen = set()
def add(A, B):
    if B < 1 or A <= B: return
    g = gcd(A, B)
    if g > 1: A //= g; B //= g
    if (A, B) in seen: return
    seen.add((A, B)); pts.append((A, B))

for B in range(1, 25):
    for A in range(B + 1, 8 * B + 1):
        if gcd(A, B) == 1: add(A, B)
for B in range(1, 13):
    for A in range(8 * B + 1, 30 * B + 1):
        if gcd(A, B) == 1: add(A, B)
add(10001, 10000)
for A in (31, 50, 100, 200): add(A, 1)
# near-boundary decimals from both sides (d digits)
for name in ('a1', 'b1', 'a2', 'b2', 'sigma6'):
    m = mid[name]
    for d in (4, 6, 8):
        q = 10**d
        lo = int(m * q)          # just below m (m irrational-ish, never exact)
        add(lo, q); add(lo + 1, q)
# sqrt(3) neighborhood
m = Fr(173205080756887729352, 10**20)  # ~ sqrt3
for d in (4, 6, 8):
    q = 10**d
    lo = int(Fr(1732050807568877295274463415059, 10**30) * q)
    add(lo, q); add(lo + 1, q)

pts.sort(key=lambda ab: Fr(ab[0], ab[1]))
print(f"sweep points: {len(pts)}")

# ---------------- main sweep ----------------
nfail = 0; nok = 0; mism = 0
star_viol = []; posmax = 0; pos2pairs = {}; p0viol = []
mod16 = {}; fail_zone = {1: 0, 2: 0}
fail_pts = []
for (A, B) in pts:
    t = Fr(A, B)
    W, D = WD_fast(A, B)
    z = which_zone(t)
    isf = (W == D)
    if isf != (z != 0):
        mism += 1
        print(f"MISMATCH t={A}/{B} W==D:{isf} zone:{z}")
        continue
    X, Y = points_int(A, B)
    Hs = [abs(ev('H%d' % r, A, B)) for r in range(7)]
    # (star) / (P3) / (P0)
    for r in range(7):
        if W == 2 * Hs[r]: star_viol.append((A, B, r))
    pos = [r for r in range(7) if 2 * Hs[r] < W]
    if len(pos) > posmax: posmax = len(pos)
    if len(pos) == 2:
        pr = tuple(pos); pos2pairs[pr] = pos2pairs.get(pr, 0) + 1
    if 2 * Hs[0] <= W: p0viol.append((A, B))
    if isf:
        nfail += 1
        fail_zone[z] += 1
        idx = S1 if z == 1 else S2
        sx, sy, su, sv = subset_spans(idx, X, Y)
        assert W == max(sx, sy) == max(su, sv) == D, (A, B, W, D, sx, sy, su, sv)
        assert W == sx, (A, B, "y-span attains", sx, sy)
        if z == 1:
            x3 = abs(ev('x3', A, B)); x6 = abs(ev('x6', A, B))
            assert W == 2 * max(x3, x6), (A, B)
        else:
            x5 = abs(ev('x5', A, B)); x6 = abs(ev('x6', A, B))
            assert W == 2 * max(x5, x6), (A, B)
        assert W % 8 == 0, (A, B, W % 8)
        mod16[W % 16] = mod16.get(W % 16, 0) + 1
        fail_pts.append([A, B, z])
    else:
        nok += 1

print(f"checked {len(pts)} points: {nfail} failures ({fail_zone}), {nok} ok, {mism} mismatches")
assert mism == 0, "zone model mismatch"
print(f"(star) violations: {len(star_viol)}   (P3) max pos: {posmax}   (P0) violations: {len(p0viol)}")
assert not star_viol and posmax <= 2 and not p0viol
print(f"failure W mod 16 distribution: {sorted(mod16.items())}")
print(f"pos=2 rung pairs (all points): {sorted((list(k), v) for k, v in pos2pairs.items())}")

# ---------------- spot cross-check: WD_fast vs direct enumeration ------------
spot = [(17, 10), (5, 3), (7, 4), (33, 20), (333, 100), (349, 100),
        (3, 2), (7, 2), (101, 100), (30, 1), (10001, 10000), (199, 1)]
for (A, B) in spot:
    W1, D1 = WD_fast(A, B)
    W2, D2 = brute_WD_int(A, B)
    assert (W1, D1) == (W2, D2), (A, B, (W1, D1), (W2, D2))
    print(f"spot {A}/{B}: WD_fast == brute  W==D:{W1==D2} OK")

report = {
    "points": len(pts), "failures": nfail, "fail_zone": fail_zone, "mismatches": mism,
    "star_violations": len(star_viol), "max_pos": posmax, "p0_violations": len(p0viol),
    "mod16": mod16, "pos2_pairs": {"/".join(map(str, k)): v for k, v in sorted(pos2pairs.items())},
    "fail_points": fail_pts,
    "spot": [[A, B] for A, B in spot],
}
with open(__file__.rsplit('/', 1)[0] + '/../outputs/k6farey-report.json', 'w') as f:
    json.dump(report, f, indent=1)
    f.write("\n")
print("report written to outputs/k6farey-report.json")
print("K6FAREY OK")
