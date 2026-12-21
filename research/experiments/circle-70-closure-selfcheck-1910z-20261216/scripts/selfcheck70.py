#!/usr/bin/env python3
"""Independent re-verification of K2541 (self-check, different algorithms vs
the published suffix-min DFS + det4 verifier):

1. k=4: enumerate via itertools.combinations over the sqrt34 class
   (window 0.1248 < cheapest swap 0.2527 forces W = 64-prefix + 6 of 8).
2. k=3, k=2, k=2 t=2: enumerate via DROP/ADD swap space:
   pool = 72 elements (classes <= sqrt34, sum of vector sums = 0),
   beyond = 24 elements (classes sqrt37..sqrt50).
   Every 70-subset W of the 96 elements with flo12sum(W) <= BUD corresponds
   to exactly one (A, R): A = W \\ pool, R = pool \\ W, |R| = |A| + 2,
   sum(R) - sum(A) >= poolsum - BUD =: needbase.
   sum_vec(W) = sum_vec(A) - sum_vec(R)   (since sum_vec(pool) = 0).
   all-t=1 closure: sum_vec(W) = 0  <=> sum_vec(R) = sum_vec(A).
   t=2 closure (unit ud in W, chord 2ud): sum_vec(W) = -ud.
3. Non-cyclicity of every closed candidate re-checked with an independent
   Fraction-based circumcircle test (vs published det4).
"""
import math, time
from fractions import Fraction
from functools import cmp_to_key
from itertools import combinations

E12 = 10**12
def flo12(v2): return math.isqrt(v2 * E12 * E12)

prim = []
for a in range(-9, 10):
    for b in range(-9, 10):
        if a == 0 and b == 0: continue
        if math.gcd(abs(a), abs(b)) == 1:
            prim.append((a, b, a*a + b*b))
prim.sort(key=lambda t: (t[2], t[0], t[1]))
Plo = [0]; s_ = 0
for v in prim: s_ += flo12(v[2]); Plo.append(s_)

cut = next(i for i, v in enumerate(prim) if v[2] > 50)
ELEMS = prim[:cut]
FLO = [flo12(v[2]) for v in ELEMS]
IDX = {(v[0], v[1]): i for i, v in enumerate(ELEMS)}

pool = [(v[0], v[1]) for v in ELEMS if v[2] <= 34]
beyond = [(v[0], v[1]) for v in ELEMS if v[2] > 34]
assert len(pool) == 72 and len(beyond) == 24
assert sum(v[0] for v in pool) == 0 and sum(v[1] for v in pool) == 0
poolsum = sum(FLO[IDX[v]] for v in pool)
pool_sorted = sorted(pool, key=lambda v: -FLO[IDX[v]])
topsum = [0]
for v in pool_sorted: topsum.append(topsum[-1] + FLO[IDX[v]])
print("pool vector sum = 0 OK; poolsum =", poolsum)

def angle_cmp(p, q):
    def half(v): return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
    hp, hq = half(p), half(q)
    if hp != hq: return hp - hq
    cr = p[0]*q[1] - p[1]*q[0]
    return -1 if cr > 0 else (1 if cr < 0 else 0)

def accumulate(chords):
    sc = sorted(chords, key=cmp_to_key(angle_cmp))
    verts = [(0, 0)]; x = y = 0
    for (a, b) in sc: x += a; y += b; verts.append((x, y))
    assert verts[-1] == (0, 0)
    return verts[:-1]

def cyclic_frac(vertices):
    n = len(vertices)
    pts = [(Fraction(p[0]), Fraction(p[1])) for p in vertices]
    j1 = next((j for j in range(1, n) if pts[j] != pts[0]), None)
    assert j1 is not None, "degenerate"
    j2 = None
    for j in range(j1+1, n):
        cr = (pts[j1][0]-pts[0][0])*(pts[j][1]-pts[0][1]) - (pts[j1][1]-pts[0][1])*(pts[j][0]-pts[0][0])
        if cr != 0: j2 = j; break
    assert j2 is not None, "degenerate"
    x1, y1 = pts[j1][0]-pts[0][0], pts[j1][1]-pts[0][1]
    x2, y2 = pts[j2][0]-pts[0][0], pts[j2][1]-pts[0][1]
    det = x1*y2 - x2*y1
    D = (y1*(x2*x2+y2*y2) - y2*(x1*x1+y1*y1)) / det
    E = (x2*(x1*x1+y1*y1) - x1*(x2*x2+y2*y2)) / det
    for j in range(n):
        if j in (0, j1, j2): continue
        x, y = pts[j][0]-pts[0][0], pts[j][1]-pts[0][1]
        if x*x + y*y + D*x + E*y != 0:
            return False
    return True

BUD = {k: ((4*69*408 - 239*k) * E12) // 408 for k in (2, 3, 4)}

# ---------- 1. k=4 via combinations ----------
small = [(v[0], v[1]) for v in ELEMS if v[2] <= 29]
c34 = [(v[0], v[1]) for v in ELEMS if v[2] == 34]
assert len(small) == 64 and len(c34) == 8
k4_total = k4_closed = k4_cyc = 0
for extra in combinations(c34, 6):
    W = small + list(extra)
    if sum(FLO[IDX[v]] for v in W) <= BUD[4]:
        k4_total += 1
        if sum(v[0] for v in W) == 0 and sum(v[1] for v in W) == 0:
            k4_closed += 1
            if cyclic_frac(accumulate(W)): k4_cyc += 1
print(f"k=4 combinations: enumerated={k4_total} closed={k4_closed} cyclic={k4_cyc} (expect 28/4/0)")

# ---------- 2. swap-space enumeration ----------
UNITS = [(1,0),(-1,0),(0,1),(0,-1)]

def swap_enum(bound, t2=False):
    needbase = poolsum - bound
    deficit = 2
    minflo = min(FLO[IDX[v]] for v in beyond)
    amax = 0
    while (amax+1) <= 10 and needbase + (amax+1)*minflo <= topsum[(amax+1)+deficit]:
        amax += 1
    # all add subsets of size <= amax, admissible
    addsubs = []
    for sz in range(0, amax+1):
        for A in combinations(beyond, sz):
            sa = sum(FLO[IDX[v]] for v in A)
            if needbase + sa <= topsum[sz + deficit]:
                addsubs.append((A, sa))
    print(f"  amax={amax} admissible add subsets: {len(addsubs)}")
    total = 0; closed = []; cyc = 0; t2c = []
    for A, sa in addsubs:
        r = len(A) + deficit
        need = needbase + sa
        ax = sum(v[0] for v in A); ay = sum(v[1] for v in A)
        chosen = []
        def dfs(i, cnt, s, sx, sy):
            nonlocal total, cyc
            if cnt == r:
                total += 1
                if t2:
                    d = (sx - ax, sy - ay)   # = sum_vec(W) = -ud required
                    if d in ((-1,0),(1,0),(0,-1),(0,1)):
                        ud = (-d[0], -d[1])
                        W = [v for v in pool if v not in chosen] + list(A)
                        if ud in W:
                            t2c.append((W, ud))
                            chords = list(W)
                            chords[chords.index(ud)] = (2*ud[0], 2*ud[1])
                            if cyclic_frac(accumulate(chords)): cyc += 1
                else:
                    if sx == ax and sy == ay:
                        W = [v for v in pool if v not in chosen] + list(A)
                        closed.append(W)
                        if cyclic_frac(accumulate(W)): cyc += 1
                return
            left = r - cnt
            if i + left > 72: return
            if s + (topsum[i+left] - topsum[i]) < need: return
            v = pool_sorted[i]
            chosen.append(v)
            dfs(i+1, cnt+1, s + FLO[IDX[v]], sx + v[0], sy + v[1])
            chosen.pop()
            dfs(i+1, cnt, s, sx, sy)
        dfs(0, 0, 0, 0, 0)
    return total, closed, cyc, t2c

for k in (3, 2):
    t0 = time.monotonic()
    total, closed, cyc, _ = swap_enum(BUD[k])
    print(f"k={k} swap-space: enumerated={total} closed={len(closed)} cyclic(Fraction)={cyc} ({time.monotonic()-t0:.0f}s) (expect {('4740','28','0') if k==3 else ('122288','184','0')})")

t0 = time.monotonic()
total, closed, cyc, t2c = swap_enum(BUD[2] - E12, t2=True)
print(f"k=2 t=2 swap-space: enumerated={total} closed={len(t2c)} cyclic(Fraction)={cyc} ({time.monotonic()-t0:.0f}s) (expect 476/0/0)")
print("done")
