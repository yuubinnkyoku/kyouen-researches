#!/usr/bin/env python3
# XR-8: independent exhaustive small-board enumeration n=3..12.
# All circle checks exact (canonical algebraic equality + integer-scaled sqrt intervals).
import sys, json, time
from fractions import Fraction
from math import gcd, isqrt
from functools import cmp_to_key

t0 = time.time()
def logmsg(*a): print(f"[{time.time()-t0:7.1f}s]", *a, file=sys.stderr)

b = Fraction(122901, 23956)

def canonical(radicands):
    d = {}
    for m in radicands:
        sf = m; c = 1
        r = isqrt(m)
        f = 2
        while f*f <= sf:
            while sf % (f*f) == 0:
                sf //= f*f; c *= f
            f += 1
        d[sf] = d.get(sf, 0) + c
    return {k: v for k, v in d.items() if v != 0}

def sqrt_sum_interval(radicands, s):
    L = 0
    for m in radicands:
        L += isqrt(m << (2*s))
    return L, L + len(radicands)

def cmp_sums(r1, r2, s0=64, maxesc=5):
    c1, c2 = canonical(r1), canonical(r2)
    if c1 == c2:
        return 0
    s = s0
    for _ in range(maxesc):
        L1, U1 = sqrt_sum_interval(r1, s)
        L2, U2 = sqrt_sum_interval(r2, s)
        if U1 <= L2: return -1
        if U2 <= L1: return 1
        s *= 8
    raise RuntimeError("undecided")

def sum_vs_frac(radicands, q, s0=64, maxesc=5):
    s = s0
    for _ in range(maxesc):
        L, U = sqrt_sum_interval(radicands, s)
        qn = q.numerator << s; qd = q.denominator
        if qn < L*qd: return 1
        if qn >= U*qd: return -1
        s *= 8
    raise RuntimeError("undecided")

# primitive / all vector prefix length tables (small scale: need m<=16, lengths tiny)
B = 12
prim_lengths = sorted(a*a+c*c for a in range(-B,B+1) for c in range(-B,B+1)
                     if (a,c)!=(0,0) and gcd(abs(a),abs(c))==1)
all_lengths = sorted(a*a+c*c for a in range(-B,B+1) for c in range(-B,B+1) if (a,c)!=(0,0))
# need at least 16 entries each; verify box suffices: 16th primitive length ~ sqrt(26)? ensure B covers
assert len([m for m in prim_lengths]) >= 16 and prim_lengths[15] <= 2*B*B, (prim_lengths[:16],)

def angcmp_key(u):
    # u = (ux, uy) integer vector, nonzero. atan2 order in [0, 2pi)
    ux, uy = u
    def half(x, y):
        if y > 0 and x >= 0: return 0
        if y > 0: return 0
        if y == 0 and x > 0: return 0
        return 1
    return None

def angular_sort(pts, D, ux, uy):
    # pts: list of (px, py); center = (ux/D, uy/D). Returns pts in atan2 order.
    vecs = []
    for (px, py) in pts:
        vecs.append(((px*D - ux, py*D - uy), (px, py)))
    def cmp(v1, v2):
        (x1, y1), _ = v1; (x2, y2), _ = v2
        h1 = 0 if (y1 > 0 or (y1 == 0 and x1 > 0)) else 1
        h2 = 0 if (y2 > 0 or (y2 == 0 and x2 > 0)) else 1
        if h1 != h2: return h1 - h2
        cr = x1*y2 - y1*x2
        if cr > 0: return -1
        if cr < 0: return 1
        return 0
    vecs.sort(key=cmp_to_key(cmp))
    return [p for _, p in vecs]

results = {"perN": {}, "viol": {}, "tightEqP": 0, "tightEqS": 0, "totalCircles": 0, "maxM": 0}
viol = {"vec": 0, "dir": 0, "budgetN": 0, "budgetNm1": 0, "pBound": 0, "sBound": 0, "escalate": 0}

for n in range(3, 13):
    pts = [(x, y) for x in range(n) for y in range(n)]
    N = len(pts)
    circles = {}
    for i in range(N):
        ax, ay = pts[i]; a2 = ax*ax + ay*ay
        for j in range(i+1, N):
            bx, by = pts[j]; b2 = bx*bx + by*by
            for k in range(j+1, N):
                cx, cy = pts[k]; c2 = cx*cx + cy*cy
                D = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
                if D == 0: continue
                ux = a2*(by-cy) + b2*(cy-ay) + c2*(ay-by)
                uy = a2*(cx-bx) + b2*(ax-cx) + c2*(bx-ax)
                if D < 0: D, ux, uy = -D, -ux, -uy
                g = gcd(gcd(abs(ux), abs(uy)), D)
                ux //= g; uy //= g; D //= g
                # r^2 from point A: ((ax*D-ux)^2 + (ay*D-uy)^2) / D^2
                rn = (ax*D-ux)**2 + (ay*D-uy)**2
                rd = D*D
                g2 = gcd(rn, rd); rn //= g2; rd //= g2
                key = (ux, uy, D, rn, rd)
                s = circles.get(key)
                if s is None:
                    circles[key] = {i, j, k}
                else:
                    s.add(i); s.add(j); s.add(k)
    logmsg(f"n={n}: {len(circles)} circles")
    maxm = 0
    for (ux, uy, D, rn, rd), pset in circles.items():
        m = len(pset)
        if m < 3: continue  # cannot happen but guard
        maxm = max(maxm, m)
        cpts = angular_sort([pts[i] for i in pset], D, ux, uy)
        # chord vectors
        chords = []
        for idx in range(m):
            p1 = cpts[idx]; p2 = cpts[(idx+1) % m]
            vx, vy = p2[0]-p1[0], p2[1]-p1[1]
            chords.append((vx, vy))
        lens = [vx*vx + vy*vy for (vx, vy) in chords]
        # 1. vector distinctness
        if len(set(chords)) != m: viol["vec"] += 1
        # 2. directed direction distinctness (positive multiple = same directed dir)
        dircol = False
        for x in range(m):
            for y in range(x+1, m):
                (x1, y1) = chords[x]; (x2, y2) = chords[y]
                if x1*y2 - y1*x2 == 0 and x1*x2 + y1*y2 > 0:
                    dircol = True; break
            if dircol: break
        if dircol: viol["dir"] += 1
        # 3. budget vs b*n and b*(n-1): float screen + exact
        fsum = sum(isqrt(m2 << 60) for m2 in lens) / 2**30
        if fsum >= float(b*n) - 0.01:
            if sum_vs_frac(lens, b*n) != -1: viol["budgetN"] += 1
        if fsum >= float(b*(n-1)) - 0.01:
            if sum_vs_frac(lens, b*(n-1)) != -1: viol["budgetNm1"] += 1
        # 4. P(m) <= sum  (canonical equality -> tightEq; else exact)
        pr = prim_lengths[:m]
        csum = canonical(lens); cpr = canonical(pr)
        if csum == cpr:
            results["tightEqP"] += 1
        else:
            # float screen
            fP = sum(isqrt(m2 << 60) for m2 in pr) / 2**30
            if fP > fsum + 0.001 or fP < fsum - 0.001:
                # decided by float with huge margin vs error 1e-12; still confirm sign exactly
                r = cmp_sums(pr, lens)
                if r == 1: viol["pBound"] += 1
            else:
                r = cmp_sums(pr, lens)
                if r == 1: viol["pBound"] += 1
        # 5. S(m) <= sum
        al = all_lengths[:m]
        if canonical(lens) == canonical(al):
            results["tightEqS"] += 1
        else:
            r = cmp_sums(al, lens)
            if r == 1: viol["sBound"] += 1
    results["perN"][str(n)] = {"circles": len(circles), "maxM": maxm}
    results["totalCircles"] += len(circles)
    results["maxM"] = max(results["maxM"], maxm)
    logmsg(f"n={n}: maxM={maxm} cumTotal={results['totalCircles']}")

results["violations"] = viol
json.dump(results, open("/home/user/xcheck1620z/xr/xr_exh_results.json", "w"), indent=1)
print(json.dumps(results, indent=1))
