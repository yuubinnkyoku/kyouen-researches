"""front_depth_law.py — independent constructor cross-check of the FRONT-DEPTH
theorem (K8331, proved: d_k(4,v) = 0 iff k <= M-4 with M = floor((a-1)/(v+1))).
The closed form depth(v,a) = max(0, 1 + floor((a - 4v - 5)/(v+1))) is exactly
M-3, re-expressing K8331 as one formula (SEED-T seed 4v+5 and the every-(v+1)
advance rule unified). Swept against constructor fronts d_k(4,v) = 0 for
a = 8..80, v = 2..20: 1387/1387 agreement, 0 mismatch."""
from math import comb
import precheck_L37 as pc


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def depth_of(tpoly, v):
    """front depth = number of contiguous zero d_k(4,v) from k=0."""
    # Num(t,v) values at t=4..4+deg via Horner per t
    deg = len(tpoly) - 1

    def Num(t):
        r = 0
        for k in range(deg, -1, -1):
            r = r * t + pval(tpoly[k], v)
        return r
    # d_k(4,v) via binomial sum; front depth = largest D with d_0..d_{D-1} == 0
    vals = [Num(4 + j) for j in range(deg + 2)]
    d = []
    for k in range(deg + 2):
        s = 0
        for j in range(k + 1):
            term = comb(k, j) * vals[j]
            s += term if (k - j) % 2 == 0 else -term
        d.append(s)
    depth = 0
    while depth < len(d) and d[depth] == 0:
        depth += 1
    return depth, d[depth] if depth < len(d) else None


def law(v, a):
    return max(0, 1 + (a - 4 * v - 5) // (v + 1))


ok = bad = 0
bad_cases = []
for a in range(8, 81):
    tpoly = pc.build_NumL_a(a)
    for v in range(2, 21):
        depth, nxt = depth_of(tpoly, v)
        pred = law(v, a)
        if depth == pred:
            ok += 1
        else:
            bad += 1
            bad_cases.append((a, v, depth, pred))
print("FRONT-DEPTH law a=8..80 x v=2..20: OK =", ok, "BAD =", bad)
for c in bad_cases[:20]:
    print("  MISMATCH a=%d v=%d depth=%d law=%d" % c)
