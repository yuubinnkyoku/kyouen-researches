#!/usr/bin/env python3
"""k5core2.py — Theorem C5 proof core (k=5 failure characterization), k=4
analogue of c4core.py (c4-proof-0312z kit), extended to the 22-point /
6-rung model of T5a (k5-prelim-0312z kit, K2651).

CLAIM (C5, to be proven): for the k=5 class (m = p^5*u), with t = A/B > 1:
  failure (D = W)  <=>  t in (a1, b1) union (a2, b2),
  a1 ~ 1.464136777, b1 ~ 1.518197553, a2 ~ 2.690453407, b2 ~ 2.792852486
  (exact definitions: unique roots of the crossing polynomials f_a1..f_b2,
  Sturm-certified in k5bounds.py / k5roots.py; zone JSONs in the prelim kit).
On failure W = D = 2*max(x3, x5) (interval 1) / 2*max(x5, -x4) (interval 2).

Method (single signed model): the 22-point set
  {(0,+-H0)} u {(+-x_j, +-H_j): j=1..5}
is invariant under independent sign flips of each x_j and H_j, so one fixed
signed-polynomial model (scale u*B^10) covers all t > 1:
  z_j = (t-i)^(10-j)(t+i)^j, rung r = 5-j,  x_r = Im z_j, H_r = Re z_j
(explicit factor table in K2651; primality of p is not needed — the model
brute equals the integer T5a brute for every coprime (A,B), see calibration).
W = min 5-subset axis span, D = same in (u,v) = (x-y, x+y), gap = D-W >= 0 (R0).

Verification is piecewise: on each piece the claim (w, d) is a pair of diff
polynomials; every one of the 26334 five-point subsets is checked against the
claim on sign-constant cells (Sturm-isolated roots of pair-diff-minus-claim
atoms as breakpoints). Boundaries between pieces are certified as unique roots
of the claim-crossing polynomials (or rational points, checked directly).
All arithmetic is exact (integers / Fractions). Deterministic.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations
from poly import (padd, psub, pmul, pneg, peval, isolate_roots, to_int_poly,
                  squarefree, sturm_chain, count_roots, pgcd, cauchy_bound,
                  refine_interval)

DEG = 10  # coordinate polys have degree <= 10; evaluations scaled by den^DEG

def _cmul(p, q):
    pr, pi = p; qr, qi = q
    n = len(pr) + len(qr) - 1
    re = [0] * n; im = [0] * n
    for i, a in enumerate(pr):
        for j, b in enumerate(qr):
            re[i + j] += a * b
        for j, b in enumerate(qi):
            im[i + j] += a * b
    for i, a in enumerate(pi):
        for j, b in enumerate(qr):
            im[i + j] += a * b
        for j, b in enumerate(qi):
            re[i + j] -= a * b
    return (re, im)

def zpoly(j, k=5):
    """z_j = (t-i)^(2k-j) (t+i)^j as (re, im) coefficient lists (low->high)."""
    tmi = ([0, 1], [-1, 0])
    tpi = ([0, 1], [1, 0])
    z = ([1], [0])
    for _ in range(2 * k - j):
        z = _cmul(z, tmi)
    for _ in range(j):
        z = _cmul(z, tpi)
    return z

def _neg(p):
    return [-c for c in p]

def build_model():
    xs = {}; Hs = {}
    for j in range(6):
        re, im = zpoly(j)
        r = 5 - j
        Hs[r] = list(re)
        xs[r] = list(im)
    zero = [0]
    # column (x-value) polynomials: 0, x1..x5, -x1..-x5  (11 values)
    COLS = [zero] + [xs[r] for r in range(1, 6)] + [_neg(xs[r]) for r in range(1, 6)]
    # y-value polynomials: H0..H5, -H0..-H5  (12 values)
    YS = [Hs[r] for r in range(6)] + [_neg(Hs[r]) for r in range(6)]
    # 22 points: 0,1 = (0, +-H0); rung r (1..5): 4 sign combos
    PX = [zero, zero]
    PY = [Hs[0], _neg(Hs[0])]
    for r in range(1, 6):
        for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            PX.append(xs[r] if sx > 0 else _neg(xs[r]))
            PY.append(Hs[r] if sy > 0 else _neg(Hs[r]))
    assert len(PX) == 22 and len(PY) == 22
    U = [psub(PX[i], PY[i]) for i in range(22)]
    V = [padd(PX[i], PY[i]) for i in range(22)]
    return dict(COLS=COLS, YS=YS, PX=PX, PY=PY, U=U, V=V,
                x1=xs[1], x2=xs[2], x3=xs[3], x4=xs[4], x5=xs[5],
                H0=Hs[0], H1=Hs[1], H2=Hs[2], H3=Hs[3], H4=Hs[4], H5=Hs[5])

OVERLAPS = []  # audit log of overlapping zones (must stay empty; see c4core)

M = build_model()
COLS, YS, U, V = M['COLS'], M['YS'], M['U'], M['V']

# point -> col index (0..10) / y index (0..11)
# cols: 0 -> 0; x_r -> r; -x_r -> 5+r.   ys: H_r -> r; -H_r -> 6+r.
PCOL = [0, 0]
PY_ = [0, 6]
for r in range(1, 6):
    PCOL += [r, r, 5 + r, 5 + r]
    PY_ += [r, 6 + r, r, 6 + r]

COL_PAIRS = [(i, j) for i in range(11) for j in range(11) if i != j]
Y_PAIRS = [(i, j) for i in range(12) for j in range(12) if i != j]
UV_PAIRS = [(i, j) for i in range(22) for j in range(22) if i != j]

def ev(poly, m):
    """Integer value of integer-coeff poly at m=Fraction, scaled by den^DEG."""
    p_, q_ = m.numerator, m.denominator
    r = 0
    for i, c in enumerate(poly):
        if c:
            r += int(c) * p_**i * q_**(DEG - i)
    return r

# ---- subset precomputation ------------------------------------------------
# W-side checks depend only on (colset, yset); dedupe.
_WSEEN = {}
SUBSETS_W = []   # (colset, yset, colbits, ybits)
SUBSETS_D = []   # (ptmask, idx)
for idx in combinations(range(22), 5):
    colset = 0; yset = 0; ptmask = 0
    for i in idx:
        colset |= 1 << PCOL[i]
        yset |= 1 << PY_[i]
        ptmask |= 1 << i
    key = (colset, yset)
    if key not in _WSEEN:
        _WSEEN[key] = len(SUBSETS_W)
        SUBSETS_W.append((colset, yset,
                          [v for v in range(11) if colset >> v & 1],
                          [v for v in range(12) if yset >> v & 1]))
    SUBSETS_D.append((ptmask, idx))
NSW = len(SUBSETS_W)
NSD = len(SUBSETS_D)

def brute_WD(m):
    """Exact W, D at rational m (integer arithmetic, scaled by den^DEG)."""
    X = [ev(M['PX'][i], m) for i in range(22)]
    Y = [ev(M['PY'][i], m) for i in range(22)]
    RU = [X[i] - Y[i] for i in range(22)]
    RV = [X[i] + Y[i] for i in range(22)]
    W = None; D = None
    for (ptmask, idx) in SUBSETS_D:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v < W:
            W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(max(us) - min(us), max(vs) - min(vs))
        if D is None or v < D:
            D = v
    return W, D

def brute_winners(m):
    """Exact W, D and the winner subsets (for structural checks)."""
    X = [ev(M['PX'][i], m) for i in range(22)]
    Y = [ev(M['PY'][i], m) for i in range(22)]
    RU = [X[i] - Y[i] for i in range(22)]
    RV = [X[i] + Y[i] for i in range(22)]
    W = None; D = None; wsub = []; dsub = []
    for (ptmask, idx) in SUBSETS_D:
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(max(xs) - min(xs), max(ys) - min(ys))
        if W is None or v <= W:
            if W is not None and v < W: wsub = []
            W = v; wsub.append(idx)
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(max(us) - min(us), max(vs) - min(vs))
        if D is None or v <= D:
            if D is not None and v < D: dsub = []
            D = v; dsub.append(idx)
    return W, D, wsub, dsub

def discover(m):
    """Candidate claim polys at m: (W, D, wc, dc); wc from col/y diffs,
    dc from u and v diffs (tagged)."""
    W, D = brute_WD(m)
    wc = []; dc = []
    for (i, j) in COL_PAIRS:
        if ev(psub(COLS[j], COLS[i]), m) == W:
            wc.append(('X', i, j, psub(COLS[j], COLS[i])))
    for (i, j) in Y_PAIRS:
        if ev(psub(YS[j], YS[i]), m) == W:
            wc.append(('Y', i, j, psub(YS[j], YS[i])))
    for (i, j) in UV_PAIRS:
        p = psub(U[j], U[i])
        if ev(p, m) == D:
            dc.append(('U', i, j, p))
        p = psub(V[j], V[i])
        if ev(p, m) == D:
            dc.append(('V', i, j, p))
    assert wc and dc, ("no candidate", m, W, D)
    return W, D, wc, dc

def poly_key(p):
    return tuple(int(c) for c in p)

def norm_key(p):
    """Sign/content-canonical key for dedup of root sets."""
    return tuple(to_int_poly([Fr(c) for c in p]))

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
    """Roots of atoms in (a,b): (rats set, zones list [(l,r,chain,poly)]).

    Duplicate polynomials are isolated once. Zones are then made pairwise
    disjoint: zones whose polynomials share the root in the overlap are MERGED
    (intersection interval, one chain — it isolates that root for both polys),
    zones around distinct roots are shrunk apart by exact bisection. This is
    required for full cell coverage (COVERAGE AUDIT below must stay empty)."""
    rats = set()
    zones = []
    seen = {}
    for (kind, i, j, poly) in atoms:
        if not poly:
            continue
        k = norm_key(poly)
        if k in seen:
            continue
        seen[k] = True
        zs, rs = isolate_roots([Fr(c) for c in poly], a, b)
        for r0 in rs:
            rats.add(r0)
        if zs:
            ch = sturm_chain([Fr(c) for c in squarefree([Fr(c) for c in poly])])
            for (l, r) in zs:
                l, r = refine_interval(ch, l, r, Fr(1, 1024))
                zones.append([l, r, ch, poly])
    # --- resolve overlaps (shared-root merge / distinct-root shrink) ---
    while True:
        zones = [z for z in zones if z[1] > z[0]]
        zones.sort(key=lambda z: (z[0], z[1]))
        ov = None
        for i in range(len(zones)):
            for j in range(i + 1, len(zones)):
                if zones[i][0] < zones[j][1] and zones[j][0] < zones[i][1]:
                    ov = (i, j)
                    break
                if zones[j][0] >= zones[i][1]:
                    break
            if ov:
                break
        if ov is None:
            break
        zi, zj = zones[ov[0]], zones[ov[1]]
        g = pgcd([Fr(c) for c in zi[3]], [Fr(c) for c in zj[3]])
        lo = max(zi[0], zj[0]); hi = min(zi[1], zj[1])
        shared = False
        if g and len(g) > 1:
            gz, grs = isolate_roots([Fr(c) for c in g], lo, hi)
            if len(gz) + len(grs) == 1:
                shared = True
        if shared:
            zi[0], zi[1] = lo, hi
            zj[1] = zj[0]  # kill zj
        else:
            guard = 0
            while zi[0] < zj[1] and zj[0] < zi[1] and guard < 200:
                m = (max(zi[0], zj[0]) + min(zi[1], zj[1])) / 2
                if count_roots(zi[2], zi[0], m) >= 1:
                    zi[1] = m
                else:
                    zi[0] = m
                if zi[0] < zj[1] and zj[0] < zi[1]:
                    if count_roots(zj[2], zj[0], m) >= 1:
                        zj[1] = m
                    else:
                        zj[0] = m
                guard += 1
            assert guard < 200, ("zone shrink did not converge", zi, zj)
    # --- split zones at rational roots strictly inside ---
    changed = True
    while changed:
        changed = False
        for z in zones:
            if z[1] <= z[0]:
                continue
            for r0 in rats:
                if z[0] < r0 < z[1]:
                    if count_roots(z[2], z[0], r0) == 1:
                        z[1] = r0
                    else:
                        z[0] = r0
                    changed = True
    zones = [z for z in zones if z[1] > z[0]]
    zones.sort(key=lambda z: (z[0], z[1]))
    # COVERAGE AUDIT: zones must now be pairwise disjoint.
    for i in range(len(zones)):
        for j in range(i + 1, len(zones)):
            if zones[i][0] < zones[j][1] and zones[j][0] < zones[i][1]:
                g = pgcd([Fr(c) for c in zones[i][3]], [Fr(c) for c in zones[j][3]])
                OVERLAPS.append((zones[i][0], zones[i][1], zones[j][0], zones[j][1],
                                 len(g) > 1))
    return rats, zones

def zone_dyadics(z):
    """Find c1 in (l, rho), c2 in (rho, r) for the zone's single root rho."""
    l, r, ch, _ = z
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
    cv = [ev(COLS[i], m) for i in range(11)]
    yv = [ev(YS[i], m) for i in range(12)]
    uv = [ev(U[i], m) for i in range(22)]
    vv = [ev(V[i], m) for i in range(22)]
    wv = ev(w, m); dv = ev(d, m)
    gx = [0] * 11; bx = [0] * 11
    for (i, j) in COL_PAIRS:
        s = cv[j] - cv[i] - wv
        if s >= 0: gx[i] |= 1 << j
        if s > 0:  bx[i] |= 1 << j
    gy = [0] * 12; by = [0] * 12
    for (i, j) in Y_PAIRS:
        s = yv[j] - yv[i] - wv
        if s >= 0: gy[i] |= 1 << j
        if s > 0:  by[i] |= 1 << j
    gu = [0] * 22; bu = [0] * 22; gv = [0] * 22; bv = [0] * 22
    for (i, j) in UV_PAIRS:
        s = uv[j] - uv[i] - dv
        if s >= 0: gu[i] |= 1 << j
        if s > 0:  bu[i] |= 1 << j
        s = vv[j] - vv[i] - dv
        if s >= 0: gv[i] |= 1 << j
        if s > 0:  bv[i] |= 1 << j
    wfound = False; dfound = False
    fails = []
    for (colset, yset, colbits, ybits) in SUBSETS_W:
        okW = False
        gxa = 0
        for v in colbits: gxa |= gx[v]
        if gxa & colset: okW = True
        if not okW:
            gya = 0
            for v in ybits: gya |= gy[v]
            if gya & yset: okW = True
        if not okW:
            fails.append(('lowW', colset, yset)); continue
        if not wfound:
            bad = False
            for v in colbits:
                if bx[v] & colset: bad = True; break
            if not bad:
                for v in ybits:
                    if by[v] & yset: bad = True; break
            if not bad: wfound = True
    wl = len(fails)
    for (ptmask, idx) in SUBSETS_D:
        okD = False
        gua = 0
        for i in idx: gua |= gu[i]
        if gua & ptmask: okD = True
        if not okD:
            gva = 0
            for i in idx: gva |= gv[i]
            if gva & ptmask: okD = True
        if not okD:
            fails.append(('lowD', ptmask)); continue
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
    return ok, (1 if gapv > 0 else (-1 if gapv < 0 else 0)), fails, wl

def verify_interval(a, b, w, d, stop_early=False, label=""):
    """Verify claim on (a,b). Returns (results, allrats, zones) where results =
    [(point, ok, gap_sign, desc, fails, lo, hi)] in increasing point order;
    stops after the first failing check point if stop_early."""
    atoms = atom_polys(w, d)
    rats, zones = collect_breakpoints(atoms, a, b)
    allrats = sorted(rats)
    events = []
    for r0 in allrats:
        events.append((r0, 'rat', None))
    for zi, z in enumerate(zones):
        events.append((z[0], 'zone', (z, zi)))
    events.sort(key=lambda e: (e[0], 0 if e[1] == 'zone' else 1))
    cur = a
    results = []
    def chk(m, desc, lo, hi):
        ok, gs, fails, wl = cell_check(m, w, d)
        results.append((m, ok, gs, desc, fails, lo, hi))
        return ok
    for (pos, kind, zt) in events:
        if kind == 'rat':
            if cur < pos:
                if not chk((cur + pos) / 2, "cell(%s)" % label, cur, pos) and stop_early:
                    return results, allrats, zones
            cur = pos
        else:
            z, zi = zt
            l, r = z[0], z[1]
            if cur < l:
                if not chk((cur + l) / 2, "cell(%s)" % label, cur, l) and stop_early:
                    return results, allrats, zones
            c1, c2 = zone_dyadics(z)
            if not chk(c1, "vcellL%d(%s)" % (zi, label), None, None) and stop_early:
                return results, allrats, zones
            if not chk(c2, "vcellR%d(%s)" % (zi, label), None, None) and stop_early:
                return results, allrats, zones
            cur = max(cur, r)
    if cur < b:
        chk((cur + b) / 2, "cell(%s)" % label, cur, b)
    return results, allrats, zones

# ---------------- calibration vs integer T5a side ----------------

def calibrate(cases=((5,1),(13,1),(17,1),(29,1),(41,1),(5,3),(13,3),(37,1))):
    """Model 22 points (x u*B^DEG) == integer_points(A,B,u); brute W/D equal."""
    import k5prelim_core as K5P
    ok = 0; bad = 0
    for (p, u) in cases:
        AB = K5P.find_AB(p)
        if AB is None:
            print("no rep", p); continue
        A, B = AB
        pts = K5P.integer_points(A, B, u)
        npts = len(pts)
        modpts = set()
        for i in range(22):
            xv = ev(M['PX'][i], Fr(A, B)) * u
            yv = ev(M['PY'][i], Fr(A, B)) * u
            modpts.add((xv, yv))
        match = (npts == 22) and (modpts == set(pts))
        bmsg = ""
        if u == 1 and npts == 22:
            Wi, Di = K5P.brute_int(pts)
            Wm, Dm = brute_WD(Fr(A, B))
            bmsg = f" W_int={Wi}==W_mod={Wm} D_int={Di}==D_mod={Dm} brute_match={Wi==Wm and Di==Dm}"
            if not (Wi == Wm and Di == Dm):
                match = False
        print(f"p={p} u={u} A={A} B={B}: npts={npts} set_match={match}{bmsg}")
        if match: ok += 1
        else: bad += 1
    print("CALIBRATE", "OK" if bad == 0 else "FAIL", f"({ok} ok / {bad} bad)")
    return bad == 0

if __name__ == '__main__':
    print("NSW(dedup W-subsets) =", NSW, " NSD =", NSD)
    print("x5^s =", M['x5'])
    print("H5^s =", M['H5'])
    calibrate()
