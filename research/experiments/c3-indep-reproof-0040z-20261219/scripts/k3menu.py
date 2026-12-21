#!/usr/bin/env python3
# k3menu.py — dense rational-t scan of the parametrized 14-point set (k=3 rung
# structure, T3a). No primality needed: for ANY coprime opposite-parity (A,B),
# the 14 points (0,+-H0), (+-xi,+-Hi) with the T3a formulas are used directly.
# For each t = A/B: compute W (orig) and D (rot) by C(14,5) brute force, then
# classify both into named candidate families:
#   W-menu: {xi, 2xi, xi+xj, xi-xj (i<j)} over x1,x2,x3  and  {Hi, 2Hi, Hi+Hj, Hi-Hj}
#   D-menu: {|s*a + r*b|} for a,b in {P1,P2,P3,M1,M2,M3,H0}, s,r in {+1,-1}
#     where Pi = xi+Hi, Mi = xi-Hi.
# Output: per-region (R1..R7) family histograms + samples.
import sys, json
from itertools import combinations
from fractions import Fraction

def elems(A, B):
    t2 = A*A; # use integer arithmetic: everything is homogeneous in B
    # We just compute integer coordinates from A,B directly (u=1 scale).
    p = A*A + B*B
    c = A*A - B*B
    d = 2*A*B
    H0 = p**3
    x1 = 2*A*B*p*p; H1 = c*p*p
    x2 = 4*A*B*c*p; H2 = abs(A**4 - 6*A*A*B*B + B**4)*p
    x3 = abs(d*(d*d - 3*c*c)); H3 = abs(c*(c*c - 3*d*d))
    return dict(H0=H0, x1=x1, H1=H1, x2=x2, H2=H2, x3=x3, H3=H3)

def points(E):
    pts = []
    for (x, H) in [(0, E["H0"]), (E["x1"], E["H1"]), (E["x2"], E["H2"]), (E["x3"], E["H3"])]:
        pts.append((x, H)); pts.append((x, -H))
        if x != 0:
            pts.append((-x, H)); pts.append((-x, -H))
    return sorted(set(pts))

def span(S):
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    return max(max(xs)-min(xs), max(ys)-min(ys))

def WD(pts):
    rot = [(x-y, x+y) for (x, y) in pts]
    W = min(span([pts[i] for i in idx]) for idx in combinations(range(len(pts)), 5))
    D = min(span([rot[i] for i in idx]) for idx in combinations(range(len(rot)), 5))
    return W, D

def wmenu(E):
    xs = [E["x1"], E["x2"], E["x3"]]
    Hs = [E["H0"], E["H1"], E["H2"], E["H3"]]
    fam = {}
    for i, v in enumerate(xs):
        fam["x%d" % (i+1)] = v; fam["2x%d" % (i+1)] = 2*v
    for i in range(3):
        for j in range(i+1, 3):
            fam["x%d+x%d" % (i+1, j+1)] = xs[i]+xs[j]
            fam["x%d-x%d" % (i+1, j+1)] = abs(xs[i]-xs[j])
    for i, v in enumerate(Hs):
        fam["H%d" % i] = v; fam["2H%d" % i] = 2*v
    for i in range(4):
        for j in range(i+1, 4):
            fam["H%d+H%d" % (i, j)] = Hs[i]+Hs[j]
            fam["H%d-H%d" % (i, j)] = abs(Hs[i]-Hs[j])
    return fam

def dmenu(E):
    P = [E["x1"]+E["H1"], E["x2"]+E["H2"], E["x3"]+E["H3"]]
    M = [E["x1"]-E["H1"], E["x2"]-E["H2"], E["x3"]-E["H3"]]
    vals = P + M + [E["H0"]]
    fam = {}
    for i, a in enumerate(vals):
        fam["2g%d" % i] = abs(2*a)
        for j in range(i+1, len(vals)):
            b = vals[j]
            fam["g%d+g%d" % (i, j)] = abs(a+b)
            fam["g%d-g%d" % (i, j)] = abs(a-b)
    return fam

# region boundaries (float, for bucketing only; exactness handled in prover)
ALPHA = 1.342923082777
MID = 1.376381920471
BETA = 1.467889825014
S3 = 3**0.5
P12 = 1 + 2**0.5
P23 = 2 + 3**0.5
def region(t):
    if t <= 1: return "R0"
    if t < ALPHA: return "R1"
    if t < MID: return "R2"
    if t < BETA: return "R3"
    if t < S3: return "R4"
    if t < P12: return "R5"
    if t < P23: return "R6"
    return "R7"

def main():
    BMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    AMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    from collections import defaultdict, Counter
    wcnt = defaultdict(Counter); dcnt = defaultdict(Counter)
    samples = defaultdict(list)
    ngap = 0; nfails = 0; nunits = 0
    fails_out = []
    for B in range(1, BMAX+1):
        for A in range(B+1, AMAX+1):
            if A % 2 == B % 2: continue
            from math import gcd
            if gcd(A, B) != 1: continue
            t = A / B
            E = elems(A, B)
            pts = points(E)
            assert len(pts) == 14, (A, B, len(pts))
            W, D = WD(pts)
            if D < W: ngap += 1; print("R0 VIOLATION", A, B)
            nunits += 1
            r = region(t)
            wm, dm = wmenu(E), dmenu(E)
            wnames = [k for k, v in wm.items() if v == W]
            dnames = [k for k, v in dm.items() if v == D]
            m2 = 2*max(E["x2"], E["x3"])
            if W == D:
                nfails += 1
                if not (ALPHA < t < BETA): fails_out.append((A, B, t, W, D))
            wcnt[r]["+".join(wnames) if wnames else "OTHER"] += 1
            dcnt[r]["+".join(dnames) if dnames else "OTHER"] += 1
            if len(samples[r]) < 4:
                samples[r].append(dict(A=A, B=B, t=t, W=W, D=D, gap=D-W, m2=m2,
                                        w=wnames, d=dnames))
    print("units:", nunits, " fails:", nfails, " fails outside (alpha,beta):", fails_out[:5], " R0viol:", ngap)
    for r in ["R1","R2","R3","R4","R5","R6","R7"]:
        print("---", r)
        print("  W:", dict(wcnt[r].most_common(12)))
        print("  D:", dict(dcnt[r].most_common(12)))
        for s in samples[r]:
            print("   t=%.4f W=%d D=%d gap=%d m2=%d w=%s d=%s" % (s["t"], s["W"], s["D"], s["gap"], s["m2"], s["w"], s["d"]))
    print("K3MENU OK")

if __name__ == "__main__":
    main()
