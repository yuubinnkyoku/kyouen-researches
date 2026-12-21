#!/usr/bin/env python3
"""n=69 feasibility probe: enumerate all-t=1 direction sets for k in {2,3,4}
with a time cap, report counts (enumerated / closed / cyclic)."""
import math, time, sys
from functools import cmp_to_key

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

def angle_cmp(p, q):
    def half(v): return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
    hp, hq = half(p), half(q)
    if hp != hq: return hp - hq
    cr = p[0]*q[1] - p[1]*q[0]
    return -1 if cr > 0 else (1 if cr < 0 else 0)

def det4(rows):
    m = [list(r) for r in rows]; det = 1
    for col in range(4):
        piv = next((r for r in range(col, 4) if m[r][col] != 0), None)
        if piv is None: return 0
        if piv != col: m[col], m[piv] = m[piv], m[col]; det = -det
        det *= m[col][col]; inv = m[col][col]
        for r in range(col+1, 4):
            if m[r][col]:
                f = m[r][col]
                for cc in range(col, 4): m[r][cc] = m[r][cc]*inv - m[col][cc]*f
    return det

def cyclic(vertices):
    n = len(vertices); v0 = vertices[0]
    j1 = next((j for j in range(1, n) if vertices[j] != v0), None)
    assert j1 is not None
    j2 = None
    for j in range(j1+1, n):
        cr = (vertices[j1][0]-v0[0])*(vertices[j][1]-v0[1]) - (vertices[j1][1]-v0[1])*(vertices[j][0]-v0[0])
        if cr != 0: j2 = j; break
    assert j2 is not None
    def row(p):
        x, y = p[0]-v0[0], p[1]-v0[1]
        return (x, y, x*x + y*y, 1)
    for j in range(n):
        if j in (0, j1, j2): continue
        if det4([row(v0), row(vertices[j1]), row(vertices[j2]), row(vertices[j])]) != 0:
            return False
    return True

def polygon_from(chords):
    sc = sorted(chords, key=cmp_to_key(angle_cmp))
    verts = [(0, 0)]; x = y = 0
    for (a, b) in sc: x += a; y += b; verts.append((x, y))
    assert verts[-1] == (0, 0)
    return verts[:-1]

MAXLEN2 = 80
cut = next(i for i, v in enumerate(prim) if v[2] > MAXLEN2)
elems = prim[:cut]
flo = [flo12(v[2]) for v in elems]
n_el = len(elems)
print(f"elements (len^2<={MAXLEN2}): {n_el}")
print("P(69) =", Plo[69], " P(68) =", Plo[68], " e69 len2 =", elems[68][2])

sufmin = [[None]*(101) for _ in range(n_el+1)]
for i in range(n_el, -1, -1):
    sufmin[i][0] = 0
    for c in range(1, min(100, n_el - i) + 1):
        sufmin[i][c] = sufmin[i+1][c-1] + flo[i]

def enumerate_sets(m, bound, cap_s, deadline):
    out = []; chosen = []
    def dfs(i, cnt, s):
        if time.monotonic() > deadline: raise TimeoutError
        if cnt == m: out.append(tuple(chosen)); return
        if i >= n_el: return
        need = m - cnt
        if sufmin[i][need] is None or s + sufmin[i][need] > bound: return
        nxt = sufmin[i+1][need-1]
        if nxt is not None and s + flo[i] + nxt <= bound:
            chosen.append(i)
            dfs(i+1, cnt+1, s + flo[i])
            chosen.pop()
        dfs(i+1, cnt, s)
    try:
        dfs(0, 0, 0)
    except TimeoutError:
        return None
    return out

for k in (4, 3, 2):
    num = 4*68*408 - 239*k
    bound = (num * E12) // 408
    print(f"\nk={k}: bound={bound} window={(bound - Plo[69])/E12:.6f}")
    t0 = time.monotonic()
    idx = enumerate_sets(69, bound, None, t0 + 240)
    if idx is None:
        print("  TIMEOUT (>240s)")
        continue
    t1 = time.monotonic()
    print(f"  enumerated {len(idx)} in {t1-t0:.1f}s")
    closed = []
    for idxs in idx:
        vecs = [(elems[i][0], elems[i][1]) for i in idxs]
        if sum(v[0] for v in vecs) == 0 and sum(v[1] for v in vecs) == 0:
            closed.append(vecs)
    print(f"  closed {len(closed)}")
    cyc = 0
    for v in closed:
        if cyclic(polygon_from(v)): cyc += 1
    print(f"  cyclic {cyc}")
print("\ndone", time.strftime("%H:%M:%S"))
