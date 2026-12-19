#!/usr/bin/env python3
"""k3prove.py — universal machine proof of C3 (k=3 failure characterization).

CLAIM (proved for the parametrized 14-point set over all real t > 1 in the open
cells, plus all rational t > 1 including rational breakpoints; see proof.md):
  X(t) = {(0,+-H0), (+-x1,+-H1), (+-x2,+-H2), (+-x3,+-H3)} with (uB^6-scaled)
  H0=(t^2+1)^3, x1=2t(t^2+1)^2, H1=(t^2-1)(t^2+1)^2, x2=4t(t^2-1)(t^2+1),
  x3=|2t(10t^2-3t^4-3)|, H2=|(t^4-6t^2+1)(t^2+1)|,
  H3=|(t^2-1)(t^4-14t^2+1)|  (abs resolved per region).
  W = min_{|S|=5} max(range_x, range_y), D = min_{|S|=5} max(range_u, range_v),
  (u,v) = (x-y, x+y).  gap = D - W.  Then failure (gap = 0) iff t in (alpha,beta):
  alpha = unique root in (1, 3/2) of t^5+6t^4+2t^3-20t^2+t+6,
  beta  = sqrt(1 + 2*sqrt(3)/3) (unique root in (1,2) of 3t^4-6t^2-1),
  and on failure W = D = 2*max(x2,x3).  Outside (alpha,beta), W and D have the
  per-cell closed forms from the region menus and gap > 0.

Regions: R1=(1,alpha) R2=(alpha,mid) R3=(mid,beta) R4=(beta,sqrt3)
  R5=(sqrt3,1+sqrt2) R6=(1+sqrt2,2+sqrt3) R7=(2+sqrt3,inf), mid=sqrt(1+2sqrt5/5).

Method (failchar.py architecture; exact Fraction arithmetic, no floats):
  atoms = order atoms (pool diffs, T=0) + clique atoms (pool diff - menuT)
          + gap atoms (D-menu x W-menu diffs), over pools
          xpool={0,+-x1,+-x2,+-x3}, ypool={+-H0..+-H3},
          uvpool={+-H0} u {+-xi+-Hi} (u-values of the 14 points; v-pool equal).
  Complete cell decomposition per region w.r.t. all atom roots (Sturm
  isolation; same-root zones merged by exact gcd; boundary-coincident roots
  dropped; zones and rational roots separated from boundary brackets on
  demand).  Per cell, exact evaluation at a certified interior rational sample:
    (1) brute W, D over the 2002 five-subsets (exact Fractions);
    (2) menu match w*, d* (value equality at the sample);
    (3) clique check: no 5-subset with span < w* (orig) / rot-span < d*
        => W >= w*, D >= d* on the whole cell (adjacency is cell-constant);
    (4) exhibit: the argmin subsets have span <= w*, <= d* on the whole cell
        (their pair-diff atoms are in the atom set, sign-constant, <= 0)
        => W <= w*, D <= d*;
    (5) gap = d* - w* > 0 (complement) or W = D = 2max (R2/R3).
  Rational breakpoints are checked by direct exact brute force at the point
  (the close-relation only shrinks there, so the adjacent cell proofs persist,
  and the direct check closes the point itself).  R7's tail cell (above all
  Cauchy bounds) is sampled and audited to contain no atom root.

All computations deterministic; reruns byte-identical (except timing).
"""
import sys, os, json, time, pickle, math
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "outputs")
WRK = os.path.join(ROOT, "work")
os.makedirs(OUT, exist_ok=True)
os.makedirs(WRK, exist_ok=True)

def P(*cs):
    r = [F(c) for c in cs]
    while r and r[-1] == 0:
        r.pop()
    return r

# ---------------- boundary polynomials ----------------
F5  = P(6, 1, -20, 2, 6, 1)    # alpha: t^5+6t^4+2t^3-20t^2+t+6
GM  = P(1, 0, -10, 0, 5)       # mid:  5t^4-10t^2+1
GB  = P(-1, 0, -6, 0, 3)       # beta: 3t^4-6t^2-1
S3  = P(-3, 0, 1)              # sqrt(3)
P12 = P(-1, -2, 1)             # 1+sqrt(2)
P23 = P(1, -4, 1)              # 2+sqrt(3)

BOUND_INIT = {
    "alpha": (F5,  (F(1), F(3, 2))),
    "mid":   (GM,  (F(1), F(2))),
    "beta":  (GB,  (F(1), F(2))),
    "s3":    (S3,  (F(1), F(2))),
    "p12":   (P12, (F(2), F(3))),
    "p23":   (P23, (F(3), F(4))),
}

class Bound:
    """Algebraic boundary root with a mutable isolating bracket."""
    def __init__(self, name, poly, lo, hi):
        self.name = name
        self.poly = [F(c) for c in to_int_poly(squarefree([F(c) for c in poly]))]
        self.chain = sturm_chain(self.poly)
        self.lo = F(lo); self.hi = F(hi)
        assert count_roots(self.chain, self.lo, self.hi) == 1, name
    def tighten(self, width=F(1, 10000)):
        while self.hi - self.lo > width:
            m = (self.lo + self.hi) / 2
            if count_roots(self.chain, self.lo, m) == 1:
                self.hi = m
            else:
                self.lo = m
    def separate_from(self, x):
        """Refine until rational x is strictly outside the bracket."""
        for _ in range(500):
            if x < self.lo or x > self.hi:
                return True
            m = (self.lo + self.hi) / 2
            if count_roots(self.chain, self.lo, m) == 1:
                self.hi = m
            else:
                self.lo = m
        return False

def certify_boundaries(log):
    bs = {}
    for name, (poly, (lo, hi)) in BOUND_INIT.items():
        b = Bound(name, poly, lo, hi)
        b.tighten(F(1, 10000))
        bs[name] = b
    f5b = bs["alpha"]
    a_in = count_roots(f5b.chain, F(1), F(3, 2))
    a_hi = count_roots(f5b.chain, F(3, 2), F(10))
    log.append("alpha: roots in (1,3/2)=%d (want 1), roots in (3/2,10)=%d (want 0), bracket (%s, %s)"
               % (a_in, a_hi, f5b.lo, f5b.hi))
    assert a_in == 1 and a_hi == 0
    for nm in ("mid", "beta", "s3", "p12", "p23"):
        b = bs[nm]
        log.append("%s: bracket (%s, %s) width %s" % (nm, b.lo, b.hi, b.hi - b.lo))
        assert count_roots(b.chain, b.lo, b.hi) == 1
    order = ["alpha", "mid", "beta", "s3", "p12", "p23"]
    for a, b in zip(order, order[1:]):
        assert bs[a].hi < bs[b].lo, (a, b)
    log.append("boundary order certified: " + " < ".join(order))
    # identity check: H0+H1-2x3 = 2t*f5 (on regions with x3 = x3u)
    H0 = P(1, 0, 3, 0, 3, 0, 1)
    H1 = P(-1, 0, -1, 0, 1, 0, 1)
    x3u = P(0, -6, 0, 20, 0, -6)
    lhs = psub(padd(H0, H1), pmul([F(2)], x3u))
    rhs = pmul([F(0), F(2)], F5)
    assert psub(lhs, rhs) == [], "identity H0+H1-2x3=2t*f5 failed"
    log.append("identity certified: H0+H1-2x3 = 2t*f5 (alpha is the H0+H1=2x3 crossing)")
    return bs

# ---------------- elements / pools / menus / atoms ----------------
def elems_for(region):
    H0 = P(1, 0, 3, 0, 3, 0, 1)
    x1 = P(0, 2, 0, 4, 0, 2)
    H1 = P(-1, 0, -1, 0, 1, 0, 1)
    x2 = P(0, -4, 0, 0, 0, 4)
    x3u = P(0, -6, 0, 20, 0, -6)
    H2u = P(1, 0, -5, 0, -5, 0, 1)
    H3u = P(-1, 0, 15, 0, -15, 0, 1)
    x3 = x3u if region in ("R1", "R2", "R3", "R4") else pneg(x3u)
    H2 = pneg(H2u) if region in ("R1", "R2", "R3", "R4", "R5") else H2u[:]
    H3 = pneg(H3u) if region in ("R1", "R2", "R3", "R4", "R5", "R6") else H3u[:]
    return dict(H0=H0, x1=x1, H1=H1, x2=x2, H2=H2, H3=H3, x3=x3)

def _pkey(p):
    """Sign-preserving exact key of a Fraction-coefficient polynomial."""
    return tuple((c.numerator, c.denominator) for c in p) if p else ()

def dedupe(polys):
    seen = set()
    out = []
    for p in polys:
        k = _pkey(p)
        if k in seen:
            continue
        seen.add(k)
        out.append(p)
    return out

def pools_of(E):
    xp = dedupe([P(0), E["x1"], pneg(E["x1"]), E["x2"], pneg(E["x2"]),
                 E["x3"], pneg(E["x3"])])
    yp = []
    for h in ("H0", "H1", "H2", "H3"):
        yp += [E[h], pneg(E[h])]
    yp = dedupe(yp)
    uvp = [E["H0"], pneg(E["H0"])]
    for xi, Hi in (("x1", "H1"), ("x2", "H2"), ("x3", "H3")):
        uvp += [psub(E[xi], E[Hi]), padd(E[xi], E[Hi]),
                psub(pneg(E[xi]), E[Hi]), psub(pneg(E[xi]), pneg(E[Hi]))]
    uvp = dedupe(uvp)
    assert len(xp) == 7 and len(yp) == 8 and len(uvp) == 14, (len(xp), len(yp), len(uvp))
    return xp, yp, uvp

def points_of(E):
    pts = [(P(0), E["H0"]), (P(0), pneg(E["H0"]))]
    for xi, Hi in (("x1", "H1"), ("x2", "H2"), ("x3", "H3")):
        x, H = E[xi], E[Hi]
        pts += [(x, H), (x, pneg(H)), (pneg(x), H), (pneg(x), pneg(H))]
    assert len(pts) == 14
    return pts

def menus_of(region, E):
    W, D = {}, {}
    two = lambda p: pmul([F(2)], p)
    if region == "R1":
        W["H0+H1"] = padd(E["H0"], E["H1"])
        D["2x3"] = two(E["x3"])
    elif region == "R2":
        W["2x3"] = two(E["x3"]); D["2x3"] = two(E["x3"])
    elif region == "R3":
        W["2x2"] = two(E["x2"]); D["2x2"] = two(E["x2"])
    elif region == "R4":
        W["x1+x3"] = padd(E["x1"], E["x3"])
        D["2x2"] = two(E["x2"])
        D["g2+g3"] = padd(padd(E["x3"], E["H3"]), psub(E["x1"], E["H1"]))
    elif region == "R5":
        W["H0+H2"] = padd(E["H0"], E["H2"])
        W["x2+x3"] = padd(E["x2"], E["x3"])
        D["2x1"] = two(E["x1"])
        D["g2+g4"] = padd(padd(E["x3"], E["H3"]), psub(E["x2"], E["H2"]))
    elif region == "R6":
        W["H0+H2"] = padd(E["H0"], E["H2"])
        W["H0+H3"] = padd(E["H0"], E["H3"])
        W["H1+H2"] = padd(E["H1"], E["H2"])
        W["H1+H3"] = padd(E["H1"], E["H3"])
        d1 = psub(padd(E["x3"], E["H3"]), psub(E["x1"], E["H1"]))
        d2 = psub(padd(E["x2"], E["H2"]), psub(E["x1"], E["H1"]))
        D["g2-g3"] = d1; D["-(g2-g3)"] = pneg(d1)
        D["g1-g3"] = d2; D["-(g1-g3)"] = pneg(d2)
    elif region == "R7":
        W["x1+x3"] = padd(E["x1"], E["x3"])
        W["H0+H3"] = padd(E["H0"], E["H3"])
        D["2x2"] = two(E["x2"])
    return W, D

def atoms_of(E, Wm, Dm):
    xp, yp, uvp = pools_of(E)
    A = {}
    def add(p):
        if not p:
            return
        k = tuple(to_int_poly(p))
        if k not in A:
            A[k] = p
    for pool in (xp, yp, uvp):
        for a in pool:
            for b in pool:
                if a is b:
                    continue
                add(psub(a, b))
    for T in Wm.values():
        for pool in (xp, yp):
            for a in pool:
                for b in pool:
                    add(psub(psub(a, b), T))
    for T in Dm.values():
        for a in uvp:
            for b in uvp:
                add(psub(psub(a, b), T))
    for w in Wm.values():
        for d in Dm.values():
            add(psub(d, w))
    return A

def region_bounds(name, bs):
    if name == "R1":
        return ("rat", F(1)), ("bound", bs["alpha"])
    if name == "R2":
        return ("bound", bs["alpha"]), ("bound", bs["mid"])
    if name == "R3":
        return ("bound", bs["mid"]), ("bound", bs["beta"])
    if name == "R4":
        return ("bound", bs["beta"]), ("bound", bs["s3"])
    if name == "R5":
        return ("bound", bs["s3"]), ("bound", bs["p12"])
    if name == "R6":
        return ("bound", bs["p12"]), ("bound", bs["p23"])
    if name == "R7":
        return ("bound", bs["p23"]), ("inf", None)
    raise ValueError(name)

# ---------------- root classification ----------------
def zone_pos(zone, chain, sf_atom, bnd):
    """Position of the zone root w.r.t. endpoint bnd.
    Returns ('below', a, b) | ('above', a, b) | ('eq', a, b) with the zone
    possibly refined (always still isolating the same single root)."""
    a, b = zone
    if bnd[0] == "rat":
        r = bnd[1]
        for _ in range(500):
            if b <= r:
                return ("below", a, b)
            if a > r:
                return ("above", a, b)
            m = (a + b) / 2
            if count_roots(chain, a, m) == 1:
                b = m
            else:
                a = m
        raise RuntimeError("zone_pos(rat) no converge")
    B = bnd[1]
    for _ in range(500):
        if b <= B.lo:
            return ("below", a, b)
        if a >= B.hi:
            return ("above", a, b)
        g = pgcd(sf_atom, B.poly)
        if len(g) > 1:
            gch = sturm_chain([F(c) for c in to_int_poly(g)])
            lo2, hi2 = max(a, B.lo), min(b, B.hi)
            if lo2 < hi2 and count_roots(gch, lo2, hi2) >= 1:
                return ("eq", a, b)
        if (b - a) >= (B.hi - B.lo):
            m = (a + b) / 2
            if count_roots(chain, a, m) == 1:
                b = m
            else:
                a = m
        else:
            m = (B.lo + B.hi) / 2
            if count_roots(B.chain, B.lo, m) == 1:
                B.hi = m
            else:
                B.lo = m
    raise RuntimeError("zone_pos no converge")

def rat_pos(r, bnd):
    if bnd[0] == "rat":
        return "above" if r > bnd[1] else "below"
    B = bnd[1]
    if r < B.lo:
        return "below"
    if r > B.hi:
        return "above"
    assert B.separate_from(r), "rat vs boundary separate failed"
    return "below" if r < B.lo else "above"

def collect_breakpoints(region, atoms, Lbnd, Rbnd, log):
    """All atom roots strictly inside the open region, as sorted breakpoints.
    Returns (bps, audit) with bps = [('R', r) | ('Z', lo, hi)] sorted by lo,
    audit = dict with per-atom root accounting."""
    lo = Lbnd[1] if Lbnd[0] == "rat" else Lbnd[1].lo
    if Rbnd[0] == "inf":
        cbmax = F(0)
        for p in atoms.values():
            ip = to_int_poly(p)
            m = max(abs(c) for c in ip[:-1]) if len(ip) > 1 else F(0)
            cb = F(m, abs(ip[-1])) + 1
            if cb > cbmax:
                cbmax = cb
        hi = cbmax + 1
        log.append("R7: outer window hi (max Cauchy bound + 1) = %s" % hi)
    else:
        hi = Rbnd[1] if Rbnd[0] == "rat" else Rbnd[1].hi
    rat_bps = []
    zones = []  # [lo, hi, chain, sf_atom] (mutable lists)
    total = kept = eqdrop = outdrop = 0
    t0 = time.time()
    for k, p in atoms.items():
        ip = to_int_poly(p)
        sf = [F(c) for c in to_int_poly(squarefree([F(c) for c in ip]))]
        ivs, rr = isolate_roots(p, lo, hi)
        total += len(ivs) + len(rr)
        for r in rr:
            pL = rat_pos(r, Lbnd)
            pR = rat_pos(r, Rbnd) if Rbnd[0] != "inf" else "above"
            insideL = (pL == "above")
            insideR = (Rbnd[0] == "inf") or (pR == "below")
            if insideL and insideR:
                rat_bps.append(r); kept += 1
            else:
                outdrop += 1
        if len(sf) > 1:
            ch = sturm_chain(sf)
            for (a, b) in ivs:
                v = zone_pos((a, b), ch, sf, Lbnd)
                if v[0] == "below":
                    outdrop += 1
                    continue
                if v[0] == "eq":
                    eqdrop += 1
                    continue
                za, zb = v[1], v[2]
                if Rbnd[0] != "inf":
                    v2 = zone_pos((za, zb), ch, sf, Rbnd)
                    if v2[0] == "above" or v2[0] == "eq":
                        if v2[0] == "eq":
                            eqdrop += 1
                        else:
                            outdrop += 1
                        continue
                    za, zb = v2[1], v2[2]
                zones.append([za, zb, ch, sf])
                kept += 1
    log.append("roots: total in window=%d kept=%d eqdrop=%d outdrop=%d zones=%d rat=%d (%.1fs)"
               % (total, kept, eqdrop, outdrop, len(zones), len(set(rat_bps)), time.time() - t0))
    assert total == kept + eqdrop + outdrop, (total, kept, eqdrop, outdrop)
    # merge same-root zones / separate distinct-root zones
    zones.sort(key=lambda z: (z[0], z[1]))
    merged = []
    for z in zones:
        placed = False
        for m in merged:
            if z[0] >= m[1]:
                continue  # z is right of m; try later m's
            if z[1] <= m[0]:
                break      # z is left of m: cannot happen (sorted by lo) but safe
            # overlap with m: same root?
            g = pgcd(z[3], m[3])
            same = False
            if len(g) > 1:
                gch = sturm_chain([F(c) for c in to_int_poly(g)])
                lo2, hi2 = max(z[0], m[0]), min(z[1], m[1])
                if lo2 < hi2 and count_roots(gch, lo2, hi2) >= 1:
                    same = True
            if same:
                ga, gb = max(z[0], m[0]), min(z[1], m[1])
                gch2 = sturm_chain([F(c) for c in to_int_poly(g)])
                while gb - ga > F(1, 10**12):
                    mm = (ga + gb) / 2
                    if count_roots(gch2, ga, mm) == 1:
                        gb = mm
                    else:
                        ga = mm
                m[0] = ga if ga > m[0] else m[0]
                m[1] = gb if gb < m[1] else m[1]
                placed = True
                break
            # distinct roots: refine BOTH zones (alternating by width) until
            # disjoint (terminates: distinct roots have positive distance)
            ok = False
            for _ in range(600):
                if z[1] <= m[0] or z[0] >= m[1]:
                    ok = True
                    break
                if (z[1] - z[0]) >= (m[1] - m[0]):
                    mm = (z[0] + z[1]) / 2
                    if count_roots(z[2], z[0], mm) == 1:
                        z[1] = mm
                    else:
                        z[0] = mm
                else:
                    mm = (m[0] + m[1]) / 2
                    if count_roots(m[2], m[0], mm) == 1:
                        m[1] = mm
                    else:
                        m[0] = mm
            if not ok:
                raise RuntimeError("zone separation no converge")
            if z[0] >= m[1]:
                continue  # now right of m
            break  # left of m: insert before
        if not placed:
            # insert keeping sort by lo
            out = []
            ins = False
            for m in merged:
                if not ins and z[0] < m[0]:
                    out.append(z); ins = True
                out.append(m)
            if not ins:
                out.append(z)
            merged = out
    # zones must be pairwise disjoint now
    for i in range(len(merged) - 1):
        assert merged[i][1] <= merged[i + 1][0], ("zone overlap", i)
    # separate zones from rational breakpoints
    for m in merged:
        for r in set(rat_bps):
            ok = False
            for _ in range(500):
                if r <= m[0] or r >= m[1]:
                    ok = True
                    break
                mm = (m[0] + m[1]) / 2
                if count_roots(m[2], m[0], mm) == 1:
                    m[1] = mm
                else:
                    m[0] = mm
            if not ok:
                raise RuntimeError("zone vs rat no converge")
    bps = [("R", r) for r in sorted(set(rat_bps))] + \
          [("Z", m[0], m[1]) for m in merged]
    bps.sort(key=lambda b: (b[1], 0 if b[0] == "R" else 1))
    log.append("breakpoints: %d (%d rational, %d zones)" %
               (len(bps), len(set(rat_bps)), len(merged)))
    return bps, dict(total=total, kept=kept, eqdrop=eqdrop, outdrop=outdrop)

def build_cells(region, Lbnd, Rbnd, bps, atoms, log):
    """Certified interior sample point for each open cell of the region."""
    # lower sampling edge: strictly inside region
    if Lbnd[0] == "rat":
        ledge = Lbnd[1]
    else:
        B = Lbnd[1]
        ledge = B.hi
        for bp in bps:
            blo = bp[1]
            if blo <= B.hi:
                assert B.separate_from(blo), "L bracket vs bp"
        # after separation, assert
        for bp in bps:
            assert bp[1] > B.hi or (bp[0] == "Z" and bp[1] > B.lo and bp[2] < B.lo) or bp[1] >= B.hi, bp
    # recompute ledge after possible refinements
    if Lbnd[0] == "bound":
        ledge = Lbnd[1].hi
    cells = []
    prev = ledge
    for bp in bps:
        blo = bp[1]
        assert blo >= prev, ("breakpoint order", bp, prev)
        if blo > prev:
            cells.append(((prev + blo) / 2, "mid"))
        prev = bp[2] if bp[0] == "Z" else bp[1]
    if Rbnd[0] == "inf":
        cbmax = F(0)
        for p in atoms.values():
            ip = to_int_poly(p)
            m = max(abs(c) for c in ip[:-1]) if len(ip) > 1 else F(0)
            cb = F(m, abs(ip[-1])) + 1
            if cb > cbmax:
                cbmax = cb
        samp = (max(prev, cbmax) + cbmax) / 2 + 1
        # audit: no atom root in (prev, inf) beyond breakpoints is guaranteed by
        # Cauchy; verify sample above all bounds and no roots in (prev, samp)
        assert samp > cbmax
        bad = 0
        for p in atoms.values():
            ip = to_int_poly(p)
            sf = [F(c) for c in to_int_poly(squarefree([F(c) for c in ip]))]
            if len(sf) > 1:
                ch = sturm_chain(sf)
                if count_roots(ch, prev, samp + F(10**6)):
                    bad += 1
        assert bad == 0, "roots in R7 tail"
        cells.append((samp, "tail"))
    else:
        redge = Rbnd[1] if Rbnd[0] == "rat" else Rbnd[1].lo
        assert redge >= prev
        if redge > prev:
            cells.append(((prev + redge) / 2, "mid"))
    # verify samples strictly inside region
    for (c, tag) in cells:
        if Lbnd[0] == "rat":
            assert c > Lbnd[1]
        else:
            assert c > Lbnd[1].hi
        if Rbnd[0] != "inf":
            if Rbnd[0] == "rat":
                assert c < Rbnd[1]
            else:
                assert c < Rbnd[1].lo
    log.append("cells: %d" % len(cells))
    return cells

# ---------------- per-cell exact checks ----------------
COMBOS = list(combinations(range(14), 5))
PAIRS10 = []
for idx in COMBOS:
    ps = []
    for a in range(5):
        for b in range(a + 1, 5):
            ps.append((idx[a], idx[b]))
    PAIRS10.append(ps)

def brute_span(X, Y):
    best = None; bidx = None
    for n, idx in enumerate(COMBOS):
        i, j, k, l, m = idx
        rx = max(X[i], X[j], X[k], X[l], X[m]) - min(X[i], X[j], X[k], X[l], X[m])
        ry = max(Y[i], Y[j], Y[k], Y[l], Y[m]) - min(Y[i], Y[j], Y[k], Y[l], Y[m])
        v = rx if rx >= ry else ry
        if best is None or v < best:
            best = v; bidx = n
    return best, bidx

def no5clique(X, Y, T):
    n = 14
    adj = [[False] * n for _ in range(n)]
    for p in range(n):
        Xp, Yp = X[p], Y[p]
        for q in range(p + 1, n):
            if (X[p] - X[q] < T) and (X[q] - X[p] < T) and (Y[p] - Y[q] < T) and (Y[q] - Y[p] < T):
                adj[p][q] = adj[q][p] = True
    for idx in COMBOS:
        i, j, k, l, m = idx
        a = adj
        if a[i][j] and a[i][k] and a[i][l] and a[i][m] and \
           a[j][k] and a[j][l] and a[j][m] and a[k][l] and a[k][m] and a[l][m]:
            return idx
    return None

def eval_set(pts, c):
    X, Y, U, V = [], [], [], []
    for (px, py) in pts:
        x = peval(px, c); y = peval(py, c)
        X.append(x); Y.append(y)
        U.append(x - y); V.append(x + y)
    den = 1
    for v in X + Y + U + V:
        den = den * v.denominator // math.gcd(den, v.denominator)
    Xi = [int(v * den) for v in X]
    Yi = [int(v * den) for v in Y]
    Ui = [int(v * den) for v in U]
    Vi = [int(v * den) for v in V]
    return X, Y, U, V, Xi, Yi, Ui, Vi, den

def check_point(cfg, c, tag):
    region = cfg["region"]
    X, Y, U, V, Xi, Yi, Ui, Vi, den = eval_set(cfg["pts"], c)
    Wb, widx = brute_span(Xi, Yi)
    Db, didx = brute_span(Ui, Vi)
    assert Db >= Wb, ("R0 sanity violated", region, c)
    Wm, Dm = cfg["Wmenu"], cfg["Dmenu"]
    wname = [nm for nm, p in Wm.items() if peval(p, c) * den == Wb]
    dname = [nm for nm, p in Dm.items() if peval(p, c) * den == Db]
    assert wname, ("W menu miss", region, str(c), str(F(Wb, den)), {nm: str(peval(p, c)) for nm, p in Wm.items()})
    assert dname, ("D menu miss", region, str(c), str(F(Db, den)), {nm: str(peval(p, c)) for nm, p in Dm.items()})
    okw = okd = None
    for nm in wname:
        T = peval(Wm[nm], c) * den
        if no5clique(Xi, Yi, T) is None:
            okw = nm
            break
    assert okw, ("W clique fail", region, str(c), wname)
    for nm in dname:
        T = peval(Dm[nm], c) * den
        if no5clique(Ui, Vi, T) is None:
            okd = nm
            break
    assert okd, ("D clique fail", region, str(c), dname)
    gap = Db - Wb
    if cfg["partA"]:
        assert gap == 0, ("partA gap nonzero", region, str(c), str(F(gap, den)))
    else:
        assert gap > 0, ("complement gap not positive", region, str(c), str(F(gap, den)))
    return dict(region=region, tag=tag, c=str(c), W=str(F(Wb, den)), D=str(F(Db, den)),
                gap=str(F(gap, den)), w=okw, d=okd, partA=cfg["partA"])

# ---------------- region driver ----------------
def run_region(region, bs, log, resume=False):
    E = elems_for(region)
    Wm, Dm = menus_of(region, E)
    partA = region in ("R2", "R3")
    cfg = dict(region=region, E=E, pts=points_of(E), Wmenu=Wm, Dmenu=Dm, partA=partA)
    Lbnd, Rbnd = region_bounds(region, bs)
    state_path = os.path.join(WRK, "state_%s.pkl" % region)
    prog_path = os.path.join(OUT, "cells_%s.jsonl" % region)
    bps = cells = audit = None
    if resume and os.path.exists(state_path):
        with open(state_path, "rb") as f:
            st = pickle.load(f)
        bps, cells, audit = st["bps"], st["cells"], st["audit"]
        log.append("resumed: %d breakpoints, %d cells" % (len(bps), len(cells)))
    else:
        atoms = atoms_of(E, Wm, Dm)
        log.append("region %s: %d atoms, W-menu=%s, D-menu=%s, partA=%s" %
                   (region, len(atoms), sorted(Wm), sorted(Dm), partA))
        bps, audit = collect_breakpoints(region, atoms, Lbnd, Rbnd, log)
        cells = build_cells(region, Lbnd, Rbnd, bps, atoms, log)
        log.append("root audit: %s" % audit)
        with open(state_path, "wb") as f:
            pickle.dump(dict(bps=bps, cells=cells, audit=audit), f)
    done = set()
    if resume and os.path.exists(prog_path):
        with open(prog_path) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["c"])
                except Exception:
                    pass
    nnew = 0
    t0 = time.time()
    with open(prog_path, "a") as fout:
        for (c, tag) in cells:
            if str(c) in done:
                continue
            r = check_point(cfg, c, tag)
            fout.write(json.dumps(r) + "\n")
            nnew += 1
        # rational breakpoints inside region: direct exact check
        nbp = 0
        for bp in bps:
            if bp[0] == "R":
                r = bp[1]
                pL = rat_pos(r, Lbnd)
                pR = rat_pos(r, Rbnd) if Rbnd[0] != "inf" else "above"
                if (pL == "above") and (Rbnd[0] == "inf" or pR == "below"):
                    rr = check_point(cfg, r, "ratbp")
                    fout.write(json.dumps(rr) + "\n")
                    nbp += 1
    log.append("region %s done: %d cells (%d new this run), %d rational bps checked, %.1fs"
               % (region, len(cells), nnew, nbp, time.time() - t0))
    return len(cells), nbp

def main():
    regions = sys.argv[1].split(",") if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ["R1"]
    resume = "--resume" in sys.argv
    log = []
    bs = certify_boundaries(log)
    for region in regions:
        rlog = []
        n, nbp = run_region(region, bs, rlog, resume=resume)
        logpath = os.path.join(OUT, "log_%s.txt" % region)
        with open(logpath, "w") as f:
            f.write("\n".join(rlog) + "\n")
        print("\n".join(rlog))
        print("REGION %s OK (%d cells, %d rat bps)" % (region, n, nbp))

if __name__ == "__main__":
    main()
