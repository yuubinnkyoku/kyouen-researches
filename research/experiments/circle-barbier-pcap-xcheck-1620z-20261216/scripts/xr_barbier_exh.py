#!/usr/bin/env python3
# XR for K2534 census: exhaustive n=3..12 circles, NEW Barbier budget B(n-1) and
# perim <= pi*diam (via pi <= 355/113: 113*perim <= 355*diam), tightEq float count.
# Independent of the kit's Node.js implementation (Python, exact rational/intervals).
import sys, json, time
from fractions import Fraction
from math import gcd, isqrt, sqrt as fsqrt
from functools import cmp_to_key

t0 = time.time()
def logmsg(*a): print(f"[{time.time()-t0:7.1f}s]", *a, file=sys.stderr)

B = Fraction(355, 113) * Fraction(577, 408)
assert B == Fraction(204835, 46104)

def canonical(radicands):
    d = {}
    for m in radicands:
        sf = m; c = 1
        f = 2
        while f*f <= sf:
            while sf % (f*f) == 0:
                sf //= f*f; c *= f
            f += 1
        d[sf] = d.get(sf, 0) + c
    return {k: v for k, v in d.items() if v != 0}

def sum_vs_frac(radicands, q, s0=64, maxesc=5):
    s = s0
    for _ in range(maxesc):
        L = sum(isqrt(m << (2*s)) for m in radicands)
        U = L + len(radicands)
        qn = q.numerator << s; qd = q.denominator
        if qn < L*qd: return 1
        if qn >= U*qd: return -1
        s *= 8
    raise RuntimeError("undecided")

def barbier_ok(lens, Dmax, s0=64, maxesc=5):
    """verify 113*sum sqrt(m) <= 355*sqrt(Dmax) (i.e. perim <= (355/113)*diam)."""
    s = s0
    for _ in range(maxesc):
        Ls = sum(isqrt(m << (2*s)) for m in lens)
        Ll = 113*Ls; Ul = Ll + 113*len(lens)
        Lr = 355*isqrt(Dmax << (2*s)); Ur = Lr + 355
        if Ul <= Lr: return True
        if Ll > Ur: return False
        s *= 8
    raise RuntimeError("undecided barbier")

def angular_sort(pts, D, ux, uy):
    vecs = [((px*D - ux, py*D - uy), (px, py)) for (px, py) in pts]
    def cmp(v1, v2):
        (x1, y1), _ = v1; (x2, y2), _ = v2
        h1 = 0 if (y1 > 0 or (y1 == 0 and x1 > 0)) else 1
        h2 = 0 if (y2 > 0 or (y2 == 0 and x2 > 0)) else 1
        if h1 != h2: return h1 - h2
        cr = x1*y2 - y1*x2
        return -1 if cr > 0 else (1 if cr < 0 else 0)
    vecs.sort(key=cmp_to_key(cmp))
    return [p for _, p in vecs]

# P float prefix for tightEq (prim vectors, box 12 like xr_exh)
Bx = 12
prim_small = sorted(a*a+c*c for a in range(-Bx, Bx+1) for c in range(-Bx, Bx+1)
                   if (a, c) != (0, 0) and gcd(abs(a), abs(c)) == 1)
Pf = [0.0]
acc = 0; accb = 0
for m in prim_small:
    acc += isqrt(m << 60); Pfloat = acc / 2**30
    Pf.append(Pfloat)

results = {"perN": {}, "viol": {}, "tightEqP": 0, "totalCircles": 0, "maxM": 0,
           "exactFallback": 0, "barbierExact": 0}
viol = {"vec": 0, "dir": 0, "budgetNew": 0, "barbier": 0}
fb = float(B)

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
                rn = (ax*D-ux)**2 + (ay*D-uy)**2
                rd = D*D
                g2 = gcd(rn, rd); rn //= g2; rd //= g2
                key = (ux, uy, D, rn, rd)
                s = circles.get(key)
                if s is None: circles[key] = {i, j, k}
                else:
                    s.add(i); s.add(j); s.add(k)
    maxm = 0
    for (ux, uy, D, rn, rd), pset in circles.items():
        m = len(pset)
        if m < 3: continue
        maxm = max(maxm, m)
        cpts = angular_sort([pts[i] for i in pset], D, ux, uy)
        chords = []
        for idx in range(m):
            p1 = cpts[idx]; p2 = cpts[(idx+1) % m]
            chords.append((p2[0]-p1[0], p2[1]-p1[1]))
        lens = [vx*vx + vy*vy for (vx, vy) in chords]
        if len(set(chords)) != m: viol["vec"] += 1
        dircol = False
        for x in range(m):
            for y in range(x+1, m):
                (x1, y1) = chords[x]; (x2, y2) = chords[y]
                if x1*y2 - y1*x2 == 0 and x1*x2 + y1*y2 > 0:
                    dircol = True; break
            if dircol: break
        if dircol: viol["dir"] += 1
        fsum = sum(isqrt(m2 << 60) for m2 in lens) / 2**30
        # NEW budget B*(n-1)
        bud = float(B*(n-1))
        if fsum >= bud - 0.001:
            results["exactFallback"] += 1
            if sum_vs_frac(lens, B*(n-1)) != -1: viol["budgetNew"] += 1
        # Barbier perim <= (355/113)*diam ; Dmax = max pairwise sq dist
        Dmax = 0
        for a2i in range(m):
            p1 = cpts[a2i]
            for b2i in range(a2i+1, m):
                p2 = cpts[b2i]
                dd = (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2
                if dd > Dmax: Dmax = dd
        fbarb = (355/113)*fsqrt(Dmax)
        if fsum > fbarb - 0.001:
            results["barbierExact"] += 1
            if not barbier_ok(lens, Dmax): viol["barbier"] += 1
        # tightEq float count (their convention: |sum - P(m)| < 1e-9)
        if m < len(Pf) and abs(fsum - Pf[m]) < 1e-9:
            results["tightEqP"] += 1
    results["perN"][str(n)] = {"circles": len(circles), "maxM": maxm}
    results["totalCircles"] += len(circles)
    results["maxM"] = max(results["maxM"], maxm)
    logmsg(f"n={n}: circles={len(circles)} maxM={maxm} cum={results['totalCircles']} tightEq={results['tightEqP']} viol={viol}")

results["violations"] = viol
json.dump(results, open("/home/user/xcheck1620z/xr/xr_barbier_exh_results.json", "w"), indent=1)
print(json.dumps(results, indent=1))
