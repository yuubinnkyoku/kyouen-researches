#!/usr/bin/env python3
# k3probe.py — k=3 (m = p^3 * u) hypothesis scan for the C3 machine proof plan.
# Questions:
#  (H1) Is D >= 2*max(x2,x3) for ALL k=3 units (all t)?
#  (H2) Outside (alpha, beta): is W < 2*max? Which 5-subset witnesses it,
#       and does its column pattern stay in a small family per t-region?
#  (H3) Failure winners: confirm orig AND rot winner subsets achieve 2*max,
#       record their sign patterns (to design the winner checks).
import math, sys, json
from itertools import combinations
from fractions import Fraction

P3MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
UMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 50   # u = product of 3 mod 4 primes <= UMAX (single factor: u prime)

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, n+1, i)))
    return [i for i in range(n + 1) if s[i]]

def gauss_rep(p):
    B = 1
    while 2 * B * B < p:
        a2 = p - B * B; a = math.isqrt(a2)
        if a * a == a2 and math.gcd(a, B) == 1:
            return (a, B)
        B += 1
    raise ValueError("no rep for %d" % p)

def cmul(z, w): return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
def cpow(z, n):
    r = (1, 0)
    for _ in range(n): r = cmul(r, z)
    return r

def gen_points(A, B):
    term = [(1, 0)]
    for _ in [( (A, B), (A, -B), 6 )]:
        g, h, k = _
        nt = []
        for (a, b) in term:
            for j in range(k + 1):
                nt.append(cmul((a, b), cmul(cpow(g, j), cpow(h, k - j))))
        term = nt
    pts = set()
    for (a, b) in term:
        for (x, y) in ((a, b), (-b, a), (-a, -b), (b, -a)):
            if x % 4 == 0:
                pts.add((x, y))
    return pts

def span(S):
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    return max(max(xs) - min(xs), max(ys) - min(ys))

def WD_winners(pts):
    rot = [(x - y, x + y) for (x, y) in pts]
    best, bw = None, None
    for idx in combinations(range(len(pts)), 5):
        v = span([pts[i] for i in idx])
        if best is None or v < best: best, bw = v, idx
    D, dwin = None, None
    for idx in combinations(range(len(rot)), 5):
        v = span([rot[i] for i in idx])
        if D is None or v < D: D, dwin = v, idx
    return best, bw, D, dwin

def main():
    primes = [p for p in sieve(P3MAX) if p % 4 == 1]
    u3 = [q for q in sieve(UMAX) if q % 4 == 3]
    recs = []
    h1_bad = []
    for p in primes:
        A, B = gauss_rep(p)
        for u in [1] + u3[:4]:
            pts = sorted((u*x, u*y) for (x, y) in gen_points(A, B))
            if len(pts) != 14: print("n!=14", p, u, len(pts)); continue
            cols = {}
            for (x, y) in pts: cols.setdefault(x, []).append(y)
            xs = sorted(set(cols))
            Hs = {x: max(abs(y) for y in cols[x]) for x in xs}
            x1 = u*2*A*B*p*p; x2 = u*4*A*B*(A*A-B*B)*p
            d = 2*A*B; c = A*A-B*B
            x3 = u*abs(d*(d*d-3*c*c))
            m2 = 2*max(x2, x3)
            W, bw, D, dwin = WD_winners(pts)
            if D < m2: h1_bad.append((p, u, A, B, D, m2))
            recs.append(dict(p=p, u=u, A=A, B=B, t=A/B, W=W, D=D, gap=D-W,
                             x1=x1, x2=x2, x3=x3, m2=m2, fail=(D==W),
                             wincols=[pts[i][0] for i in bw], winys=[pts[i][1] for i in bw],
                             dwincols=[pts[i][0] for i in dwin], dwinys=[pts[i][1] for i in dwin],
                             upol=[pts[i][0]-pts[i][1] for i in dwin],
                             vpol=[pts[i][0]+pts[i][1] for i in dwin]))
    print("units:", len(recs), " failures:", sum(r["fail"] for r in recs))
    print("H1 (D >= 2max) violations:", len(h1_bad), h1_bad[:5])
    # H2: outside failures, W < m2 ?
    nf = [r for r in recs if not r["fail"]]
    print("H2 non-fail W < 2max:", sum(1 for r in nf if r["W"] < r["m2"]), "/", len(nf))
    # winner span value family: normalized W' = W/(u*B^6)? record span *structure*:
    # categorize by which quantity equals W
    def val_family(r):
        A, B, u, p = r["A"], r["B"], r["u"], r["p"]
        c = A*A-B*B
        H0 = u*p**3; H1 = u*c*p*p; H2 = u*abs(A**4-6*A*A*B*B+B**4)*p; H3 = u*abs(c*(A**4-14*A*A*B*B+B**4))
        x1, x2, x3 = r["x1"], r["x2"], r["x3"]
        fam = {}
        for nm, v in [("H0+H1", H0+H1), ("x1+x3", x1+x3), ("H0+H2", H0+H2),
                      ("H0+H3", H0+H3), ("x2+x3", x2+x3), ("2max", 2*max(x2,x3)),
                      ("H0+H0", 2*H0), ("x1+x1", 2*x1), ("H1+H2", H1+H2),
                      ("x1+x2", x1+x2), ("H1+H3", H1+H3), ("H2+H3", H2+H3),
                      ("x3+x3", 2*x3), ("x2+x2", 2*x2), ("H1+H1", 2*H1),
                      ("H2+H2", 2*H2), ("H3+H3", 2*H3)]:
            fam[nm] = (r["W"] == v)
        return [k for k, v in fam.items() if v]
    from collections import Counter, defaultdict
    famcnt = Counter()
    tbyfam = defaultdict(list)
    for r in recs:
        f = val_family(r)
        key = "+".join(f) if f else "OTHER"
        famcnt[key] += 1
        tbyfam[key].append(float(r["t"]))
    print("W families:", dict(famcnt))
    for k in tbyfam:
        ts = tbyfam[k]
        print("  %-12s t in [%.4f, %.4f]  count=%d  fail=%d" % (k, min(ts), max(ts), len(ts),
              sum(1 for r in recs if ("+".join(val_family(r)) if val_family(r) else "OTHER") == k and r["fail"])))
    # H3: failure winner structure
    print()
    for r in recs:
        if r["fail"]:
            print("FAIL p=%d u=%d t=%.4f m2=%d W=%d cols=%s ys=%s | rot cols=%s ys=%s" % (
                r["p"], r["u"], float(r["t"]), r["m2"], r["W"], r["wincols"], r["winys"], r["dwincols"], r["dwinys"]))
    # H2 winner column patterns for non-failures by t region
    print()
    print("non-fail winner column patterns (u=1, first 40):")
    cnt = 0
    for r in recs:
        if not r["fail"] and r["u"] == 1:
            print("  t=%.4f W=%d m2=%d cols=%s ys=%s" % (float(r["t"]), r["W"], r["m2"], r["wincols"], r["winys"]))
            cnt += 1
            if cnt >= 40: break
    with open("k3probe.json", "w") as f:
        json.dump(recs, f, default=str)
    print("K3PROBE OK")

if __name__ == "__main__":
    main()
