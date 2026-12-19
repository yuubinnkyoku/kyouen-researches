#!/usr/bin/env python3
"""k2walk.py - universal W/D winner map of the k=2 ladder model over real t>1.

Model (Tka, K2649): k=2 point set, 10 points:
  rung 0: (0, +-H0); rung 1: (+-x1, +-h1); rung 2: (+-x2, +-h2)
  z_r = (t-i)^(2+r)(t+i)^(2-r); H_r + i x_r = z_r; h_r = |H_r|, x_r = |x_r|.
  H0 = (t^2+1)^2, x1 = 2t^3+2t, h1 = t^4-1, x2 = 4t^3-4t,
  h2 = |t^4-6t^2+1| (sign flip at alpha = 1+sqrt(2)).

W = min over 5-subsets of max(xspan, yspan); D = same in the 45-degree
frame u = x-y, v = x+y.  failure := W == D.

Method (K2652-style complete critical decomposition, all exact):
  Region A (1, alpha) / B (alpha, inf) split by the h2 sign flip.
  Level 1: all pairwise coordinate-difference polynomials (x, y, u, v
    frames) -> order-constant intervals.
  Level 2 (per order-interval): all 252 5-subsets grouped into span-poly
    classes; candidate winners found on a float grid (self-healing: any
    brute-force mismatch adds the true winner class and retries); every
    class is compared against every candidate value piece by exact
    polynomial root isolation (enclosure prefilter + Sturm bisection);
    max-switch polys of all classes; candidate-vs-candidate crossings;
    W-piece vs D-piece (failure) crossings.
  Verification: on every final open sub-interval, at an exact rational
    sample, W and D are brute-forced over ALL 252 subsets (Fractions) and
    must equal the claim min over candidate pieces.  Constancy of all
    comparison signs on the sub-interval (every comparison polynomial is
    rootless there by construction) lifts the sample equality to the whole
    sub-interval; continuity of W, D extends it to the critical points.
  Isolated critical points: failure determined exactly by
    gcd(claimW-claimD, critical poly) root-in-bracket tests, from both
    adjacent intervals (asserted equal).

Modes (argv[1]): walk | validate.  stdlib only, deterministic.
"""
import sys, json, time
from fractions import Fraction
from itertools import combinations

# ---------------- polynomial utilities (coeff list, index = degree) ---------
def ptrim(p):
    n = len(p) - 1
    while n > 0 and p[n] == 0:
        n -= 1
    return p[:n + 1]

def padd(a, b):
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i, c in enumerate(a): out[i] += c
    for i, c in enumerate(b): out[i] += c
    return ptrim(out)

def pneg(a):
    return [-c for c in a]

def psub(a, b):
    return padd(a, pneg(b))

def peval(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc

def pderiv(p):
    if len(p) <= 1: return [Fraction(0)]
    return ptrim([Fraction(i) * p[i] for i in range(1, len(p))])

def gcd2(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a

def int_poly(p):
    den = 1
    for c in p:
        d = c.denominator
        den = den * d // gcd2(den, d)
    return [int(c * den) for c in p]

def penclosure(p, a, b):
    lo = Fraction(0); hi = Fraction(0)
    for i, c in enumerate(p):
        if c == 0: continue
        ta = c * a ** i; tb = c * b ** i
        lo += min(ta, tb); hi += max(ta, tb)
    return lo, hi

def prem(a, b):
    a = list(a); b = list(b)
    db = len(b) - 1
    lc = b[db]
    while True:
        a = ptrim(a)
        da = len(a) - 1
        if da < db or (len(a) == 1 and a[0] == 0):
            break
        c = a[da] / lc
        for j in range(db + 1):
            a[da - db + j] -= c * b[j]
    return a

def psturm_chain(ip):
    """Proper Sturm chain of an integer polynomial: successive elements are
    -rem * (positive) pseudo-remainders (sign-corrected), so the classic
    variation-drop theorem applies.  Elements kept as integer polys
    (positive scaling only)."""
    key = tuple(ip)
    ch = _CHAIN_CACHE.get(key)
    if ch is not None:
        return ch
    p = ptrim([Fraction(c) for c in list(ip)])
    chain = [p]
    q = pderiv(p)
    if not (len(q) == 1 and q[0] == 0):
        chain.append(ptrim(q))
    while len(chain[-1]) > 1:
        a = chain[-2]; b = chain[-1]
        da = len(a) - 1; db = len(b) - 1
        lc = b[db]
        r = prem(a, b)
        r = ptrim([Fraction(c) for c in r])
        if len(r) == 1 and r[0] == 0:
            break
        # prem = lc^(da-db+1)*rem(a,b); the Sturm step needs -rem * positive
        m = -((1 if lc > 0 else -1) ** (da - db + 1))
        if m < 0:
            r = pneg(r)
        chain.append(r)
    ichain = [int_poly(el) for el in chain]   # positive scaling only
    _CHAIN_CACHE[key] = ichain
    return ichain

_CHAIN_CACHE = {}
_SQFR_CACHE = {}

def pdiv_exact(a, b):
    a = ptrim(list(a)); b = ptrim(list(b))
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    rem = list(a)
    db = len(b) - 1
    while True:
        rem = ptrim(rem)
        dr = len(rem) - 1
        if dr < db or (len(rem) == 1 and rem[0] == 0):
            break
        c = rem[dr] / b[db]
        q[dr - db] = c
        for j in range(db + 1):
            rem[dr - db + j] -= c * b[j]
    assert all(x == 0 for x in rem), "pdiv_exact: not exact"
    return ptrim(q)

def squarefree_part(ip):
    key = tuple(ip)
    out = _SQFR_CACHE.get(key)
    if out is not None:
        return out
    p = ptrim([Fraction(c) for c in list(ip)])
    if len(p) == 1:
        out = [1]
    else:
        g = pgcd(p, pderiv(p))
        if len(g) == 1 and g[0] != 0:
            out = int_poly(p)
        else:
            out = int_poly(pdiv_exact(p, g))
    _SQFR_CACHE[key] = out
    return out

def _ipow_sign(p, n, d):
    """sign of integer poly p at rational n/d (d>0), via exact integers."""
    D = len(p) - 1
    npow = [1] * (D + 1)
    dpow = [1] * (D + 1)
    for i in range(1, D + 1):
        npow[i] = npow[i - 1] * n
        dpow[i] = dpow[i - 1] * d
    acc = 0
    for i, c in enumerate(p):
        if c:
            acc += c * npow[i] * dpow[D - i]
    return (acc > 0) - (acc < 0)

def _varsigns(chain, x):
    x = Fraction(x)
    n, d = x.numerator, x.denominator
    prev = 0
    v = 0
    for p in chain:
        s = _ipow_sign(p, n, d)
        if s == 0:
            continue
        if prev and prev != s:
            v += 1
        prev = s
    return v

def proot_count(ip, a, b):
    """Number of distinct real roots of integer poly ip in the OPEN interval
    (a, b).  Robust to roots at the endpoints: the count uses the squarefree
    part, the zero-dropping variation V*(x) = V(x+), and subtracts 1 when b
    itself is a root (V(b-) = V*(b) + 1 at a root of p)."""
    ip = ptrim(list(ip))
    if len(ip) <= 1: return 0
    sp = squarefree_part(ip)
    if len(sp) <= 1: return 0
    chain = psturm_chain(sp)
    va = _varsigns(chain, a)
    vb = _varsigns(chain, b)
    corr = 1 if peval([Fraction(c) for c in sp], Fraction(b)) == 0 else 0
    return va - vb - corr

def proots_in(ip, a, b, width=Fraction(1, 10 ** 12)):
    ip = ptrim(list(ip))
    out = []
    if len(ip) <= 1: return out
    ntot = proot_count(ip, a, b)
    if ntot == 0: return out
    stack = [(a, b, ntot)]
    while stack:
        lo, hi, cnt = stack.pop()
        if cnt == 1:
            while hi - lo > width:
                mid = (lo + hi) / 2
                if proot_count(ip, lo, mid) == 1:
                    hi = mid
                else:
                    lo = mid
            out.append((lo, hi))
            continue
        mid = (lo + hi) / 2
        cl = proot_count(ip, lo, mid)
        cr = proot_count(ip, mid, hi)
        if cl: stack.append((lo, mid, cl))
        if cr: stack.append((mid, hi, cr))
    out.sort()
    return out

def pgcd(a, b):
    a = [Fraction(c) for c in ptrim(list(a))]
    b = [Fraction(c) for c in ptrim(list(b))]
    while not (len(b) == 1 and b[0] == 0):
        a, b = b, prem(a, b)
    return a

def cauchy_bound(ip):
    n = len(ip) - 1
    if n == 0: return Fraction(1)
    return Fraction(1) + Fraction(max(abs(c) for c in ip[:n]), abs(ip[n]))

# ---------------- model ------------------------------------------------------
def coord_polys(region):
    H0 = [Fraction(1), Fraction(0), Fraction(2), Fraction(0), Fraction(1)]
    x1 = [Fraction(0), Fraction(2), Fraction(0), Fraction(2)]
    h1 = [Fraction(-1), Fraction(0), Fraction(0), Fraction(0), Fraction(1)]
    x2 = [Fraction(0), Fraction(-4), Fraction(0), Fraction(4)]
    if region == 'A':
        h2 = [Fraction(-1), Fraction(0), Fraction(6), Fraction(0), Fraction(-1)]
    else:
        h2 = [Fraction(1), Fraction(0), Fraction(-6), Fraction(0), Fraction(1)]
    return {'H0': H0, 'x1': x1, 'h1': h1, 'x2': x2, 'h2': h2}

def point_polys(region):
    cp = coord_polys(region)
    H0, x1, h1, x2, h2 = cp['H0'], cp['x1'], cp['h1'], cp['x2'], cp['h2']
    zero = [Fraction(0)]
    raw = [
        (zero, H0), (zero, pneg(H0)),
        (x1, h1), (x1, pneg(h1)), (pneg(x1), h1), (pneg(x1), pneg(h1)),
        (x2, h2), (x2, pneg(h2)), (pneg(x2), h2), (pneg(x2), pneg(h2)),
    ]
    pts = []
    for (X, Y) in raw:
        pts.append({'x': X, 'y': Y, 'u': psub(X, Y), 'v': padd(X, Y)})
    return pts

PT_LABELS = ['r0+', 'r0-', 'r1++', 'r1+-', 'r1-+', 'r1--',
             'r2++', 'r2+-', 'r2-+', 'r2--']

ALPHA_MP = [Fraction(-1), Fraction(-2), Fraction(1)]   # t^2-2t-1, root 1+sqrt2

def refine_alpha():
    ip = [int(c) for c in ALPHA_MP]
    roots = proots_in(ip, Fraction(1), Fraction(4), Fraction(1, 10 ** 18))
    assert len(roots) == 1
    return roots[0]

# ---------------- classes -----------------------------------------------------
def build_classes(pts, s):
    n = 10
    vals = {f: [peval(pts[i][f], s) for i in range(n)] for f in ('x', 'y', 'u', 'v')}
    groups = {}
    order = []
    for sub in combinations(range(n), 5):
        spans = []
        for f in ('x', 'y', 'u', 'v'):
            vs = [vals[f][i] for i in sub]
            imax = max(range(5), key=lambda j: vs[j])
            imin = min(range(5), key=lambda j: vs[j])
            spans.append(psub(pts[sub[imax]][f], pts[sub[imin]][f]))
        key = tuple(tuple(P) for P in spans)
        if key not in groups:
            groups[key] = (spans, [])
            order.append(key)
        groups[key][1].append(sub)
    classes = []
    for key in order:
        spans, subs = groups[key]
        classes.append((spans[0], spans[1], spans[2], spans[3], subs))
    return classes

def brute_wd(pts, s):
    n = 10
    X = [peval(pts[i]['x'], s) for i in range(n)]
    Y = [peval(pts[i]['y'], s) for i in range(n)]
    U = [peval(pts[i]['u'], s) for i in range(n)]
    V = [peval(pts[i]['v'], s) for i in range(n)]
    W = None; D = None
    for sub in combinations(range(n), 5):
        xs = [X[i] for i in sub]; ys = [Y[i] for i in sub]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v < W: W = v
        us = [U[i] for i in sub]; vs = [V[i] for i in sub]
        v2 = max(max(us) - min(us), max(vs) - min(vs))
        if D is None or v2 < D: D = v2
    wsubs = []; dsubs = []
    for sub in combinations(range(n), 5):
        xs = [X[i] for i in sub]; ys = [Y[i] for i in sub]
        if max(max(xs) - min(xs), max(ys) - min(ys)) == W: wsubs.append(sub)
        us = [U[i] for i in sub]; vs = [V[i] for i in sub]
        if max(max(us) - min(us), max(vs) - min(vs)) == D: dsubs.append(sub)
    return W, D, wsubs, dsubs

# ---------------- criticals ---------------------------------------------------
class Critical:
    __slots__ = ('poly', 'lo', 'hi', 'tag', 'ident', 'failat')
    def __init__(self, poly, lo, hi, tag):
        self.poly = poly; self.lo = lo; self.hi = hi
        self.tag = tag; self.ident = None; self.failat = None

def find_roots(poly, lo, hi, tag):
    """hi may be None (unbounded): per-poly Cauchy cap is used."""
    p = ptrim(list(poly))
    if len(p) == 1: return []
    ip = int_poly(p)
    if len(ip) == 1: return []
    if hi is None:
        hi = cauchy_bound(ip) + 1
    enc = penclosure(p, lo, hi)
    if enc[0] > 0 or enc[1] < 0:
        return []
    if proot_count(ip, lo, hi) == 0:
        return []
    return [Critical(ip, l, r, tag) for (l, r) in proots_in(ip, lo, hi)]

def sort_merge_criticals(crits):
    changed = True
    rounds = 0
    while changed and rounds < 300:
        rounds += 1
        changed = False
        crits.sort(key=lambda c: (c.lo, c.hi))
        i = 0
        while i < len(crits) - 1:
            a, b = crits[i], crits[i + 1]
            if b.lo < a.hi:
                same = False
                g = pgcd(a.poly, b.poly)
                if not (len(g) == 1 and g[0] == 0):
                    ov = (max(a.lo, b.lo), min(a.hi, b.hi))
                    if ov[0] < ov[1] and proot_count(g, ov[0], ov[1]) >= 1:
                        same = True
                if same:
                    a.lo = min(a.lo, b.lo); a.hi = max(a.hi, b.hi)
                    a.tag = a.tag + "|" + b.tag
                    del crits[i + 1]
                    changed = True
                    continue
                for c in (a, b):
                    mid = (c.lo + c.hi) / 2
                    if proot_count(c.poly, c.lo, mid) == 0:
                        c.lo = mid
                    elif proot_count(c.poly, mid, c.hi) == 0:
                        c.hi = mid
                    else:
                        c.lo = mid
                changed = True
                continue
            i += 1
    return crits

def poly_at_critical_is_zero(p, crit):
    pt = ptrim(list(p))
    if len(pt) == 1:
        return pt[0] == 0
    g = pgcd(pt, [Fraction(x) for x in crit.poly])
    if len(g) == 1 and g[0] == 0:
        return False
    return proot_count(g, crit.lo, crit.hi) >= 1

def classify_vs_alpha(c, alpha_iso):
    """returns ('below'|'above'|'is', alpha_iso_updated)."""
    for _ in range(400):
        if c.hi < alpha_iso[0]:
            return 'below', alpha_iso
        if c.lo > alpha_iso[1]:
            return 'above', alpha_iso
        g = pgcd(c.poly, ALPHA_MP)
        if not (len(g) == 1 and g[0] == 0) and proot_count(g, c.lo, c.hi) >= 1:
            return 'is', alpha_iso
        mid = (c.lo + c.hi) / 2
        if proot_count(c.poly, c.lo, mid) == 0:
            c.lo = mid
        elif proot_count(c.poly, mid, c.hi) == 0:
            c.hi = mid
        else:
            c.lo = mid
        mid2 = (alpha_iso[0] + alpha_iso[1]) / 2
        if proot_count([int(x) for x in ALPHA_MP], mid2, alpha_iso[1]) == 1:
            alpha_iso = (mid2, alpha_iso[1])
        else:
            alpha_iso = (alpha_iso[0], mid2)
    raise RuntimeError("classify_vs_alpha: no convergence")

# ---------------- level 1 ------------------------------------------------------
def level1_polys(region):
    pts = point_polys(region)
    seen = set(); out = []
    for f in ('x', 'y', 'u', 'v'):
        polys = []
        for i in range(10):
            tp = tuple(pts[i][f])
            if tp not in polys:
                polys.append(tp)
        for i in range(len(polys)):
            for j in range(i + 1, len(polys)):
                d = tuple(psub(list(polys[i]), list(polys[j])))
                if d not in seen:
                    seen.add(d)
                    out.append((list(d), 'L1:' + f))
    return out

# ---------------- float candidate discovery ----------------------------------
def discover_candidates(classes, a, b, side, forced, ngrid=300):
    """Float-grid discovery of candidate winner classes.  b may be None
    (unbounded): the grid is extended to cover all Cauchy bounds, beyond
    which no comparison polynomial can have a root.  The local min is taken
    over ALL classes at every grid point (winners are not excluded), and
    every class within tolerance of that min is kept."""
    if b is None:
        cap = Fraction(2)
        for cl in classes:
            for P in cl[:4]:
                ip = int_poly(P)
                if len(ip) > 1:
                    cap = max(cap, cauchy_bound(ip) + 2)
        b = a + cap
    step = (b - a) / (ngrid + 1)
    grid = [a + step * i for i in range(1, ngrid + 1)]
    fvals = {}
    for ci, cl in enumerate(classes):
        p1, p2 = (cl[0], cl[1]) if side == 'W' else (cl[2], cl[3])
        fvals[ci] = ([float(c) for c in p1], [float(c) for c in p2])
    winners = set(forced)

    def val(ci, ft):
        f1, f2 = fvals[ci]
        v1 = 0.0
        for c in reversed(f1): v1 = v1 * ft + c
        v2 = 0.0
        for c in reversed(f2): v2 = v2 * ft + c
        return v1 if v1 > v2 else v2

    for t in grid:
        ft = float(t)
        loc = min(val(ci, ft) for ci in fvals)
        for ci in fvals:
            if val(ci, ft) <= loc + 1e-6 * max(1.0, abs(loc)):
                winners.add(ci)
    return sorted(winners)

# ---------------- walk one order-constant interval -----------------------------
def walk_order_interval(region, a, b, log, alpha_iso):
    """a: rational left edge. b: rational right edge, None (+inf), or 'ALPHA'.
    W(t) = min over classes of max(xspan, yspan); D(t) = same in the u/v
    frame.  Returns (recs, crits, classes, alpha_iso).

    Correctness skeleton (per final open sub-interval, all exact):
      - candidate switch roots (x-y / u-v of candidates) and all
        class-vs-candidate-piece difference roots are sub-interval edges,
        so on each sub-interval every such difference is rootless;
      - at the rational sample s, brute force over all 252 subsets gives
        W(s) = max(x_wc, y_wc)(s) =: aW(s) for the winning candidate wc;
      - for any class c, max(x_c,y_c)(s) >= aW(s), and since x_c-aW or
        y_c-aW is rootless and nonnegative at s, V_c >= aW on the whole
        sub-interval; hence W = aW identically there (same for D);
      - aW - aD is rootless (failure-crossing set), so failure is constant
        on the open sub-interval; continuity extends to critical points,
        where failure is decided exactly by a gcd root-in-bracket test."""
    pts = point_polys(region)
    if b == 'ALPHA':
        b_search = alpha_iso[1]
        b_disc = alpha_iso[0]
    else:
        b_search = b
        b_disc = b
    if b == 'ALPHA':
        s0 = (a + alpha_iso[0]) / 2
    elif b is None:
        s0 = a + Fraction(1, 2)
    else:
        s0 = (a + b) / 2
    classes = build_classes(pts, s0)
    forcedW = set(); forcedD = set()
    for attempt in range(15):
        candW = discover_candidates(classes, a, b_disc, 'W', forcedW)
        candD = discover_candidates(classes, a, b_disc, 'D', forcedD)
        crits = []
        seen = set()
        def addroots(p, tag):
            key = tuple(p)
            if key in seen: return
            seen.add(key)
            if b == 'ALPHA':
                crits.extend(find_roots(p, a, alpha_iso[1], tag))
            else:
                crits.extend(find_roots(p, a, b_search, tag))
        # switches inside each candidate
        for ci in candW:
            addroots(psub(classes[ci][0], classes[ci][1]), 'swW')
        for ci in candD:
            addroots(psub(classes[ci][2], classes[ci][3]), 'swD')
        # every class vs every candidate piece (both frames)
        for cl in classes:
            for cj in candW:
                addroots(psub(cl[0], classes[cj][0]), 'cw')
                addroots(psub(cl[0], classes[cj][1]), 'cw')
                addroots(psub(cl[1], classes[cj][0]), 'cw')
                addroots(psub(cl[1], classes[cj][1]), 'cw')
            for cj in candD:
                addroots(psub(cl[2], classes[cj][2]), 'cd')
                addroots(psub(cl[2], classes[cj][3]), 'cd')
                addroots(psub(cl[3], classes[cj][2]), 'cd')
                addroots(psub(cl[3], classes[cj][3]), 'cd')
        # failure crossings: W-candidate pieces vs D-candidate pieces
        for ci in candW:
            for cj in candD:
                addroots(psub(classes[ci][0], classes[cj][2]), 'fa')
                addroots(psub(classes[ci][0], classes[cj][3]), 'fa')
                addroots(psub(classes[ci][1], classes[cj][2]), 'fa')
                addroots(psub(classes[ci][1], classes[cj][3]), 'fa')
        crits = sort_merge_criticals(crits)
        if b == 'ALPHA':
            keep = []
            for c in crits:
                cls, alpha_iso = classify_vs_alpha(c, alpha_iso)
                if cls == 'below':
                    keep.append(c)
            crits = keep
        # final sub-intervals
        lefts = [a] + [c.hi for c in crits]
        rights = [c.lo for c in crits] + [b]
        recs = []
        ok = True
        mismatch = None
        for k in range(len(lefts)):
            l = lefts[k]
            r = rights[k]
            if r == 'ALPHA':
                alo, ahi = alpha_iso
                while alo <= l:
                    mid = (alo + ahi) / 2
                    if proot_count([int(x) for x in ALPHA_MP], mid, ahi) == 1:
                        ahi = mid
                    else:
                        alo = mid
                alpha_iso = (alo, ahi)
                s = (l + alo) / 2
                assert l < s < alo
            elif r is None:
                s = l + Fraction(1, 2)
            else:
                s = (l + r) / 2
            Wb, Db, wsubs, dsubs = brute_wd(pts, s)
            # claim: min over candidates of max(piece1, piece2)
            cw = None; wc = None
            for ci in candW:
                v = max(peval(classes[ci][0], s), peval(classes[ci][1], s))
                if cw is None or v < cw:
                    cw = v; wc = ci
            cd = None; dc = None
            for ci in candD:
                v = max(peval(classes[ci][2], s), peval(classes[ci][3], s))
                if cd is None or v < cd:
                    cd = v; dc = ci
            if Wb != cw or Db != cd:
                ok = False
                wcls = next(idx for idx, cl in enumerate(classes) if wsubs[0] in cl[4])
                dcls = next(idx for idx, cl in enumerate(classes) if dsubs[0] in cl[4])
                mismatch = (s, Wb, cw, Db, cd, wcls, dcls)
                break
            aW = classes[wc][0] if peval(classes[wc][0], s) >= peval(classes[wc][1], s) else classes[wc][1]
            aD = classes[dc][2] if peval(classes[dc][2], s) >= peval(classes[dc][3], s) else classes[dc][3]
            assert peval(aW, s) == cw
            fail = (cw == cd)
            assert fail == (peval(aW, s) == peval(aD, s))
            recs.append({
                'lo': l, 'hi': r,
                'wc': wc, 'dc': dc,
                'aW': aW, 'aD': aD,
                'W': Wb, 'D': Db, 'fail': fail,
                'wsubs': wsubs, 'dsubs': dsubs, 'sample': s,
            })
        if ok:
            # failure at each interior critical, from both adjacent records
            for i, c in enumerate(crits):
                rl = recs[i]
                c.failat = poly_at_critical_is_zero(psub(rl['aW'], rl['aD']), c)
                if i + 1 < len(recs):
                    rr = recs[i + 1]
                    f2 = poly_at_critical_is_zero(psub(rr['aW'], rr['aD']), c)
                    assert f2 == c.failat, "critical fail check disagrees"
            return recs, crits, classes, alpha_iso
        log.append("  RETRY at sample %s: W %s vs claim %s (wcls %s); D %s vs %s (dcls %s)"
                   % (mismatch[0], mismatch[1], mismatch[2], mismatch[5],
                      mismatch[3], mismatch[4], mismatch[6]))
        forcedW.add(mismatch[5]); forcedD.add(mismatch[6])
    raise RuntimeError("walk_order_interval: retries exhausted")


# ---------------- region walk --------------------------------------------------
def walk_region(region, log, alpha_iso):
    if region == 'A':
        crits1 = []
        for (p, tag) in level1_polys(region):
            crits1.extend(find_roots(p, Fraction(1), alpha_iso[1], tag))
        crits1 = sort_merge_criticals(crits1)
        keep = []
        for c in crits1:
            cls, alpha_iso = classify_vs_alpha(c, alpha_iso)
            if cls == 'below':
                keep.append(c)
        crits1 = keep
        log.append("region A: %d level-1 criticals below alpha" % len(crits1))
        lefts = [Fraction(1)] + [c.hi for c in crits1]
        rights = [c.lo for c in crits1] + ['ALPHA']
    else:
        crits1 = []
        for (p, tag) in level1_polys(region):
            crits1.extend(find_roots(p, alpha_iso[1], None, tag))
        crits1 = sort_merge_criticals(crits1)
        keep = []
        for c in crits1:
            cls, alpha_iso = classify_vs_alpha(c, alpha_iso)
            if cls == 'above':
                keep.append(c)
        crits1 = keep
        log.append("region B: %d level-1 criticals above alpha" % len(crits1))
        lefts = [alpha_iso[1]] + [c.hi for c in crits1]
        rights = [c.lo for c in crits1] + [None]
    all_recs = []
    all_crits = list(crits1)
    per_interval = []
    for k in range(len(lefts)):
        a = lefts[k]; b = rights[k]
        log.append("  order-interval %d: (%s, %s)" % (k, a, b))
        recs, crits, classes, alpha_iso = walk_order_interval(
            region, a, b, log, alpha_iso)
        all_recs.extend(recs)
        all_crits.extend(crits)
        per_interval.append(recs)
        log.append("    -> %d final intervals, %d classes" % (len(recs), len(classes)))
    # failure at the level-1 (order-flip) boundaries, from both adjacent
    # order-intervals; continuity makes the two gcd tests agree.
    for k, c in enumerate(crits1):
        rl = per_interval[k][-1]
        c.failat = poly_at_critical_is_zero(psub(rl['aW'], rl['aD']), c)
        rr = per_interval[k + 1][0]
        f2 = poly_at_critical_is_zero(psub(rr['aW'], rr['aD']), c)
        assert f2 == c.failat, "level-1 boundary fail check disagrees"
    return all_recs, all_crits, alpha_iso

# ---------------- identification ----------------------------------------------
KNOWN_IDENTS = [
    ("sqrt(3)",     [-3, 0, 1]),
    ("1+sqrt(2)",   [-1, -2, 1]),
    ("2",           [-2, 1]),
    ("2+sqrt(3)",   [1, -3, -3, 1]),
    ("2+sqrt(5)",   [-1, -4, 1]),
    ("1+sqrt(3)",   [-2, -2, 1]),
    ("sqrt(2)",     [-2, 0, 1]),
    ("(1+sqrt(5))/2", [-1, -1, 1]),
    ("3",           [-3, 1]),
    ("sigma1: root of q+ = t^4+4t^3-6t^2-4t+1 (K2652)", [1, -4, -6, 4, 1]),
    ("tau: root of q- = t^4-4t^3-6t^2+4t+1 (K2652)",    [1, 4, -6, -4, 1]),
]

def divisors_small(n):
    out = set()
    d = 1
    while d * d <= n and d <= 2000:
        if n % d == 0:
            out.add(d); out.add(n // d)
        d += 1
    return sorted(out)

def _factor_minpoly(ip, lo, hi):
    """Irreducible factor of integer poly ip with a root in (lo, hi)."""
    p = squarefree_part(ptrim(list(ip)))
    # strip rational roots
    pf = [Fraction(x) for x in p]
    while len(pf) > 1:
        rr = None
        if pf[0] != 0:
            for q in divisors_small(abs(int(pf[-1]))):
                for pp in divisors_small(abs(int(pf[0].numerator))):
                    cand = Fraction(pp, q)
                    if peval(pf, cand) == 0:
                        rr = cand
                        break
                if rr is not None: break
        if rr is None:
            break
        pf = pdiv_exact(pf, [-rr, Fraction(1)])
        pf = ptrim(pf)
    # try to split a quartic into quadratics over Z:
    # (t^2+u t+v)(t^2+w t+z): vz=a0, u+w=t3, v+z+uw=t2, uz+vw=t1
    if len(pf) - 1 == 4:
        a0 = int(pf[0]); t3 = int(pf[3]); t2 = int(pf[2]); t1 = int(pf[1])
        if a0 != 0:
            for v in divisors_small(abs(a0)):
                if a0 % v != 0: continue
                z = a0 // v
                for u in range(-64, 65):
                    w = t3 - u
                    if v + z + u * w == t2 and u * z + v * w == t1:
                        for quad in ([v, u, 1], [z, w, 1]):
                            if proot_count(quad, lo, hi) >= 1:
                                return quad
        return [int(x) for x in pf]
    return [int(x) for x in pf]

def identify_critical(c):
    for name, mp in KNOWN_IDENTS:
        if len(mp) <= 1: continue
        g = pgcd(c.poly, [Fraction(x) for x in mp])
        if len(g) - 1 == len(mp) - 1 and len(g) > 1:
            if proot_count(g, c.lo, c.hi) >= 1:
                c.ident = name
                return name
    ip = c.poly
    if len(ip) >= 2 and ip[0] != 0:
        for q in divisors_small(abs(ip[-1])):
            for p in divisors_small(abs(ip[0])):
                cand = Fraction(p, q)
                if c.lo < cand < c.hi and peval([Fraction(x) for x in ip], cand) == 0:
                    c.ident = "rational %d/%d" % (p, q)
                    return c.ident
    mp = _factor_minpoly(ip, c.lo, c.hi)
    if len(mp) > 1:
        c.ident = "root of [" + ",".join(str(x) for x in mp) + "]"
        return c.ident
    return None

# ---------------- expression naming -------------------------------------------
def expr_name(p, region):
    cp = coord_polys(region)
    zero = [Fraction(0)]
    names = ['0', 'H0', '-H0', 'x1', '-x1', 'h1', '-h1', 'x2', '-x2', 'h2', '-h2',
             'x1+h1', '-x1-h1', 'x1-h1', '-x1+h1', 'x2+h2', '-x2-h2',
             'x2-h2', '-x2+h2']
    polys = [zero, cp['H0'], pneg(cp['H0']), cp['x1'], pneg(cp['x1']),
             cp['h1'], pneg(cp['h1']), cp['x2'], pneg(cp['x2']),
             cp['h2'], pneg(cp['h2']),
             padd(cp['x1'], cp['h1']), pneg(padd(cp['x1'], cp['h1'])),
             psub(cp['x1'], cp['h1']), pneg(psub(cp['x1'], cp['h1'])),
             padd(cp['x2'], cp['h2']), pneg(padd(cp['x2'], cp['h2'])),
             psub(cp['x2'], cp['h2']), pneg(psub(cp['x2'], cp['h2']))]
    p = ptrim(list(p))
    for i in range(len(polys)):
        for j in range(len(polys)):
            if psub(polys[i], polys[j]) == p:
                if names[j] == '0':
                    return names[i]
                if names[i] == '0':
                    return "-(%s)" % names[j]
                return "(%s)-(%s)" % (names[i], names[j])
    for i in range(len(polys)):
        if ptrim([Fraction(2) * c for c in polys[i]]) == p:
            return "2*(%s)" % names[i]
    return "poly[" + ",".join(str(c) for c in p) + "]"

# ---------------- main walk -----------------------------------------------------
def main():
    t0 = time.time()
    log = []
    alpha_iso = refine_alpha()
    log.append("alpha = 1+sqrt(2) isolated in (%s, %s)" % alpha_iso)
    recsA, critsA, alpha_iso = walk_region('A', log, alpha_iso)
    recsB, critsB, alpha_iso = walk_region('B', log, alpha_iso)
    # boundary alpha
    crit_alpha = Critical([int(x) for x in ALPHA_MP], alpha_iso[0], alpha_iso[1], 'boundary')
    identify_critical(crit_alpha)
    rA = recsA[-1]
    rB = recsB[0]
    failA = poly_at_critical_is_zero(psub(rA['aW'], rA['aD']), crit_alpha)
    failB = poly_at_critical_is_zero(psub(rB['aW'], rB['aD']), crit_alpha)
    assert failA == failB, "alpha failure check disagrees across regions"
    crit_alpha.failat = failA
    for c in critsA + critsB:
        identify_critical(c)
    result = {
        'alpha_fail': failA,
        'A': serialize_recs(recsA, 'A'),
        'B': serialize_recs(recsB, 'B'),
        'critsA': [serialize_crit(c) for c in critsA],
        'critsB': [serialize_crit(c) for c in critsB],
        'alpha_crit': serialize_crit(crit_alpha),
        'log': log,
    }
    with open('outputs/k2walk.json', 'w') as f:
        json.dump(result, f, indent=1, sort_keys=True)
    print("elapsed %.1fs" % (time.time() - t0))
    for line in log:
        print(line)

def serialize_recs(recs, region):
    out = []
    for r in recs:
        out.append({
            'lo': [r['lo'].numerator, r['lo'].denominator],
            'hi': ([r['hi'].numerator, r['hi'].denominator]
                   if isinstance(r['hi'], Fraction) else r['hi']),
            'sample': [r['sample'].numerator, r['sample'].denominator],
            'wc': r['wc'], 'dc': r['dc'],
            'aW': [str(c) for c in r['aW']],
            'aD': [str(c) for c in r['aD']],
            'aW_expr': expr_name(r['aW'], region),
            'aD_expr': expr_name(r['aD'], region),
            'W': str(r['W']), 'D': str(r['D']),
            'fail': r['fail'],
            'winners_W': [list(s) for s in r['wsubs']],
            'winners_D': [list(s) for s in r['dsubs']],
            'winner_labels_W': sorted(PT_LABELS[i] for s in r['wsubs'] for i in s),
            'winner_labels_D': sorted(PT_LABELS[i] for s in r['dsubs'] for i in s),
        })
    return out

def serialize_crit(c):
    return {'poly': [str(x) for x in c.poly],
            'lo': [c.lo.numerator, c.lo.denominator],
            'hi': [c.hi.numerator, c.hi.denominator],
            'tag': c.tag, 'ident': c.ident, 'fail_at': c.failat}

if __name__ == '__main__':
    main()
