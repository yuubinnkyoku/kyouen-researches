#!/usr/bin/env python3
"""k6prelim.py — k=6 (m = p^6 u) prelim: T6a model, calibration, float failure
map, CC crossing census, exact Farey spot battery, ANGULAR equidistance lemma
and TIE TRIGONOMETRY (exact), sig1/tau/sig2 cot closed-form certificates.

Generalizes k5core.py/k5map.py (k5-prelim-0312z kit) to k=6.
- model: z_j = (t-i)^(12-j)(t+i)^j, rung r = 6-j, 26 points (Tka, K2649)
- exact integer side: Z[i] classes, mod-4 filter, calibration (Tka machine
  check extended from k<=5 (k5check.py) to k=6)
- discovery-only float failure map (D = W regions) and CC (W = 2|H_i|)
  crossing census; boundaries are NOT Sturm-certified here (unlike k5bounds)
- exact Farey spot battery: (star) W != 2|H_i|, (P3) pos <= 2, (P0)
  2|H_0| > W, gap = D - W >= 0 — finite support, exact integers
- ANG lemma (exact polynomial identities): rung directions equally spaced by
  2*phi (phi = arctan(1/t)), all rungs on the circle x^2+y^2=(t^2+1)^12;
  hence W/D/CC/pos structure depends on t only through phi
- TIE TRIGONOMETRY (exact): x_a +- x_b and H_a +- H_b factor as
  (t^2+1)^(k-a) * Re/Im((t+i)^{a+b}) * Re/Im((t+i)^{a-b}); all rung-pair ties
  occur only at t = cot(pi*m/(2s)) with s = a+b or |a-b| (cot lattice);
  by Olmsted's theorem no rational t > 1 is a tie/collision point
- SIGCOT certificates (exact): O8 = Re((t+i)^8) (K2652's O8), the sig2 octic
  9t^8-84t^6+126t^4-36t^2+1 = Im((t+i)^9) = (3t^2-1)(3t^6-27t^4+33t^2-1),
  Sturm uniqueness of the cubic root in (a2,b2) => sig2 = cot(pi/9) EXACTLY;
  sig1 = cot(3pi/16) and tau = cot(pi/16) via exact Z[sqrt2] certificates.

Deterministic. Stdlib only. Modes (argv[1], optional argv[2:3] = Bmin Bmax):
  calibrate | ang | tie | sigcot | map | cc | farey [Bmin Bmax] | report
JSON fragments go to outputs/ (merged by `report`).
"""
import sys, os, json, math
from fractions import Fraction as Fr
from itertools import combinations

K = 5
DEG = 2 * K          # 12
NPTS = 4 * K + 2     # 26
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")
os.makedirs(OUT, exist_ok=True)

# ---------------- complex polynomial machinery (int coeffs, low->high) ------

def _cmul(p, q):
    pr, pi = p; qr, qi = q
    n = len(pr) + len(qr) - 1
    re = [0] * n; im = [0] * n
    for i, a in enumerate(pr):
        for j, b in enumerate(qr): re[i + j] += a * b
        for j, b in enumerate(qi): im[i + j] += a * b
    for i, a in enumerate(pi):
        for j, b in enumerate(qr): im[i + j] += a * b
        for j, b in enumerate(qi): re[i + j] -= a * b
    return (re, im)

TMI = ([0, 1], [-1, 0])   # t - i
TPI = ([0, 1], [1, 0])    # t + i

def zpoly(j, k=K):
    """z_j = (t-i)^(2k-j)(t+i)^j as (re, im) coeff lists."""
    z = ([1], [0])
    for _ in range(2 * k - j): z = _cmul(z, TMI)
    for _ in range(j): z = _cmul(z, TPI)
    return z

def build_model(k=K):
    m = {}
    for j in range(k + 1):
        re, im = zpoly(j, k)
        m['H%d' % (k - j)] = re
        m['x%d' % (k - j)] = im   # r=0 -> im == 0
    return m

MP = build_model()

def _neg(p): return [-c for c in p]

# 26 points: 0,1 = (0, +-H0); rung r (1..6): 4 sign combos
PXp = [[0] * (DEG + 1), [0] * (DEG + 1)]
PYp = [MP['H0'], _neg(MP['H0'])]
for r in range(1, K + 1):
    xj = MP['x%d' % r]; Hj = MP['H%d' % r]
    for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        PXp.append(xj if sx > 0 else _neg(xj))
        PYp.append(Hj if sy > 0 else _neg(Hj))
assert len(PXp) == NPTS and len(PYp) == NPTS

# ---------------- canonical subsets (4-group orbit reduction) ---------------
# W and D are invariant under global x-flip and y-flip of the point set
# (each rung holds all 4 sign combos; axis x=0). Orbit reps suffice.

def build_flips():
    fx = list(range(NPTS)); fy = list(range(NPTS))
    fy[0], fy[1] = 1, 0
    for r in range(1, K + 1):
        b = 2 + 4 * (r - 1)
        # combos: 0:(+,+) 1:(+,-) 2:(-,+) 3:(-,-)
        fx[b], fx[b + 2] = b + 2, b
        fx[b + 1], fx[b + 3] = b + 3, b + 1
        fy[b], fy[b + 1] = b + 1, b
        fy[b + 2], fy[b + 3] = b + 3, b + 2
    return fx, fy

def canonical_subsets():
    fx, fy = build_flips()
    def ap(perm, s): return tuple(sorted(perm[i] for i in s))
    seen = set(); canon = []
    for s in combinations(range(NPTS), 5):
        if s in seen: continue
        o1 = ap(fx, s); o2 = ap(fy, s); o3 = ap(fx, o2)
        orb = [s, o1, o2, o3]
        seen.update(orb)
        canon.append(min(orb))
    return canon

SUBC = canonical_subsets()
SUBSETS_FULL = None  # built lazily for validation only

def _validate_reduction():
    global SUBSETS_FULL
    SUBSETS_FULL = list(combinations(range(NPTS), 5))
    assert len(SUBSETS_FULL) == math.comb(NPTS, 5)
    for t in (1.3, 2.7, 5.5):
        Wc, Dc, _, _ = WD(t, sub=SUBC)
        Wf, Df, _, _ = WD(t, sub=SUBSETS_FULL)
        assert abs(Wc - Wf) < 1e-12 * max(1, abs(Wf)), (t, Wc, Wf)
        assert abs(Dc - Df) < 1e-12 * max(1, abs(Df)), (t, Dc, Df)
    return len(SUBC), len(SUBSETS_FULL)

# ---------------- float W/D --------------------------------------------------

def pev(p, t):
    r = 0.0
    for c in reversed(p): r = r * t + c
    return r

def WD(t, sub=SUBC):
    X = [pev(p, t) for p in PXp]
    Y = [pev(p, t) for p in PYp]
    RU = [X[i] - Y[i] for i in range(NPTS)]
    RV = [X[i] + Y[i] for i in range(NPTS)]
    W = 1e300; D = 1e300; ws = -1; ds = -1
    for si, idx in enumerate(sub):
        i0, i1, i2, i3, i4 = idx
        a = X[i0]; b = X[i1]; c = X[i2]; d = X[i3]; e = X[i4]
        xs = a if a > b else b
        xs = xs if xs > c else c
        xs = xs if xs > d else d
        xs = xs if xs > e else e
        xn = a if a < b else b
        xn = xn if xn < c else c
        xn = xn if xn < d else d
        xn = xn if xn < e else e
        a = Y[i0]; b = Y[i1]; c = Y[i2]; d = Y[i3]; e = Y[i4]
        ys = a if a > b else b
        ys = ys if ys > c else c
        ys = ys if ys > d else d
        ys = ys if ys > e else e
        yn = a if a < b else b
        yn = yn if yn < c else c
        yn = yn if yn < d else d
        yn = yn if yn < e else e
        v = xs - xn; v2 = ys - yn
        if v2 > v: v = v2
        if v < W: W = v; ws = si
        a = RU[i0]; b = RU[i1]; c = RU[i2]; d = RU[i3]; e = RU[i4]
        us = a if a > b else b
        us = us if us > c else c
        us = us if us > d else d
        us = us if us > e else e
        un = a if a < b else b
        un = un if un < c else c
        un = un if un < d else d
        un = un if un < e else e
        a = RV[i0]; b = RV[i1]; c = RV[i2]; d = RV[i3]; e = RV[i4]
        vs = a if a > b else b
        vs = vs if vs > c else c
        vs = vs if vs > d else d
        vs = vs if vs > e else e
        vn = a if a < b else b
        vn = vn if vn < c else c
        vn = vn if vn < d else d
        vn = vn if vn < e else e
        v = us - un; v2 = vs - vn
        if v2 > v: v = v2
        if v < D: D = v; ds = si
    return W, D, ws, ds

def Hvals_float(t):
    return [pev(MP['H%d' % r], t) for r in range(K + 1)]

def xvals_float(t):
    return [pev(MP['x%d' % r], t) for r in range(K + 1)]

# ---------------- exact integer W/D at t = A/B -------------------------------

def iev(p, A, B):
    return sum(c * A**i * B**(DEG - i) for i, c in enumerate(p))

def WD_int(A, B, sub=SUBC):
    X = [iev(p, A, B) for p in PXp]
    Y = [iev(p, A, B) for p in PYp]
    RU = [X[i] - Y[i] for i in range(NPTS)]
    RV = [X[i] + Y[i] for i in range(NPTS)]
    W = None; D = None
    for idx in sub:
        i0, i1, i2, i3, i4 = idx
        a = X[i0]; b = X[i1]; c = X[i2]; d = X[i3]; e = X[i4]
        xs = a if a > b else b
        xs = xs if xs > c else c
        xs = xs if xs > d else d
        xs = xs if xs > e else e
        xn = a if a < b else b
        xn = xn if xn < c else c
        xn = xn if xn < d else d
        xn = xn if xn < e else e
        a = Y[i0]; b = Y[i1]; c = Y[i2]; d = Y[i3]; e = Y[i4]
        ys = a if a > b else b
        ys = ys if ys > c else c
        ys = ys if ys > d else d
        ys = ys if ys > e else e
        yn = a if a < b else b
        yn = yn if yn < c else c
        yn = yn if yn < d else d
        yn = yn if yn < e else e
        v = xs - xn; v2 = ys - yn
        if v2 > v: v = v2
        if W is None or v < W: W = v
        a = RU[i0]; b = RU[i1]; c = RU[i2]; d = RU[i3]; e = RU[i4]
        us = a if a > b else b
        us = us if us > c else c
        us = us if us > d else d
        us = us if us > e else e
        un = a if a < b else b
        un = un if un < c else c
        un = un if un < d else d
        un = un if un < e else e
        a = RV[i0]; b = RV[i1]; c = RV[i2]; d = RV[i3]; e = RV[i4]
        vs = a if a > b else b
        vs = vs if vs > c else c
        vs = vs if vs > d else d
        vs = vs if vs > e else e
        vn = a if a < b else b
        vn = vn if vn < c else c
        vn = vn if vn < d else d
        vn = vn if vn < e else e
        v = us - un; v2 = vs - vn
        if v2 > v: v = v2
        if D is None or v < D: D = v
    return W, D

def Hint(A, B):
    return [iev(MP['H%d' % r], A, B) for r in range(K + 1)]

# ---------------- integer side (ground truth via Z[i] classes) -------------

def cipow(z, n):
    x, y = 1, 0
    for _ in range(n):
        x, y = x * z[0] - y * z[1], x * z[1] + y * z[0]
    return (x, y)

def integer_points(A, B, u, k=K):
    """The k-class point set for m-label p^k u, p = A^2+B^2:
    all (Re, Im) of i^s (A+iB)^j (A-iB)^{2k-j} u, j = 0..2k, s = 0..3,
    filtered by Re == 0 mod 4 (k5core.py convention)."""
    pts = set()
    aib = (A, B); aibc = (A, -B)
    for j in range(0, 2 * k + 1):
        w = cipow(aib, j); w2 = cipow(aibc, 2 * k - j)
        re = w[0] * w2[0] - w[1] * w2[1]
        im = w[0] * w2[1] + w[1] * w2[0]
        re *= u; im *= u
        for s in range(4):
            rr, ii = re, im
            for _ in range(s): rr, ii = -ii, rr
            if rr % 4 == 0:
                pts.add((rr, ii))
    return sorted(pts)

def brute_int_full(pts):
    """Exact W, D of an explicit point set over ALL C(26,5) subsets."""
    n = len(pts)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    RU = [X[i] - Y[i] for i in range(n)]
    RV = [X[i] + Y[i] for i in range(n)]
    W = None; D = None
    for idx in combinations(range(n), 5):
        xs = [X[i] for i in idx]; ys = [Y[i] for i in idx]
        v = max(xs) - min(xs); v2 = max(ys) - min(ys)
        if v2 > v: v = v2
        if W is None or v < W: W = v
        us = [RU[i] for i in idx]; vs = [RV[i] for i in idx]
        v = max(us) - min(us); v2 = max(vs) - min(vs)
        if v2 > v: v = v2
        if D is None or v < D: D = v
    return W, D

def find_AB(p):
    for B in range(1, math.isqrt(p)):
        A2 = p - B * B
        A = math.isqrt(A2)
        if A * A == A2 and A > B and math.gcd(A, B) == 1 and (A - B) % 2 == 1:
            return (A, B)
    return None

CAL_CASES = ((5, 1), (13, 1), (17, 1), (29, 1), (41, 1), (5, 3), (13, 3), (37, 1))

def mode_calibrate():
    ncan, nfull = _validate_reduction()
    res = {"canonical_subsets": ncan, "full_subsets": nfull,
           "cases": [], "all_ok": None}
    ok = 0; bad = 0
    for (p, u) in CAL_CASES:
        AB = find_AB(p)
        if AB is None:
            res["cases"].append({"p": p, "u": u, "rep": None}); bad += 1; continue
        A, B = AB
        pts = integer_points(A, B, u)
        npts = len(pts)
        modpts = set()
        for i in range(NPTS):
            xv = iev(PXp[i], A, B) * u
            yv = iev(PYp[i], A, B) * u
            modpts.add((xv, yv))
        match = (npts == NPTS) and (modpts == set(pts))
        row = {"p": p, "u": u, "A": A, "B": B, "t": "%d/%d" % (A, B),
               "npts": npts, "set_match": match}
        if u == 1 and match:
            Wi, Di = brute_int_full(pts)                # full 65,780, int layout
            Wm, Dm = WD_int(A, B)                       # canonical, model layout
            Wf, Df = WD_int(A, B, sub=SUBSETS_FULL)     # full, model layout
            row["W_int"] = Wi; row["D_int"] = Di
            row["W_mod"] = Wm; row["D_mod"] = Dm
            row["brute_match"] = (Wi == Wm and Di == Dm and Wi == Wf and Di == Df)
            match = match and row["brute_match"]
            print("p=%d u=%d A=%d B=%d: npts=%d set_match=%s W_int=%d==W_mod=%d D_int=%d==D_mod=%d brute_match=%s" % (
                p, u, A, B, npts, row["set_match"], Wi, Wm, Di, Dm, row["brute_match"]), flush=True)
        else:
            print("p=%d u=%d A=%d B=%d: npts=%d set_match=%s" % (
                p, u, A, B, npts, match), flush=True)
        res["cases"].append(row)
        if match: ok += 1
        else: bad += 1
    res["all_ok"] = (bad == 0)
    print("CALIBRATE", "OK" if bad == 0 else "FAIL", "(%d ok / %d bad)" % (ok, bad))
    _dump("k6calibrate.json", res)
    return res["all_ok"]

# ---------------- scalar poly helpers (exact) ---------------------------------

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def padd(a, b):
    n = max(len(a), len(b)); r = [0] * n
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    return r

def pneg(a): return [-x for x in a]

def _eqz(a, b):
    a = list(a); b = list(b)
    while a and a[-1] == 0: a.pop()
    while b and b[-1] == 0: b.pop()
    return a == b

def TSQ(): return [1, 0, 1]   # t^2 + 1

def _tsq_pow(e):
    r = [1]
    for _ in range(e): r = pmul(r, TSQ())
    return r

def _cipow_poly(n):
    """(t+i)^n as (re, im) int coeff lists."""
    z = ([1], [0])
    for _ in range(n): z = _cmul(z, TPI)
    return z

# ---------------- ANG lemma (exact) -------------------------------------------

def mode_ang():
    res = {"equidistance": [], "on_circle": [], "unit_circle_spot": [],
           "collision_cot_lattice_k6": [], "all_ok": None}
    ok = True
    # (1) z_{j+1}*(t-i) == z_j*(t+i)  (equal angular spacing 2*phi)
    for j in range(K):
        zj = zpoly(j); zj1 = zpoly(j + 1)
        lhs = _cmul(zj1, TMI); rhs = _cmul(zj, TPI)
        okc = (lhs[0] == rhs[0] and lhs[1] == rhs[1])
        res["equidistance"].append({"j": j, "ok": okc})
        ok = ok and okc
    # (2) x_r^2 + H_r^2 == (t^2+1)^{2K}
    circ = _tsq_pow(2 * K)
    for r in range(K + 1):
        s = padd(pmul(MP['x%d' % r], MP['x%d' % r]),
                 pmul(MP['H%d' % r], MP['H%d' % r]))
        okc = (s == circ)
        res["on_circle"].append({"r": r, "ok": okc})
        ok = ok and okc
    # (3) float spot: model points == R*(sin 2r phi, cos 2r phi) combos
    for t in (1.3, 2.0, 3.7, 8.2):
        phi = math.atan(1.0 / t); R = (t * t + 1.0) ** K
        pts = set()
        for r in range(1, K + 1):
            sx = R * math.sin(2 * r * phi); cy = R * math.cos(2 * r * phi)
            for a in (sx, -sx):
                for b in (cy, -cy): pts.add((a, b))
        pts.add((0.0, R)); pts.add((0.0, -R))
        md = set()
        for i in range(NPTS):
            md.add((pev(PXp[i], t), pev(PYp[i], t)))
        dmax = max(min(max(abs(a - c), abs(b - d)) for (c, d) in pts)
                   for (a, b) in md)
        okc = dmax < 1e-8 * R and len(md) == NPTS
        res["unit_circle_spot"].append({"t": t, "maxdev_rel": dmax / R,
                                        "distinct": len(md), "ok": okc})
        ok = ok and okc
    # (4) collision cot-lattice for k=6: rung-pair direction collisions.
    # 4-combo sets of rungs a<b coincide iff 2(a+b)phi == pi*m or
    # 2(b-a)phi == pi*m  (theta_a = +-theta_b mod pi), phi in (0, pi/4).
    seen = {}
    for a in range(0, K + 1):
        for b in range(a + 1, K + 1):
            for s in (a + b, b - a):
                if s == 0: continue
                m = 1
                while Fr(m, 2 * s) < Fr(1, 4):
                    phi = Fr(m, 2 * s)
                    lst = seen.setdefault((phi, s), [])
                    if (a, b) not in lst: lst.append((a, b))
                    m += 1
    for (phi, s), pairs in sorted(seen.items()):
        ph = float(phi) * math.pi
        res["collision_cot_lattice_k6"].append({
            "phi_over_pi": "%d/%d" % (phi.numerator, phi.denominator),
            "t_cot": 1.0 / math.tan(ph), "s": s, "pairs": pairs})
    print("ANG collisions (k=6): %d phi-values" % len(res["collision_cot_lattice_k6"]))
    for row in res["collision_cot_lattice_k6"]:
        print("  phi=%s*pi  t=%.9f  s=%d  pairs=%s" % (
            row["phi_over_pi"], row["t_cot"], row["s"], row["pairs"]))
    res["all_ok"] = ok
    print("ANG", "OK" if ok else "FAIL")
    _dump("k6ang.json", res)
    return ok

# ---------------- TIE TRIGONOMETRY (exact) ------------------------------------

def mode_tie():
    res = {"identities": [], "all_ok": None}
    ok = True
    for k in (5, K):
        R = {}
        for j in range(k + 1):
            re, im = zpoly(j, k)
            R['H%d' % (k - j)] = re; R['x%d' % (k - j)] = im
        for a in range(1, k + 1):
            for b in range(0, a + 1):
                if b == a and a != 0: continue
                sab = _cipow_poly(a + b); smb = _cipow_poly(a - b)
                fac = _tsq_pow(k - a)
                xa = R['x%d' % a]
                Ha = R['H%d' % a]
                xb = R['x%d' % b] if b >= 1 else [0]
                Hb = R['H%d' % b] if b >= 1 else R['H0']
                exp = {
                  "x_a-x_b": [c * -2 for c in pmul(pmul(fac, sab[0]), smb[1])],
                  "x_a+x_b": [c * -2 for c in pmul(pmul(fac, sab[1]), smb[0])],
                  "H_a-H_b": [c * -2 for c in pmul(pmul(fac, sab[1]), smb[1])],
                  "H_a+H_b": [c * 2 for c in pmul(pmul(fac, sab[0]), smb[0])],
                }
                got = {
                  "x_a-x_b": padd(xa, pneg(xb)),
                  "x_a+x_b": padd(xa, xb),
                  "H_a-H_b": padd(Ha, pneg(Hb)),
                  "H_a+H_b": padd(Ha, Hb),
                }
                for key in exp:
                    e = exp[key]; g = got[key]
                    n = max(len(e), len(g))
                    ee = e + [0] * (n - len(e)); gg = g + [0] * (n - len(g))
                    okc = (ee == gg)
                    res["identities"].append({"k": k, "a": a, "b": b,
                                              "id": key, "ok": okc})
                    ok = ok and okc
    n_tot = len(res["identities"]); n_ok = sum(r["ok"] for r in res["identities"])
    print("TIE identities: %d/%d ok (k=5 and k=6, x/H +- forms, incl. rung 0)" %
          (n_ok, n_tot))
    # K2652 reproductions
    R5 = {}
    for j in range(6):
        re, im = zpoly(j, 5)
        R5['H%d' % (5 - j)] = re; R5['x%d' % (5 - j)] = im
    O8 = [1, 0, -28, 0, 70, 0, -28, 0, 1]
    OCT9 = [1, 0, -36, 0, 126, 0, -84, 0, 9]
    s8 = _cipow_poly(8); s9 = _cipow_poly(9)
    res["O8_is_Re_tpi_8"] = _eqz(s8[0], O8)
    res["OCT9_is_Im_tpi_9"] = _eqz(s9[1], OCT9)
    x5m3 = padd(R5['x5'], pneg(R5['x3']))
    x5p4 = padd(R5['x5'], R5['x4'])
    res["x5_minus_x3_is_-4t_O8"] = _eqz(x5m3, pmul([0, -4], O8))
    res["x5_plus_x4_is_-2t_OCT9"] = _eqz(x5p4, pmul([0, -2], OCT9))
    print("O8 == Re((t+i)^8):", res["O8_is_Re_tpi_8"],
          " OCT9 == Im((t+i)^9):", res["OCT9_is_Im_tpi_9"],
          " x5-x3 == -4t*O8:", res["x5_minus_x3_is_-4t_O8"],
          " x5+x4 == -2t*OCT9:", res["x5_plus_x4_is_-2t_OCT9"])
    ok = ok and res["O8_is_Re_tpi_8"] and res["OCT9_is_Im_tpi_9"] \
         and res["x5_minus_x3_is_-4t_O8"] and res["x5_plus_x4_is_-2t_OCT9"]
    res["all_ok"] = ok
    print("TIE", "OK" if ok else "FAIL")
    _dump("k6tie.json", res)
    return ok

# ---------------- SIGCOT certificates (exact) --------------------------------

def _sturm_chain(p):
    """Sturm chain of poly p (coeffs low->high, int or Fraction)."""
    def deriv(q):
        d = [Fr(i * c) for i, c in enumerate(q)][1:]
        return d if d else [Fr(0)]
    def rem(u, v):
        u = [Fr(c) for c in u]; v = [Fr(c) for c in v]
        while len(u) >= len(v) and any(u):
            lc = u[-1] / v[-1]
            sh = len(u) - len(v)
            for i, c in enumerate(v): u[sh + i] -= lc * c
            while u and u[-1] == 0: u.pop()
            if len(u) < len(v): break
        return u
    chain = [[Fr(c) for c in p], deriv(p)]
    while True:
        r = [Fr(-c) for c in rem(chain[-2], chain[-1])]
        if not any(r): break
        chain.append(r)
        if len(r) == 1: break
    return chain

def _sign_changes(chain, x):
    sgn = []
    for q in chain:
        v = Fr(0)
        for c in reversed(q): v = v * x + c
        if v != 0: sgn.append(1 if v > 0 else -1)
    ch = 0
    for i in range(len(sgn) - 1):
        if sgn[i] != sgn[i + 1]: ch += 1
    return ch

def sturm_count(p, lo, hi):
    """distinct real roots of p in (lo, hi), lo/hi Fractions, not roots."""
    ch = _sturm_chain(p)
    return _sign_changes(ch, lo) - _sign_changes(ch, hi)

def mode_sigcot():
    res = {"all_ok": None}
    ok = True
    def q2mul(u, v):
        return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])
    # cert 1: (sqrt2-1)^2*(4+2sqrt2) == 4-2sqrt2  =>  (sqrt2-1)*sqrt(4+2sqrt2)
    #         == sqrt(4-2sqrt2) (both sides > 0)
    res["cert1_sqrt2"] = (q2mul((3, -2), (4, 2)) == (4, -2))
    # cert 2: (1+sqrt2)^2*(4-2sqrt2) == 4+2sqrt2  =>  (1+sqrt2)*sqrt(4-2sqrt2)
    #         == sqrt(4+2sqrt2)
    res["cert2_sqrt2"] = (q2mul((3, 2), (4, -2)) == (4, 2))
    ok = ok and res["cert1_sqrt2"] and res["cert2_sqrt2"]
    # octic factorization: OCT9 == (3t^2-1) * CUB  (exact)
    OCT9 = [1, 0, -36, 0, 126, 0, -84, 0, 9]
    CUB = [-1, 0, 33, 0, -27, 0, 3]
    res["OCT9_factorization"] = _eqz(pmul([-1, 0, 3], CUB), OCT9)
    # triple-angle identity: (3t^2-1)^2 - 3t^2(t^2-3)^2 == -CUB
    m1 = pmul([-1, 0, 3], [-1, 0, 3])
    m2 = pmul(pmul([0, 0, 3], [-3, 0, 1]), [-3, 0, 1])
    res["triple_angle_to_cubic"] = _eqz(padd(m1, pneg(m2)), pneg(CUB))
    ok = ok and res["OCT9_factorization"] and res["triple_angle_to_cubic"]
    # Sturm uniqueness: CUB and OCT9 have exactly 1 root in (a2, b2)
    a2lo = Fr(739546201295, 274877906944)
    b2hi = Fr(383846723015, 137438953472)
    res["cubic_roots_in_a2b2"] = sturm_count(CUB, a2lo, b2hi)
    res["octic_roots_in_a2b2"] = sturm_count(OCT9, a2lo, b2hi)
    ok = ok and res["cubic_roots_in_a2b2"] == 1 and res["octic_roots_in_a2b2"] == 1
    # float cross-checks
    c9 = 1.0 / math.tan(math.pi / 9)
    s1c = 1.0 / math.tan(3 * math.pi / 16)
    tauc = 1.0 / math.tan(math.pi / 16)
    def pev2(p, t):
        r = 0.0
        for cc in reversed(p): r = r * t + cc
        return r
    O8 = [1, 0, -28, 0, 70, 0, -28, 0, 1]
    res["cot_pi_9"] = c9
    res["cot_3pi_16"] = s1c
    res["cot_pi_16"] = tauc
    res["cubic_at_cot_pi_9"] = pev2(CUB, c9)
    res["O8_at_cot_3pi_16"] = pev2(O8, s1c)
    res["O8_at_cot_pi_16"] = pev2(O8, tauc)
    res["cot_pi_9_in_a2b2"] = (float(a2lo) < c9 < float(b2hi))
    res["cot_3pi_16_matches_sig1"] = abs(s1c - 1.496605762665489) < 1e-12
    res["cot_pi_16_matches_tau"] = \
        abs(tauc - ((1 + math.sqrt(2)) + math.sqrt(4 + 2 * math.sqrt(2)))) < 1e-12
    ok = ok and res["cot_pi_9_in_a2b2"] and res["cot_3pi_16_matches_sig1"] \
         and res["cot_pi_16_matches_tau"] \
         and abs(res["cubic_at_cot_pi_9"]) < 1e-8 \
         and abs(res["O8_at_cot_3pi_16"]) < 1e-6 \
         and abs(res["O8_at_cot_pi_16"]) < 1e-6
    res["all_ok"] = ok
    print("SIGCOT cert1:", res["cert1_sqrt2"], "cert2:", res["cert2_sqrt2"])
    print("OCT9 == (3t^2-1)*CUB:", res["OCT9_factorization"],
          " triple-angle:", res["triple_angle_to_cubic"])
    print("Sturm roots in (a2,b2): cubic=%d octic=%d" %
          (res["cubic_roots_in_a2b2"], res["octic_roots_in_a2b2"]))
    print("cot(pi/9)=%.15f in (a2,b2): %s  cubic@cot=%.2e" %
          (c9, res["cot_pi_9_in_a2b2"], res["cubic_at_cot_pi_9"]))
    print("cot(3pi/16)=%.15f  sigma1 match: %s (O8@cot=%.2e)" %
          (s1c, res["cot_3pi_16_matches_sig1"], res["O8_at_cot_3pi_16"]))
    print("cot(pi/16)=%.15f  tau match: %s (O8@cot=%.2e)" %
          (tauc, res["cot_pi_16_matches_tau"], res["O8_at_cot_pi_16"]))
    print("SIGCOT", "OK" if ok else "FAIL")
    _dump("k6sigcot.json", res)
    return ok

# ---------------- grid spec (float discovery) ---------------------------------

def build_grid():
    grid = []
    t = 1.0 + 0.002
    while t <= 4.0:
        grid.append(round(t, 6)); t += 0.005
    t = 4.01
    while t <= 10.0:
        grid.append(round(t, 6)); t += 0.02
    t = 10.05
    while t <= 30.0:
        grid.append(round(t, 6)); t += 0.2
    return grid

# ---------------- failure map (float, discovery only) ------------------------

def mode_map():
    grid = build_grid()
    rows = []
    prev = None
    trans = []
    for t in grid:
        W, D, ws, ds = WD(t)
        f = abs(W - D) <= 1e-9 * max(1.0, abs(W))
        Hv = Hvals_float(t); xv = xvals_float(t)
        ftype = None
        if f:
            for a in range(1, K + 1):
                if abs(W - 2 * abs(xv[a])) <= 1e-9 * max(1.0, abs(W)):
                    ftype = "2x%d" % a; break
            if ftype is None:
                for a in range(1, K + 1):
                    if abs(W - 2 * abs(Hv[a])) <= 1e-9 * max(1.0, abs(W)):
                        ftype = "2H%d" % a; break
        rows.append({"t": t, "W": W, "D": D, "fail": f, "ftype": ftype,
                     "wsub": ws, "dsub": ds})
        if prev is not None and prev["fail"] != f:
            trans.append({"lo": prev["t"], "hi": t, "enter": f})
        prev = rows[-1]
    probes = []
    for t in (50.0, 100.0, 1000.0, 10000.0):
        W, D, _, _ = WD(t)
        probes.append({"t": t, "W": W, "D": D,
                       "fail": abs(W - D) <= 1e-9 * max(1.0, abs(W))})
    refined = []
    for tr in trans:
        a, b = tr["lo"], tr["hi"]
        Wa, Da, _, _ = WD(a); fa = abs(Wa - Da) <= 1e-9 * max(1.0, abs(Wa))
        Wb, Db, _, _ = WD(b); fb = abs(Wb - Db) <= 1e-9 * max(1.0, abs(Wb))
        if fa == fb:
            refined.append({"near": 0.5 * (a + b), "enter": tr["enter"],
                            "note": "predicate flapped", "lo": a, "hi": b})
            continue
        for _ in range(45):
            m = 0.5 * (a + b)
            Wm, Dm, _, _ = WD(m)
            fm = abs(Wm - Dm) <= 1e-9 * max(1.0, abs(Wm))
            if fm == fa: a = m
            else: b = m
        refined.append({"boundary": 0.5 * (a + b), "enter": tr["enter"],
                        "width": b - a, "near": 0.5 * (tr["lo"] + tr["hi"])})
    res = {"n_grid": len(grid), "transitions": refined,
           "probes_large_t": probes,
           "fail_grid_points": sum(1 for r in rows if r["fail"]),
           "first_fail_t": min((r["t"] for r in rows if r["fail"]),
                               default=None),
           "fail_ftypes": sorted({r["ftype"] for r in rows if r["fail"]}),
           "gap_min_rel": min((r["D"] - r["W"]) / max(1.0, abs(r["W"]))
                              for r in rows),
           "rows": rows}
    print("MAP: grid %d pts, fail pts %d, transitions %d" %
          (len(grid), res["fail_grid_points"], len(trans)))
    for r in refined:
        print("  boundary ~ %.9f  enter=%s  width=%.2e" %
              (r.get("boundary", float('nan')), r["enter"], r.get("width", -1)))
    for p in probes:
        print("  probe t=%g W=%.6g D=%.6g fail=%s" %
              (p["t"], p["W"], p["D"], p["fail"]))
    print("  failure value types seen:", res["fail_ftypes"])
    print("  first fail t:", res["first_fail_t"])
    _dump("k6map.json", res)
    return True

# ---------------- CC census (float, discovery only) --------------------------

def build_grid_fine():
    grid = []
    t = 1.0 + 0.0005
    while t <= 4.0:
        grid.append(round(t, 7)); t += 0.001
    t = 4.001
    while t <= 10.0:
        grid.append(round(t, 7)); t += 0.005
    t = 10.01
    while t <= 30.0:
        grid.append(round(t, 7)); t += 0.1
    return grid

def mode_cc():
    grid = build_grid_fine()
    data = []
    for t in grid:
        W, D, _, _ = WD(t)
        Hv = Hvals_float(t)
        data.append((t, W, Hv))
    cands = []
    tang = []
    for i in range(1, K + 1):
        g = [(t, W - 2 * abs(Hv[i])) for (t, W, Hv) in data]
        for j in range(len(g) - 1):
            if (g[j][1] > 0) != (g[j + 1][1] > 0) and g[j][1] != 0:
                a, b = g[j][0], g[j + 1][0]
                ga, gb = g[j][1], g[j + 1][1]
                for _ in range(45):
                    m = 0.5 * (a + b)
                    Wm, _, _, _ = WD(m); Hm = Hvals_float(m)
                    gm = Wm - 2 * abs(Hm[i])
                    if (gm > 0) == (ga > 0): a, ga = m, gm
                    else: b, gb = m, gm
                cands.append({"i": i, "t": 0.5 * (a + b), "width": b - a,
                              "sign_lo": "W>2H" if ga > 0 else "W<2H"})
        for j in range(1, len(g) - 1):
            scale = max(1.0, abs(data[j][1]), 2 * abs(data[j][2][i]))
            if abs(g[j][1]) < 1e-3 * scale and abs(g[j][1]) <= abs(g[j - 1][1]) \
               and abs(g[j][1]) <= abs(g[j + 1][1]) \
               and (g[j - 1][1] > 0) == (g[j + 1][1] > 0):
                tang.append({"i": i, "t": g[j][0], "g_rel": g[j][1] / scale})
    # (P0) float support: g0 = W - 2|H0| must be NEGATIVE everywhere
    g0max_rel = max((W - 2 * abs(Hv[0])) / max(1.0, W) for (t, W, Hv) in data)
    cands.sort(key=lambda r: r["t"])
    res = {"n_grid": len(grid), "cc_crossings": cands,
           "n_crossings": len(cands),
           "per_i": {str(i): sum(1 for c in cands if c["i"] == i)
                     for i in range(1, K + 1)},
           "tangency_candidates": tang, "g0_max_rel": g0max_rel,
           "p0_float_support": (g0max_rel < 0.0)}
    # sigma-analog section is k=6-specific; for the k=5 methodological
    # validation run, print the census summary and stop here.
    if K < 6:
        print("CC(k=5 methodological validation): %d crossings; per-i: %s; "
              "tangency cands: %d; p0 float support: %s" %
              (res["n_crossings"], res["per_i"],
               len(res["tangency_candidates"]), res["p0_float_support"]))
        for c in res["cc_crossings"]:
            print("  i=%d t~%.12f %s" % (c["i"], c["t"], c["sign_lo"]))
        for c in res["tangency_candidates"]:
            print("  TANG i=%d t~%.6f g_rel=%.3e" % (c["i"], c["t"], c["g_rel"]))
        _dump("k5xcc.json", res)
        return True
    lo, hi = 3.38, 3.42
    def x56(t):
        xv = xvals_float(t)
        return xv[5] + xv[6]
    fla = x56(lo); flb = x56(hi)
    if fla * flb < 0:
        a, b = lo, hi
        for _ in range(60):
            m = 0.5 * (a + b)
            if (x56(m) > 0) == (fla > 0): a = m
            else: b = m
        res["sigma_analog_tie_x5_plus_x6"] = 0.5 * (a + b)
        res["cot_pi_11"] = 1.0 / math.tan(math.pi / 11)
        res["sigma_analog_matches_cot_pi_11"] = \
            abs(res["sigma_analog_tie_x5_plus_x6"] - res["cot_pi_11"]) < 1e-9
    print("CC: %d crossings on grid; per-i: %s; tangency cands: %d" %
          (len(cands), res["per_i"], len(tang)))
    for c in cands:
        print("  CC i=%d t~%.9f width=%.2e %s" %
              (c["i"], c["t"], c["width"], c["sign_lo"]))
    for c in tang[:30]:
        print("  TANG i=%d t~%.6f g=%.3e" % (c["i"], c["t"], c["g"]))
    print("  g0 max rel (W-2|H0|)/W = %.6g — P0 float support: %s" %
          (res["g0_max_rel"], res["p0_float_support"]))
    if "sigma_analog_tie_x5_plus_x6" in res:
        print("  sigma-analog tie x5+x6=0 at t=%.12f  cot(pi/11)=%.12f  match=%s" %
              (res["sigma_analog_tie_x5_plus_x6"], res["cot_pi_11"],
               res["sigma_analog_matches_cot_pi_11"]))
    _dump("k5xcc.json", res)
    return True

# ---------------- exact Farey spot battery -----------------------------------

def _farey(Bmin, Bmax, tlo, thi):
    pts = set()
    for B in range(Bmin, Bmax + 1):
        for A in range(B + 1, int(thi * B) + 1):
            if math.gcd(A, B) == 1:
                tv = A / B
                if tlo < tv <= thi:
                    pts.add((A, B))
    return sorted(pts)

def _targeted(tlo, thi):
    tgt = []
    ccfile = os.path.join(OUT, "k5xcc.json")
    if os.path.exists(ccfile):
        with open(ccfile) as f: cc = json.load(f)
        for c in cc.get("cc_crossings", []):
            for s in (1, -1):
                tv = c["t"] + s * 1e-6
                if tlo < tv <= thi:
                    A = round(tv * 10**9); B = 10**9
                    g = math.gcd(A, B)
                    if A // g > B // g:
                        tgt.append((A // g, B // g))
    angfile = os.path.join(OUT, "k6ang.json")
    if os.path.exists(angfile):
        with open(angfile) as f: ang = json.load(f)
        for row in ang.get("collision_cot_lattice_k6", []):
            for s in (1, -1):
                tv = row["t_cot"] + s * 1e-6
                if tlo < tv <= thi:
                    A = round(tv * 10**9); B = 10**9
                    g = math.gcd(A, B)
                    if A // g > B // g:
                        tgt.append((A // g, B // g))
    return tgt

def _randpts(tlo, thi, n=40):
    rng = []
    seed = 20261219
    for _ in range(n):
        seed = (seed * 1103515245 + 12345) % (2**31)
        A = 3 + (seed % 4000)
        seed = (seed * 1103515245 + 12345) % (2**31)
        B = 1 + (seed % 60)
        if math.gcd(A, B) == 1 and tlo < A / B <= thi:
            rng.append((A, B))
    return rng

def mode_farey(Bmin=1, Bmax=12):
    tlo, thi = 1.0, 30.0
    far = _farey(Bmin, Bmax, tlo, thi)
    tgt = _targeted(tlo, thi) if Bmin == 1 else []
    rng = _randpts(tlo, thi) if Bmin == 1 else []
    allpts = sorted(set(far) | set(tgt) | set(rng))
    print("FAREY chunk B=%d..%d: %d farey + %d targeted + %d random = %d pts" %
          (Bmin, Bmax, len(far), len(tgt), len(rng), len(allpts)), flush=True)
    rows = []
    star_viol = 0; p3_viol = 0; p0_viol = 0; gap_viol = 0
    maxpos = 0; pairs2 = {}
    for (A, B) in allpts:
        W, D = WD_int(A, B)
        Hv = Hint(A, B)
        pos = sum(1 for i in range(K + 1) if 2 * abs(Hv[i]) < W)
        star = any(2 * abs(Hv[i]) == W for i in range(K + 1))
        p0 = (2 * abs(Hv[0]) > W)
        gapok = (D - W >= 0)
        if star: star_viol += 1
        if pos > 2: p3_viol += 1
        if not p0: p0_viol += 1
        if not gapok: gap_viol += 1
        maxpos = max(maxpos, pos)
        if pos == 2:
            pr = tuple(sorted(i for i in range(K + 1) if 2 * abs(Hv[i]) < W))
            key = ",".join(map(str, pr))
            pairs2[key] = pairs2.get(key, 0) + 1
        rows.append({"t": "%d/%d" % (A, B), "W": W, "D": D, "pos": pos,
                     "star": star, "p0": p0, "gap": D - W})
    res = {"Bmin": Bmin, "Bmax": Bmax, "n_points": len(allpts),
           "n_farey": len(far), "n_targeted": len(tgt), "n_random": len(rng),
           "star_violations": star_viol, "p3_violations": p3_viol,
           "p0_violations": p0_viol, "gap_violations": gap_viol,
           "maxpos": maxpos, "pos2_pairs": pairs2, "rows": rows}
    print("FAREY B=%d..%d: n=%d star_viol=%d p3_viol=%d p0_viol=%d gap_viol=%d maxpos=%d" %
          (Bmin, Bmax, len(allpts), star_viol, p3_viol, p0_viol, gap_viol, maxpos))
    if maxpos >= 2 or pairs2:
        print("  pos=2 pairs:", pairs2)
    _dump("k6farey-B%d-%d.json" % (Bmin, Bmax), res)
    return (star_viol == 0 and p3_viol == 0 and p0_viol == 0 and gap_viol == 0)

# ---------------- report ------------------------------------------------------

def _dump(name, obj):
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)

def mode_report():
    rep = {}
    for name in ("k6calibrate.json", "k6ang.json", "k6tie.json",
                 "k6sigcot.json", "k6map.json", "k5xcc.json"):
        p = os.path.join(OUT, name)
        if os.path.exists(p):
            with open(p) as f: rep[name[:-5]] = json.load(f)
    # merge farey chunks
    far_rows = []
    agg = {"n_points": 0, "n_farey": 0, "n_targeted": 0, "n_random": 0,
           "star_violations": 0, "p3_violations": 0, "p0_violations": 0,
           "gap_violations": 0, "maxpos": 0, "pos2_pairs": {}, "chunks": []}
    seen_t = set()
    for fn in sorted(os.listdir(OUT)):
        if fn.startswith("k6farey-B") and fn.endswith(".json"):
            with open(os.path.join(OUT, fn)) as f: ch = json.load(f)
            agg["chunks"].append(fn)
            for k in ("n_points", "n_farey", "n_targeted", "n_random",
                      "star_violations", "p3_violations", "p0_violations",
                      "gap_violations"):
                agg[k] += ch[k]
            agg["maxpos"] = max(agg["maxpos"], ch["maxpos"])
            for kk, vv in ch["pos2_pairs"].items():
                agg["pos2_pairs"][kk] = agg["pos2_pairs"].get(kk, 0) + vv
            for r in ch["rows"]:
                if r["t"] not in seen_t:
                    seen_t.add(r["t"]); far_rows.append(r)
    agg["n_points"] = len(seen_t)
    rep["k6farey"] = agg
    summ = {}
    if "k6calibrate" in rep:
        summ["calibrate_all_ok"] = rep["k6calibrate"]["all_ok"]
        summ["canonical_subsets"] = rep["k6calibrate"]["canonical_subsets"]
    if "k6ang" in rep:
        summ["ang_all_ok"] = rep["k6ang"]["all_ok"]
        summ["n_collisions_k6"] = len(rep["k6ang"]["collision_cot_lattice_k6"])
    if "k6tie" in rep: summ["tie_all_ok"] = rep["k6tie"]["all_ok"]
    if "k6sigcot" in rep: summ["sigcot_all_ok"] = rep["k6sigcot"]["all_ok"]
    if "k6map" in rep:
        m = rep["k6map"]
        summ["failure_boundaries_est"] = [
            r.get("boundary", r.get("near")) for r in m["transitions"]]
        summ["n_fail_intervals_est"] = \
            sum(1 for r in m["transitions"] if r.get("enter"))
        summ["fail_ftypes"] = m["fail_ftypes"]
        summ["first_fail_t"] = m["first_fail_t"]
        summ["t1_touch"] = (m["first_fail_t"] is not None
                            and m["first_fail_t"] < 1.01)
        summ["probes_large_t_all_nonfail"] = all(
            not p["fail"] for p in m["probes_large_t"])
        summ["gap_min_rel"] = m["gap_min_rel"]
    if "k6cc" in rep:
        summ["cc_n_crossings"] = rep["k6cc"]["n_crossings"]
        summ["cc_per_i"] = rep["k6cc"]["per_i"]
        summ["cc_tangency_candidates"] = len(rep["k6cc"]["tangency_candidates"])
        summ["g0_max_rel"] = rep["k6cc"]["g0_max_rel"]
        summ["p0_float_support"] = rep["k6cc"]["p0_float_support"]
        summ["sigma_analog_matches_cot_pi_11"] = rep["k6cc"].get("sigma_analog_matches_cot_pi_11")
    for k in ("n_points", "star_violations", "p3_violations",
              "p0_violations", "gap_violations", "maxpos", "pos2_pairs"):
        summ[k] = agg[k]
    rep["summary"] = summ
    _dump("k6prelim-report.json", rep)
    print(json.dumps(summ, indent=1))
    return True

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "report"
    if mode == "calibrate": ok = mode_calibrate()
    elif mode == "ang": ok = mode_ang()
    elif mode == "tie": ok = mode_tie()
    elif mode == "sigcot": ok = mode_sigcot()
    elif mode == "map": ok = mode_map()
    elif mode == "cc": ok = mode_cc()
    elif mode == "farey":
        Bmin = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        Bmax = int(sys.argv[3]) if len(sys.argv) > 3 else 12
        ok = mode_farey(Bmin, Bmax)
    elif mode == "report": ok = mode_report()
    else: raise SystemExit("unknown mode " + mode)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
