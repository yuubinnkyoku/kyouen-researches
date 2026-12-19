#!/usr/bin/env python3
"""c3core.py — Theorem C3 proof core (k=3 failure characterization).

CLAIM (C3): for the k=3 class (m = p^3*u), with t = A/B:
  failure (D = W)  <=>  t in (alpha, beta), where alpha is the unique root in
  (1, 1.5) of t^5+6t^4+2t^3-20t^2+t+6 and beta = sqrt(1+2*sqrt(3)/3)
  (unique positive root of 3t^4-6t^2-1); on failure W = D = 2*max(x2,x3).

Method: the 14-point set is invariant under sign flips of the signed coordinate
polynomials (x1,x2,x3,H1,H2,H3), so one fixed polynomial model covers all t > 1.
W and D are verified piecewise: on each piece the claim (w, d) is discovered by
EXACT brute force at rational samples; every one of the 2002 five-point subsets
is then checked against the claim on sign-constant cells (Sturm-isolated roots
of the pair-diff-minus-claim atoms as breakpoints); gap = d - w is sign-checked
per cell. Boundaries between pieces are certified as unique irrational roots of
the claim-crossing polynomials. Rational breakpoints are checked directly.
All arithmetic is exact (integers / Fractions). Deterministic.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd, cauchy_bound,
                  refine_interval)

DEG = 6  # coordinate polys have degree <= 6; evaluations scaled by q^DEG

def build_model():
    t = [0, 1]; one = [1]
    t2 = pmul(t, t); t4 = pmul(t2, t2)
    tp1 = padd(t2, one)                      # t^2+1
    x1 = pmul([2], pmul(t, pmul(tp1, tp1)))  # 2t(t^2+1)^2
    H0 = pmul(tp1, pmul(tp1, tp1))           # (t^2+1)^3
    H1 = pmul(psub(t2, one), pmul(tp1, tp1)) # (t^2-1)(t^2+1)^2
    x2 = pmul([4], pmul(t, psub(t4, one)))   # 4t(t^4-1)
    s = padd(psub(t4, pmul([6], t2)), one)   # t^4-6t^2+1
    H2 = pmul(s, tp1)                        # signed
    x3 = pmul([2], pmul(t, pmul(psub(pmul([3], t2), one), psub(t2, [3]))))  # 2t(3t^2-1)(t^2-3) signed
    q = pmul(psub(t2, one), padd(psub(t4, pmul([14], t2)), one))            # (t^2-1)(t^4-14t^2+1)
    H3 = q                                   # signed
    zero = [0]
    COLS = [zero, x1, x2, x3, pneg(x1), pneg(x2), pneg(x3)]
    YS = [H0, H1, H2, H3, pneg(H0), pneg(H1), pneg(H2), pneg(H3)]
    PX = [zero, zero, x1, x1, pneg(x1), pneg(x1), x2, x2, pneg(x2), pneg(x2),
          x3, x3, pneg(x3), pneg(x3)]
    PY = [H0, pneg(H0), H1, pneg(H1), H1, pneg(H1), H2, pneg(H2), H2, pneg(H2),
          H3, pneg(H3), H3, pneg(H3)]
    U = [psub(PX[i], PY[i]) for i in range(14)]
    V = [padd(PX[i], PY[i]) for i in range(14)]
    return dict(COLS=COLS, YS=YS, PX=PX, PY=PY, U=U, V=V,
                x1=x1, x2=x2, x3=x3, H0=H0, H1=H1, H2=H2, H3=H3)

OVERLAPS = []  # audit log of overlapping zones

M = build_model()
COLS, YS, U, V = M['COLS'], M['YS'], M['U'], M['V']

# point -> col index / y index
PCOL = [0,0,1,1,4,4,2,2,5,5,3,3,6,6]
PY   = [0,4,1,5,1,5,2,6,2,6,3,7,3,7]

COL_PAIRS = [(i, j) for i in range(7) for j in range(7) if i != j]
Y_PAIRS   = [(i, j) for i in range(8) for j in range(8) if i != j]
UV_PAIRS  = [(i, j) for i in range(14) for j in range(14) if i != j]

def ev(poly, m):
    """Integer value of integer-coeff poly at m=Fraction, scaled by den^DEG."""
    p_, q_ = m.numerator, m.denominator
    r = 0
    for i, c in enumerate(poly):
        if c:
            r += int(c) * p_**i * q_**(DEG - i)
    return r

SUBSETS = []
for idx in combinations(range(14), 5):
    colset = 0; yset = 0
    for i in idx:
        colset |= 1 << PCOL[i]
        yset |= 1 << PY[i]
    ptmask = 0
    for i in idx:
        ptmask |= 1 << i
    colbits = [v for v in range(7) if colset >> v & 1]
    ybits = [v for v in range(8) if yset >> v & 1]
    SUBSETS.append((idx, colset, yset, ptmask, colbits, ybits))

def brute_WD(m):
    """Exact W, D at rational m (integer arithmetic, scaled)."""
    X = [ev(M['PX'][i], m) for i in range(14)]
    Y = [ev(M['PY'][i], m) for i in range(14)]
    RU = [X[i]-Y[i] for i in range(14)]
    RV = [X[i]+Y[i] for i in range(14)]
    W = None; D = None
    for (idx, _, _, _, _, _) in SUBSETS:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(max(xs)-min(xs), max(ys)-min(ys))
        if W is None or v < W: W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(max(us)-min(us), max(vs)-min(vs))
        if D is None or v < D: D = v
    return W, D

def discover(m):
    """Candidate claim polys (w from col/y diffs, d from u diffs) at m."""
    W, D = brute_WD(m)
    wc = []; dc = []
    for (i, j) in COL_PAIRS:
        if ev(psub(COLS[j], COLS[i]), m) == W:
            wc.append(('X', i, j, psub(COLS[j], COLS[i])))
    for (i, j) in Y_PAIRS:
        if ev(psub(YS[j], YS[i]), m) == W:
            wc.append(('Y', i, j, psub(YS[j], YS[i])))
    for (i, j) in UV_PAIRS:
        if ev(psub(U[j], U[i]), m) == D:
            dc.append(('U', i, j, psub(U[j], U[i])))
    assert wc and dc, ("no candidate", m, W, D)
    return W, D, wc, dc

def poly_key(p):
    return tuple(int(c) for c in p)

def atom_polys(w, d):
    """All check atoms for claim (w, d): pair-diff minus claim, plus gap."""
    atoms = []
    for (i, j) in COL_PAIRS:
        atoms.append(('X', i, j, psub(psub(COLS[j], COLS[i]), w)))
    for (i, j) in Y_PAIRS:
        atoms.append(('Y', i, j, psub(psub(YS[j], YS[i]), w)))
    for (i, j) in UV_PAIRS:
        atoms.append(('U', i, j, psub(psub(U[j], U[i]), d)))
        atoms.append(('V', i, j, psub(psub(V[j], V[i]), d)))
    atoms.append(('G', 0, 0, psub(d, w)))
    return atoms

def collect_breakpoints(atoms, a, b):
    """Roots of atoms in (a,b): returns (rats set, zones list [(l,r,chain,poly)])."""
    rats = set()
    zones = []
    for (kind, i, j, poly) in atoms:
        if not poly:
            continue
        zs, rs = isolate_roots([Fr(c) for c in poly], a, b)
        for r0 in rs:
            rats.add(r0)
        if zs:
            ch = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in poly])])
            for (l, r) in zs:
                l, r = refine_interval(ch, l, r, (b - a) / 64)
                zones.append([l, r, ch, poly])
    # split zones at rational roots strictly inside
    changed = True
    while changed:
        changed = False
        for z in zones:
            for r0 in rats:
                if z[0] < r0 < z[1]:
                    if count_roots(z[2], z[0], r0) == 1:
                        z[1] = r0
                    else:
                        z[0] = r0
                    changed = True
    # COVERAGE AUDIT: zones must be pairwise disjoint, otherwise the cell
    # sweep could leave an unchecked gap between two distinct irrational roots
    # (same-root zones cannot occur here: they would share a nonconstant gcd).
    # Each audit record: (l1, r1, l2, r2, gcd_nonconstant).
    for i in range(len(zones)):
        for j in range(i+1, len(zones)):
            if zones[i][0] < zones[j][1] and zones[j][0] < zones[i][1]:
                g = pgcd([Fr(c) for c in zones[i][3]], [Fr(c) for c in zones[j][3]])
                OVERLAPS.append((zones[i][0], zones[i][1], zones[j][0], zones[j][1],
                                 len(g) > 1))
    return rats, zones

def zone_dyadics(z):
    """Find c1 in (l, rho), c2 in (rho, r) for the zone's single root rho."""
    l, r, ch, _ = z
    # c1: first bisection point with 0 roots in (l, m) -> rho in (m, r), c1 = m
    lo, hi = l, r
    for _ in range(200):
        m = (lo + hi) / 2
        if count_roots(ch, l, m) == 0:
            c1 = m; break
        hi = m
    else:
        raise RuntimeError("zone dyadic c1 not found")
    lo, hi = l, r
    for _ in range(200):
        m = (lo + hi) / 2
        if count_roots(ch, l, m) == 1:
            c2 = m; break
        lo = m
    else:
        raise RuntimeError("zone dyadic c2 not found")
    return c1, c2

def cell_check(m, w, d):
    """Check claim (w,d) at rational point m. Returns (ok, gap_sign, fails)."""
    cv = [ev(COLS[i], m) for i in range(7)]
    yv = [ev(YS[i], m) for i in range(8)]
    uv = [ev(U[i], m) for i in range(14)]
    vv = [ev(V[i], m) for i in range(14)]
    wv = ev(w, m); dv = ev(d, m)
    # masks
    gx = [0]*7; bx = [0]*7
    for (i, j) in COL_PAIRS:
        s = cv[j] - cv[i] - wv
        if s >= 0: gx[i] |= 1 << j
        if s > 0:  bx[i] |= 1 << j
    gy = [0]*8; by = [0]*8
    for (i, j) in Y_PAIRS:
        s = yv[j] - yv[i] - wv
        if s >= 0: gy[i] |= 1 << j
        if s > 0:  by[i] |= 1 << j
    gu = [0]*14; bu = [0]*14; gv = [0]*14; bv = [0]*14
    for (i, j) in UV_PAIRS:
        s = uv[j] - uv[i] - dv
        if s >= 0: gu[i] |= 1 << j
        if s > 0:  bu[i] |= 1 << j
        s = vv[j] - vv[i] - dv
        if s >= 0: gv[i] |= 1 << j
        if s > 0:  bv[i] |= 1 << j
    wfound = False; dfound = False
    fails = []
    for si, (idx, colset, yset, ptmask, colbits, ybits) in enumerate(SUBSETS):
        okW = False
        gxa = 0
        for v in colbits: gxa |= gx[v]
        if gxa & colset: okW = True
        if not okW:
            gya = 0
            for v in ybits: gya |= gy[v]
            if gya & yset: okW = True
        if not okW:
            fails.append(('lowW', si)); continue
        okD = False
        gua = 0
        for i in idx: gua |= gu[i]
        if gua & ptmask: okD = True
        if not okD:
            gva = 0
            for i in idx: gva |= gv[i]
            if gva & ptmask: okD = True
        if not okD:
            fails.append(('lowD', si)); continue
        # winner existence
        if not wfound:
            bad = False
            for v in colbits:
                if bx[v] & colset: bad = True; break
            if not bad:
                for v in ybits:
                    if by[v] & yset: bad = True; break
            if not bad: wfound = True
        if not dfound:
            bad = False
            for i in idx:
                if bu[i] & ptmask: bad = True; break
            if not bad:
                for i in idx:
                    if bv[i] & ptmask: bad = True; break
            if not bad: dfound = True
    gapv = dv - wv
    ok = (not fails) and wfound and dfound
    return ok, (1 if gapv > 0 else (-1 if gapv < 0 else 0)), fails

def verify_interval(a, b, w, d, expect_fail_side=None, label=""):
    """Verify claim on (a,b). expect_fail_side: None (all pass), 'left', 'right'.
    Returns (all_ok_pattern, tasks) where tasks = list of (point, ok, gap_sign, desc)."""
    atoms = atom_polys(w, d)
    rats, zones = collect_breakpoints(atoms, a, b)
    tasks = []
    allrats = sorted(rats)
    # build check points: cells between breakpoints; zones -> two dyadics each
    events = []
    for r0 in allrats:
        events.append((r0, 'rat', None))
    for z in zones:
        events.append((z[0], 'zone', z))
    events.sort(key=lambda e: (e[0], 0 if e[1] == 'zone' else 1))
    cur = a
    check_points = []  # (point, desc)
    for (pos, kind, z) in events:
        if kind == 'rat':
            if cur < pos:
                check_points.append(((cur + pos) / 2, f"cell({label})"))
            cur = pos
        else:
            l, r = z[0], z[1]
            if cur < l:
                check_points.append(((cur + l) / 2, f"cell({label})"))
            c1, c2 = zone_dyadics(z)
            check_points.append((c1, f"vcellL({label})"))
            check_points.append((c2, f"vcellR({label})"))
            cur = max(cur, r)
    if cur < b:
        check_points.append(((cur + b) / 2, f"cell({label})"))
    results = []
    for (m, desc) in check_points:
        ok, gs, fails = cell_check(m, w, d)
        results.append((m, ok, gs, desc, fails))
    return results, allrats, zones
