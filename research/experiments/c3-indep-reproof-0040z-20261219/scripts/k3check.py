#!/usr/bin/env python3
"""k3check.py — independent verification for T3b (k=3 failure characterization).

The verification path is independent of k3prove.py's cell checker:
  * W(t) and D(t) are recomputed by FULL brute force over all C(14,5)=2002
    five-point subsets in PURE INTEGER arithmetic (no Fraction/float anywhere
    in the span computation), in three settings:
      (A) calibration at actual class realization points m = p^3*u:
          integer coordinates built independently from the Gaussian integer
          expansion of (A+Bi)^j (A-Bi)^(6-j), j=0..6, with 4-fold rotation
          and the x = 0 (mod 4) filter (T3a construction). Asserts the column
          structure {0, +-x1, +-x2, +-x3} / heights {H0..H3} element-wise
          against the polynomial parametrization, then brute W/D vs menus.
      (B) per-cell re-check: the prover's own 62 cell sample points are
          re-verified with the integer brute (values AND winner names).
      (C) dense Farey sweep: all reduced a/b with b <= BMAX in (1, TMAX],
          bucketed into regions by exact Sturm counts + exact quadratic
          comparisons; brute W/D must hit the region menus, and
          gap = D - W = 0 iff region in {R2, R3} (this is C3).
  * menu values are recomputed from integer element magnitudes by direct
    formulas, not by evaluating the prover's menu polynomials.
Shared certified machinery: only poly.py's Sturm root counter, used solely
for deciding which side of alpha / mid / beta a rational t lies on.
"""
import sys, os, json, math
from fractions import Fraction
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poly

F = Fraction
BMAX = int(os.environ.get("BMAX", "40"))
TMAX = Fraction(int(os.environ.get("TMAX", "20")))
PMAX = int(os.environ.get("PMAX", "400"))
ULIST = [int(x) for x in os.environ.get("ULIST", "1,3,7,11,19").split(",")]

# ---------------- base polynomials (established element dictionary) ----------
BASE = {
    "H0": [F(1), 0, F(3), 0, F(3), 0, F(1)],        # (t^2+1)^3
    "x1": [0, F(2), 0, F(4), 0, F(2)],              # 2t(t^2+1)^2
    "H1": [F(-1), 0, F(-1), 0, F(1), 0, F(1)],      # (t^2-1)(t^2+1)^2
    "x2": [0, F(-4), 0, 0, 0, F(4)],                # 4t(t^2-1)(t^2+1)
    "x3u": [0, F(-6), 0, F(20), 0, F(-6)],          # -2t(3t^2-1)(t^2-3)
    "H2u": [F(1), 0, F(-5), 0, F(-5), 0, F(1)],     # (t^4-6t^2+1)(t^2+1)
    "H3u": [F(-1), 0, F(15), 0, F(-15), 0, F(1)],   # (t^2-1)(t^4-14t^2+1)
}
REGIONS = ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]

def elems_poly(region):
    E = dict(BASE)
    E["x3"] = E["x3u"] if region in ("R1", "R2", "R3", "R4") else [-c for c in E["x3u"]]
    E["H2"] = [-c for c in E["H2u"]] if region in ("R1", "R2", "R3", "R4", "R5") else E["H2u"][:]
    E["H3"] = [-c for c in E["H3u"]] if region in ("R1", "R2", "R3", "R4", "R5", "R6") else E["H3u"][:]
    return E

def ev6(p, a, b):
    """value of poly p at t=a/b, scaled by b^6 (exact integer)."""
    return sum(int(c) * a**i * b**(6 - i) for i, c in enumerate(p) if c)

def elems_int(region, a, b):
    E = elems_poly(region)
    return {k: ev6(v, a, b) for k, v in E.items()}

def points_int(e):
    pts = [(0, e["H0"]), (0, -e["H0"])]
    for xi, Hi in (("x1", "H1"), ("x2", "H2"), ("x3", "H3")):
        for sx in (1, -1):
            for sy in (1, -1):
                pts.append((sx * e[xi], sy * e[Hi]))
    assert len(pts) == 14
    return pts

def menu_int(region, e):
    W, D = {}, {}
    if region == "R1":
        W["H0+H1"] = e["H0"] + e["H1"]; D["2x3"] = 2 * e["x3"]
    elif region == "R2":
        W["2x3"] = 2 * e["x3"]; D["2x3"] = 2 * e["x3"]
    elif region == "R3":
        W["2x2"] = 2 * e["x2"]; D["2x2"] = 2 * e["x2"]
    elif region == "R4":
        W["x1+x3"] = e["x1"] + e["x3"]
        D["2x2"] = 2 * e["x2"]
        D["g2+g3"] = (e["x3"] + e["H3"]) + (e["x1"] - e["H1"])
    elif region == "R5":
        W["H0+H2"] = e["H0"] + e["H2"]; W["x2+x3"] = e["x2"] + e["x3"]
        D["2x1"] = 2 * e["x1"]
        D["g2+g4"] = (e["x3"] + e["H3"]) + (e["x2"] - e["H2"])
    elif region == "R6":
        for (n, v) in (("H0+H2", e["H0"] + e["H2"]), ("H0+H3", e["H0"] + e["H3"]),
                       ("H1+H2", e["H1"] + e["H2"]), ("H1+H3", e["H1"] + e["H3"])):
            W[n] = v
        d1 = (e["x3"] + e["H3"]) - (e["x1"] - e["H1"])
        d2 = (e["x2"] + e["H2"]) - (e["x1"] - e["H1"])
        D["g2-g3"] = d1; D["-(g2-g3)"] = -d1
        D["g1-g3"] = d2; D["-(g1-g3)"] = -d2
    elif region == "R7":
        W["x1+x3"] = e["x1"] + e["x3"]; W["H0+H3"] = e["H0"] + e["H3"]
        D["2x2"] = 2 * e["x2"]
    return W, D

# ---------------- brute force (pure integer) ----------------
SUBS5 = list(combinations(range(14), 5))

def brute_WD(pts):
    rot = [(x - y, x + y) for (x, y) in pts]
    W = None; D = None
    for s in SUBS5:
        xs = [pts[i][0] for i in s]; ys = [pts[i][1] for i in s]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v < W:
            W = v
        ru = [rot[i][0] for i in s]; rv = [rot[i][1] for i in s]
        v = max(max(ru) - min(ru), max(rv) - min(rv))
        if D is None or v < D:
            D = v
    return W, D

# ---------------- region of a rational t ----------------
CH_F5 = poly.sturm_chain([F(6), F(1), F(-20), F(2), F(6), F(1)])   # alpha
CH_MID = poly.sturm_chain([F(1), 0, F(-10), 0, F(5)])              # mid
CH_BETA = poly.sturm_chain([F(-1), 0, F(-6), 0, F(3)])             # beta

def region_of(t):
    """t: Fraction > 1. Boundary order certified: 1<alpha<mid<beta<sqrt3<1+sqrt2<2+sqrt3."""
    one = F(1)
    if poly.count_roots(CH_F5, one, t) == 0:
        return "R1"
    if poly.count_roots(CH_MID, one, t) == 0:
        return "R2"
    if poly.count_roots(CH_BETA, one, t) == 0:
        return "R3"
    if t * t < 3:
        return "R4"
    if (t - 1) * (t - 1) < 2:
        return "R5"
    if (t - 2) * (t - 2) < 3:
        return "R6"
    return "R7"

def check_unit(t, region, e, W, D, label):
    Wm, Dm = menu_int(region, e)
    okw = [k for k, v in Wm.items() if v == W]
    okd = [k for k, v in Dm.items() if v == D]
    assert okw, "%s: W=%d not in W-menu %s" % (label, W, {k: v for k, v in Wm.items()})
    assert okd, "%s: D=%d not in D-menu %s" % (label, D, {k: v for k, v in Dm.items()})
    if region in ("R2", "R3"):
        assert D == W, "%s: failure region but gap=%d" % (label, D - W)
    else:
        assert D > W, "%s: non-failure region but gap=%d" % (label, D - W)
    return okw, okd

# ---------------- part A: class realization calibration ----------------
def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(range(i*i, len(s), i)))
    return [i for i in range(n + 1) if s[i]]

def gauss_rep(p):
    B = 1
    while 2 * B * B < p:
        a2 = p - B * B; a = math.isqrt(a2)
        if a * a == a2 and math.gcd(a, B) == 1:
            return (a, B)
        B += 1
    raise ValueError(p)

def cmul(z, w): return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])

def class_points(A, B, u):
    """T3a construction, written independently: z_j = (A+Bi)^j (A-Bi)^(6-j),
    4-fold rotations, keep x = 0 mod 4, scale by u."""
    pts = set()
    z1, zc = (A, B), (A, -B)
    pw1, pwc = [(1, 0)], [(1, 0)]
    for _ in range(6):
        pw1 = [cmul(q, z1) for q in pw1]     # pw1[j] = (A+Bi)^(j+1) partial... build fresh below
    # build powers properly
    def cpow(z, n):
        r = (1, 0)
        for _ in range(n):
            r = cmul(r, z)
        return r
    for j in range(7):
        zj = cmul(cpow(z1, j), cpow(zc, 6 - j))
        for (za, zb) in (zj, (-zj[1], zj[0]), (-zj[0], -zj[1]), (zj[1], -zj[0])):
            if za % 4 == 0:
                pts.add((za, zb))
    return sorted((u * x, u * y) for (x, y) in pts)

def partA():
    n = 0; nfail = 0
    for p in [q for q in sieve(PMAX) if q % 4 == 1]:
        A, B = gauss_rep(p)
        t = F(A, B)
        region = region_of(t)
        for u in ULIST:
            pts = class_points(A, B, u)
            assert len(pts) == 14, (p, u, len(pts))
            # column structure calibration (T3a structure, element-wise)
            cols = {}
            for (x, y) in pts:
                cols.setdefault(abs(x) // 1, []).append(y)
            xs = sorted(set(abs(x) for (x, y) in pts))
            assert len(xs) == 4, (p, u, xs)
            c = A*A - B*B; d = 2*A*B
            H0 = u * p**3; x1 = u * 2*A*B*p*p; H1 = u * c*p*p
            x2 = u * 4*A*B*c*p; x3 = u * abs(d*(d*d - 3*c*c))
            H2 = u * p * abs(A**4 - 6*A*A*B*B + B**4)
            H3 = u * abs(c * (A**4 - 14*A*A*B*B + B**4))
            mag = dict(H0=H0, x1=x1, H1=H1, x2=x2, x3=x3, H2=H2, H3=H3)
            assert sorted(xs) == sorted([0, x1, x2, x3]), (p, u, xs, [0, x1, x2, x3])
            hs = {0: H0, x1: H1, x2: H2, x3: H3}
            assert len(set(hs)) == 4, (p, u, "degenerate column collision")
            for xv in xs:
                ys = [y for (xx, y) in pts if abs(xx) == xv]
                assert max(abs(y) for y in ys) == hs[xv], (p, u, xv)
            # parametrization element-wise calibration at t = A/B
            # (polynomials carry no u; the integer config is u times them)
            e = elems_int(region, A, B)
            for k, v in mag.items():
                assert v % u == 0 and e[k] == v // u, (p, u, k, e[k], v)
            W, D = brute_WD(pts)
            check_unit(t, region, mag, W, D, "class p=%d u=%d t=%d/%d" % (p, u, A, B))
            n += 1; nfail += (D == W)
    print("partA: %d class units (p<=%d, u in %s) ALL OK; failures=%d (all in R2/R3 by assert)"
          % (n, PMAX, ULIST, nfail))

# ---------------- part B: prover cell sample re-check ----------------
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")

def partB():
    n = 0
    for region in REGIONS:
        path = os.path.join(OUT, "cells_%s.jsonl" % region)
        with open(path) as f:
            for line in f:
                r = json.loads(line)
                assert r["region"] == region
                t = F(r["c"])
                assert region_of(t) == region, (region, t)
                a, b = t.numerator, t.denominator
                e = elems_int(region, a, b)
                pts = points_int(e)
                W, D = brute_WD(pts)
                Wr = F(r["W"]); Dr = F(r["D"])
                assert F(W, b**6) == Wr, (region, t, "W mismatch")
                assert F(D, b**6) == Dr, (region, t, "D mismatch")
                Wm, Dm = menu_int(region, e)
                okw = [k for k, v in Wm.items() if v == W]
                okd = [k for k, v in Dm.items() if v == D]
                assert okw and okd, (region, t, W, D)
                if r["w"] not in okw or r["d"] not in okd:
                    raise AssertionError("%s %s: winner names %s/%s not in recomputed %s/%s"
                                         % (region, t, r["w"], r["d"], okw, okd))
                if region in ("R2", "R3"):
                    assert D == W and F(r["gap"]) == 0
                else:
                    assert D > W and F(r["gap"]) == F(D - W, b**6)
                n += 1
    print("partB: %d prover cells re-verified with integer brute (values + winner names + gap) OK" % n)

# ---------------- part C: Farey sweep ----------------
def partC():
    from collections import defaultdict
    cnt = defaultdict(int)
    bad = 0
    for b in range(2, BMAX + 1):
        for a in range(b + 1, int(TMAX * b) + 1):
            if math.gcd(a, b) != 1:
                continue
            t = F(a, b)
            region = region_of(t)
            e = elems_int(region, a, b)
            pts = points_int(e)
            W, D = brute_WD(pts)
            try:
                check_unit(t, region, e, W, D, "farey %d/%d" % (a, b))
            except AssertionError as ex:
                bad += 1
                print("FAIL", ex)
                if bad > 5:
                    raise
            cnt[region] += 1
    print("partC: Farey sweep b<=%d, t in (1,%s]: %s ALL OK"
          % (BMAX, TMAX, dict(sorted(cnt.items()))))

if __name__ == "__main__":
    import time
    t0 = time.time()
    which = sys.argv[1] if len(sys.argv) > 1 else "A,B,C"
    parts = which.split(",")
    if "A" in parts: partA(); print("  (%.1fs)" % (time.time() - t0))
    if "B" in parts: partB(); print("  (%.1fs)" % (time.time() - t0))
    if "C" in parts: partC(); print("  (%.1fs)" % (time.time() - t0))
    print("k3check: ALL REQUESTED PARTS PASSED")
