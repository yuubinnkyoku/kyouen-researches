#!/usr/bin/env python3
"""k10prelim.py — k=10 (m = p^10 u) prelim: T10a model, calibration, exact
collapse theorem, float failure map (C10), CC10 crossing census, exact Farey
spot battery.

Generalizes k9prelim.py (k9-prelim-1130z kit, K2663) to k=10.
- model: z_j = (t-i)^(20-j)(t+i)^j, rung r = 10-j, 42 points (Tka, K2649)
- exact integer side: Z[i] classes, mod-4 filter, calibration (Tka machine
  check extended from k<=9 to k=10)
- W/D via exact extreme-pair decomposition (NO C(34,5) enumeration):
  W = min over x-extreme pairs (i,j) of max(X_j-X_i, minyspan(band_ij)),
  D likewise in the 45-degree frame (u = x-y, v = x+y). Proof of
  equivalence: for the optimal subset S with x-extremes i,j,
  yspan(S) >= minyspan(band_ij) hence W >= RHS; conversely any 5-subset T of
  the band has xspan(T) <= X_j-X_i hence W <= RHS. Validated against full
  subset enumeration (float spots, exact integer spots, k=7 published anchor
  p=17 t=4 W=D=233,186,704 (K2658), k=8 published anchor p=29 t=5/2
  W=D=193,943,762,880 (K2660), and k=9 published anchor t=16/3
  W=D=2,493,425,324,926,650,616,128 (K2663 farey)).
- COLLAPSE (exact, universal over real t>1): point multiplicity >= 2 iff phi
  is a lattice value (hand lemma, k6collapse/k7collapse analog); exact integer
  enumeration over ALL lattice phi of the k=10 rung pairs gives the
  complete multiplicity census; W=D=0 iff max multiplicity >= 5 (5
  coincident points <=> zero spans in both frames; distinct points on a
  circle always give positive span). Exact verification in Q[t]/(minpoly)
  at each collapse value — quadratic AND quartic (k=10 is the first k with
  QUARTIC collapse values: cot(pi/5) and cot(pi/10), degree 4 over Q).
  PRE-REGISTERED prediction (Theorem CG, K2664; claim 1330z): the k=10
  collapse set is EXACTLY {cot(pi/5), sqrt3, 1+sqrt2, cot(pi/10)} — the
  census below is an independent test of that prediction.
- discovery-only float failure map (C10) and CC10 census; boundaries are
  NOT Sturm-certified here (k10bounds analog = follow-up task). CC
  methodology calibration: the same code at k=9 must reproduce the
  published CC9 (48 crossings, per-i 1:5 2:4 3:3 4:6 5:4 6:4 7:6 8:8 9:8,
  1 tangency candidate, K2663).
- exact Farey spot battery: (star) W != 2|H_i|, (P3) pos <= 2, (P0)
  2|H_0| > W, gap = D - W >= 0 — finite support, exact integers
- ANG lemma (exact polynomial identities) and TIE trigonometry identities
  extended to k=10 (k=7 and k=8 rerun as calibration)

Deterministic. Stdlib only. Modes (argv[1], optional argv[2:3] = Bmin Bmax):
  validate | calibrate | ang | tie | collapse | map | finescan | cc | farey [Bmin Bmax] | report
JSON fragments go to outputs/ (merged by `report`).
"""
import sys, os, json, math
from fractions import Fraction as Fr
from itertools import combinations

K = 10
DEG = 2 * K          # 20
NPTS = 4 * K + 2     # 42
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

def build_points(k=K):
    """PXp/PYp polynomial lists for the 4k+2 model points."""
    MP = build_model(k)
    deg = 2 * k
    npts = 4 * k + 2
    neg = lambda p: [-c for c in p]
    PX = [[0] * (deg + 1), [0] * (deg + 1)]
    PY = [MP['H0'], neg(MP['H0'])]
    for r in range(1, k + 1):
        xj = MP['x%d' % r]; Hj = MP['H%d' % r]
        for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            PX.append(xj if sx > 0 else neg(xj))
            PY.append(Hj if sy > 0 else neg(Hj))
    assert len(PX) == npts and len(PY) == npts
    return MP, PX, PY

MP, PXp, PYp = build_points(K)

# ---------------- exact extreme-pair W/D decomposition -----------------------
# Generic over numeric type (float or int). Exact for both: it enumerates
# x-extreme pairs and y-windows instead of 5-subsets, with a two-line
# exchange argument (see module docstring). Validated in mode `validate`.

def WD_core(X, Y):
    """(W, D, wpair, dpair) of the point set (X[i], Y[i]).
    W = min over 5-subsets of max(xspan, yspan)
    D = min over 5-subsets of max(uspan, vspan), u = x-y, v = x+y
    wpair/dpair = (i, j) x-extreme (resp. u-extreme) pair of a winner."""
    n = len(X)
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    def half(A, Bv):
        ia = sorted(range(n), key=lambda i: A[i])
        ib = sorted(range(n), key=lambda i: Bv[i])
        R = None; rp = None
        for a1 in range(n - 1):
            pa = ia[a1]
            for b1 in range(a1 + 1, n):
                pb = ia[b1]
                span = A[pb] - A[pa]
                if R is not None and span >= R:
                    break            # ia sorted: span non-decreasing in b1
                lo = A[pa]; hi = A[pb]
                band = [p for p in ib if lo <= A[p] <= hi]
                if len(band) < 5:
                    continue
                bb = None
                for w in range(len(band) - 4):
                    vv = Bv[band[w + 4]] - Bv[band[w]]
                    if bb is None or vv < bb:
                        bb = vv
                        if bb <= span:
                            break    # cand = max(span, bb) = span already
                cand = span if bb <= span else bb
                if R is None or cand < R:
                    R = cand; rp = (pa, pb)
        return R, rp
    W, wp = half(X, Y)
    D, dp = half(U, V)
    return W, D, wp, dp

def WD_full_subsets(X, Y):
    """Brute-force reference: full 5-subset enumeration."""
    n = len(X)
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    W = None; D = None
    for idx in combinations(range(n), 5):
        xs = max(X[i] for i in idx) - min(X[i] for i in idx)
        ys = max(Y[i] for i in idx) - min(Y[i] for i in idx)
        v = xs if xs > ys else ys
        if W is None or v < W: W = v
        us = max(U[i] for i in idx) - min(U[i] for i in idx)
        vs = max(V[i] for i in idx) - min(V[i] for i in idx)
        v = us if us > vs else vs
        if D is None or v < D: D = v
    return W, D

# ---------------- float / exact evaluators ------------------------------------

def pev(p, t):
    r = 0.0
    for c in reversed(p): r = r * t + c
    return r

def WD(t, k=K):
    if k == K:
        X = [pev(p, t) for p in PXp]
        Y = [pev(p, t) for p in PYp]
    else:
        _, PXk, PYk = build_points(k)
        X = [pev(p, t) for p in PXk]
        Y = [pev(p, t) for p in PYk]
    return WD_core(X, Y)

def Hvals_float(t, k=K):
    MPk = MP if k == K else build_model(k)
    return [pev(MPk['H%d' % r], t) for r in range(k + 1)]

def xvals_float(t, k=K):
    MPk = MP if k == K else build_model(k)
    return [pev(MPk['x%d' % r], t) for r in range(k + 1)]

def iev(p, A, B, deg=DEG):
    return sum(c * A**i * B**(deg - i) for i, c in enumerate(p))

def WD_int(A, B, k=K):
    """Exact integer W/D of the model at t = A/B (homogenized)."""
    if k == K:
        PX, PY, deg = PXp, PYp, DEG
    else:
        _, PX, PY = build_points(k); deg = 2 * k
    X = [iev(p, A, B, deg) for p in PX]
    Y = [iev(p, A, B, deg) for p in PY]
    return WD_core(X, Y)

def Hint(A, B, k=K):
    MPk = MP if k == K else build_model(k)
    deg = 2 * k
    return [iev(MPk['H%d' % r], A, B, deg) for r in range(k + 1)]

# ---------------- integer side (ground truth via Z[i] classes) ---------------

def cipow(z, n):
    x, y = 1, 0
    for _ in range(n):
        x, y = x * z[0] - y * z[1], x * z[1] + y * z[0]
    return (x, y)

def integer_points(A, B, u, k=K):
    """The k-class point set for m-label p^k u, p = A^2+B^2:
    all (Re, Im) of i^s (A+iB)^j (A-iB)^{2k-j} u, j = 0..2k, s = 0..3,
    filtered by Re == 0 mod 4 (k5core/k6prelim convention)."""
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
    """Exact W, D of an explicit point set over ALL C(n,5) subsets."""
    n = len(pts)
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    U = [X[i] - Y[i] for i in range(n)]
    V = [X[i] + Y[i] for i in range(n)]
    W = None; D = None
    for idx in combinations(range(n), 5):
        v = max(X[i] for i in idx) - min(X[i] for i in idx)
        v2 = max(Y[i] for i in idx) - min(Y[i] for i in idx)
        if v2 > v: v = v2
        if W is None or v < W: W = v
        v = max(U[i] for i in idx) - min(U[i] for i in idx)
        v2 = max(V[i] for i in idx) - min(V[i] for i in idx)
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

# ---------------- mode: validate (extreme-pair vs full enumeration) ----------

def mode_validate():
    res = {"float_spots": [], "int_spots": [], "k7_anchor": None,
           "k8_anchor": None, "k9_anchor": None, "full_counts": {},
           "all_ok": None}
    ok = True
    # (1) float spots: extreme-pair == full C(42,5) enumeration
    nf = math.comb(NPTS, 5)
    res["full_counts"]["k10_C_42_5"] = nf
    for t in (1.05, 1.3, 1.9, 2.7, 3.7, 8.2, 30.0):
        X = [pev(p, t) for p in PXp]; Y = [pev(p, t) for p in PYp]
        We, De, _, _ = WD_core(X, Y)
        Wf, Df = WD_full_subsets(X, Y)
        okc = abs(We - Wf) <= 1e-9 * max(1.0, abs(Wf)) and \
              abs(De - Df) <= 1e-9 * max(1.0, abs(Df))
        res["float_spots"].append({"t": t, "W_ep": We, "W_full": Wf,
                                   "D_ep": De, "D_full": Df, "ok": okc})
        ok = ok and okc
        print("validate float t=%g: W_ep=%.12g W_full=%.12g D_ep=%.12g D_full=%.12g ok=%s"
              % (t, We, Wf, De, Df, okc), flush=True)
    # (2) exact integer spots
    for (A, B) in ((3, 2), (7, 3), (23, 7)):
        X = [iev(p, A, B) for p in PXp]; Y = [iev(p, A, B) for p in PYp]
        We, De, _, _ = WD_core(X, Y)
        Wf, Df = WD_full_subsets(X, Y)
        okc = (We == Wf and De == Df)
        res["int_spots"].append({"t": "%d/%d" % (A, B), "W_ep": We, "W_full": Wf,
                                 "D_ep": De, "D_full": Df, "ok": okc})
        ok = ok and okc
        print("validate int t=%d/%d: W_ep=%d W_full=%d D_ep=%d D_full=%d ok=%s"
              % (A, B, We, Wf, De, Df, okc), flush=True)
    # (3) k=7 published anchor: p=17, t=4 -> W=D=233,186,704 (K2658, C7
    # interval 3 contains t=4, the p=17 calibration case, exact)
    _, PX7, PY7 = build_points(7)
    X = [iev(p, 4, 1, 14) for p in PX7]; Y = [iev(p, 4, 1, 14) for p in PY7]
    We, De, _, _ = WD_core(X, Y)
    Wf, Df = WD_full_subsets(X, Y)
    okc = (We == Wf == 233186704 and De == Df == 233186704)
    res["k7_anchor"] = {"t": "4", "W_ep": We, "W_full": Wf, "D_ep": De,
                        "D_full": Df, "published_W": 233186704,
                        "published_D": 233186704, "ok": okc}
    ok = ok and okc
    print("validate k7 anchor p=17 t=4: W=%d D=%d (published 233186704/233186704) ok=%s"
          % (We, De, okc), flush=True)
    # (4) k=8 published anchor: p=29, t=5/2 -> W=D=193,943,762,880 (K2660,
    # C8 interval 2 contains t=5/2, the p=29 calibration case, exact)
    _, PX8, PY8 = build_points(8)
    X = [iev(p, 5, 2, 16) for p in PX8]; Y = [iev(p, 5, 2, 16) for p in PY8]
    We, De, _, _ = WD_core(X, Y)
    Wf, Df = WD_full_subsets(X, Y)
    okc = (We == Wf == 193943762880 and De == Df == 193943762880)
    res["k8_anchor"] = {"t": "5/2", "W_ep": We, "W_full": Wf, "D_ep": De,
                        "D_full": Df, "published_W": 193943762880,
                        "published_D": 193943762880, "ok": okc}
    ok = ok and okc
    print("validate k8 anchor p=29 t=5/2: W=%d D=%d (published 193943762880/193943762880) ok=%s"
          % (We, De, okc), flush=True)
    # (4b) k=9 published anchor: t=16/3 -> W=D=2,493,425,324,926,650,616,128
    # (K2663 farey battery, exact rational failure inside C9 interval 3)
    _, PX9, PY9 = build_points(9)
    X = [iev(p, 16, 3, 18) for p in PX9]; Y = [iev(p, 16, 3, 18) for p in PY9]
    We, De, _, _ = WD_core(X, Y)
    Wf, Df = WD_full_subsets(X, Y)
    K9ANCH = 2493425324926650616128
    okc = (We == Wf == K9ANCH and De == Df == K9ANCH)
    res["k9_anchor"] = {"t": "16/3", "W_ep": We, "W_full": Wf, "D_ep": De,
                        "D_full": Df, "published_W": K9ANCH,
                        "published_D": K9ANCH, "ok": okc}
    ok = ok and okc
    print("validate k9 anchor t=16/3: W=%d D=%d (published %d/%d) ok=%s"
          % (We, De, K9ANCH, K9ANCH, okc), flush=True)
    # (5) rational-root selftests for _rational_roots_exact (complete
    # rational-root theorem; guards the k8prelim-era gaps disclosed in
    # K2661: root 0 when c0=0, non-integer roots p/q with q>1)
    rr_tests = [
        ([-1, 2], [Fr(1, 2)]),
        ([0, -1, 1], [Fr(0), Fr(1)]),
        (_ptrim(list(_cipow_poly(13)[0])), [Fr(0)]),      # Re((t+i)^13)
        (_ptrim(list(_cipow_poly(14)[0])), [Fr(-1), Fr(1)]),  # Re((t+i)^14)
    ]
    res["rr_selftests"] = []
    for poly, expect in rr_tests:
        got = _rational_roots_exact(poly)
        okc = (got == expect)
        res["rr_selftests"].append({"poly_lowcoeffs_head": poly[:6],
                                     "degree": len(poly) - 1,
                                     "expected": [str(x) for x in expect],
                                     "got": [str(x) for x in got],
                                     "ok": okc})
        ok = ok and okc
        print("validate rr selftest deg=%d: got=%s expected=%s ok=%s"
              % (len(poly) - 1, [str(x) for x in got],
                 [str(x) for x in expect], okc), flush=True)
    res["all_ok"] = ok
    print("VALIDATE", "OK" if ok else "FAIL")
    _dump("k10validate.json", res)
    return ok

# ---------------- mode: calibrate (T7a) --------------------------------------

def mode_calibrate():
    res = {"cases": [], "all_ok": None}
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
            Wi, Di = brute_int_full(pts)              # full C(42,5), int layout
            We, De, _, _ = WD_core([q[0] for q in pts], [q[1] for q in pts])
            Wm, Dm, _, _ = WD_int(A, B)              # extreme-pair, model layout
            row["W_int"] = Wi; row["D_int"] = Di
            row["W_ep_int"] = We; row["D_ep_int"] = De
            row["W_mod"] = Wm; row["D_mod"] = Dm
            row["brute_match"] = (Wi == We == Wm and Di == De == Dm)
            match = match and row["brute_match"]
            print("p=%d u=%d A=%d B=%d: npts=%d set_match=%s W_int=%d==W_ep=%d==W_mod=%d D_int=%d==D_ep=%d==D_mod=%d brute_match=%s" % (
                p, u, A, B, npts, row["set_match"], Wi, We, Wm, Di, De, Dm,
                row["brute_match"]), flush=True)
        else:
            print("p=%d u=%d A=%d B=%d: npts=%d set_match=%s" % (
                p, u, A, B, npts, match), flush=True)
        res["cases"].append(row)
        if match: ok += 1
        else: bad += 1
    res["all_ok"] = (bad == 0)
    print("CALIBRATE", "OK" if bad == 0 else "FAIL", "(%d ok / %d bad)" % (ok, bad))
    _dump("k10calibrate.json", res)
    return res["all_ok"]

# ---------------- mode: ang (equidistance, circle, collision lattice) --------

def mode_ang():
    res = {"equidistance": [], "on_circle": [], "unit_circle_spot": [],
           "collision_cot_lattice_k10": [], "all_ok": None}
    ok = True
    for j in range(K):
        zj = zpoly(j); zj1 = zpoly(j + 1)
        lhs = _cmul(zj1, TMI); rhs = _cmul(zj, TPI)
        okc = (lhs[0] == rhs[0] and lhs[1] == rhs[1])
        res["equidistance"].append({"j": j, "ok": okc})
        ok = ok and okc
    circ = _tsq_pow(2 * K)
    for r in range(K + 1):
        s = padd(pmul(MP['x%d' % r], MP['x%d' % r]),
                 pmul(MP['H%d' % r], MP['H%d' % r]))
        okc = (s == circ)
        res["on_circle"].append({"r": r, "ok": okc})
        ok = ok and okc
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
    # collision cot-lattice for k=7: rung-pair direction collisions.
    # 4-combo sets of rungs a<b coincide iff 2(a+b)phi == pi*m or
    # 2(b-a)phi == pi*m (theta_a = +-theta_b mod pi), phi in (0, pi/4).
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
        res["collision_cot_lattice_k10"].append({
            "phi_over_pi": "%d/%d" % (phi.numerator, phi.denominator),
            "t_cot": 1.0 / math.tan(ph), "s": s, "pairs": pairs})
    print("ANG collisions: %d (phi,s) rows" % len(res["collision_cot_lattice_k10"]))
    for row in res["collision_cot_lattice_k10"]:
        print("  phi=%s*pi  t=%.9f  s=%d  pairs=%s" % (
            row["phi_over_pi"], row["t_cot"], row["s"], row["pairs"]))
    res["all_ok"] = ok
    print("ANG", "OK" if ok else "FAIL")
    _dump("k10ang.json", res)
    return ok

# ---------------- mode: tie (exact trigonometric identities) -----------------

def mode_tie():
    res = {"identities": [], "all_ok": None}
    ok = True
    for k in (7, 8, K):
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
    print("TIE identities: %d/%d ok (k=7 rerun calibration + k=10)" % (n_ok, n_tot))
    # k=7 published reproductions (K2658): x6+x7 == -2t Im((t+i)^13) and
    # x5+x7 == -2(t^2-1) Im((t+i)^12)
    R7 = {}
    for j in range(8):
        re, im = zpoly(j, 7)
        R7['H%d' % (7 - j)] = re; R7['x%d' % (7 - j)] = im
    s13 = _cipow_poly(13); s12 = _cipow_poly(12)
    res["k7_x6_plus_x7_is_-2t_Im_tpi_13"] = _eqz(
        padd(R7['x6'], R7['x7']), pmul([0, -2], s13[1]))
    res["k7_x5_plus_x7_is_-2tm1_Im_tpi_12"] = _eqz(
        padd(R7['x5'], R7['x7']),
        pmul(pmul([-1, 0, 1], [-2]), s12[1]))
    ok = ok and res["k7_x6_plus_x7_is_-2t_Im_tpi_13"] \
         and res["k7_x5_plus_x7_is_-2tm1_Im_tpi_12"]
    print("k7 x6+x7 == -2t Im((t+i)^13):", res["k7_x6_plus_x7_is_-2t_Im_tpi_13"])
    print("k7 x5+x7 == -2(t^2-1) Im((t+i)^12):",
          res["k7_x5_plus_x7_is_-2tm1_Im_tpi_12"])
    # k=10 exchange-relevant identities: filled from the C10 map discovery
    # (exchcot machine-rechecks the TIE factorization of every discovered
    # exchange; the elementary-factor inventory below is data, not assertion)
    inv = []
    for a in range(1, K + 1):
        for b in range(1, a):
            if a - b <= 2:   # Re/Im((t+i)^(a-b)) low-degree elementary
                inv.append({"a": a, "b": b, "a_minus_b": a - b,
                            "elem_factor": "Re/Im((t+i)^%d)" % (a - b)})
    res["k10_near_elementary_pairs"] = inv
    res["all_ok"] = ok
    print("TIE", "OK" if ok else "FAIL")
    _dump("k10tie.json", res)
    return ok

# ---------------- mode: collapse (exact multiplicity census) ------------------

def _lattice_phis(k):
    """All reduced phi/pi fractions m/(2s) < 1/4 arising from rung-pair
    collisions (s = a+b or b-a, rungs 0..k)."""
    phis = set()
    for a in range(0, k + 1):
        for b in range(a + 1, k + 1):
            for s in (a + b, b - a):
                if s == 0: continue
                m = 1
                while Fr(m, 2 * s) < Fr(1, 4):
                    phis.add(Fr(m, 2 * s))
                    m += 1
    return sorted(phis)

def _multiplicity_at_lattice(phi, k):
    """Exact point multiplicity census at phi = num/den * pi.
    All 4k+2 model points lie on the circle R(sin th, cos th), th = 2r phi
    per rung r with 4 sign combos (rung 0: th in {0, pi}). Two points
    coincide iff their angles are equal mod 2pi. In units of pi/den all
    angles are integers, so the census is exact integer arithmetic."""
    num = phi.numerator; den = phi.denominator
    mod = 2 * den
    cnt = {}
    def add(ang, r):
        a = ang % mod
        cnt.setdefault(a, []).append(r)
    add(0, 0); add(den, 0)          # rung 0: (0,+-R)
    for r in range(1, k + 1):
        th = 2 * r * num
        for ang in (th, -th, den + th, den - th):
            add(ang, r)
    total = sum(len(v) for v in cnt.values())
    assert total == 4 * k + 2
    classes = {a: sorted(set(v)) for a, v in cnt.items()}
    mult = {a: len(v) for a, v in cnt.items()}
    return mult, classes

def _collapse_minpoly(phi):
    """Minimal polynomial (integer coeffs, low->high) of cot(phi*pi) for the
    collapse-relevant lattice values (phi < 1/4, t > 1). k=10 is the first k
    whose NEW collapse values are QUARTIC: cot(pi/5) (5t^4-10t^2+1) and
    cot(pi/10) (t^4-10t^2+5), both degree 4 over Q (5+2sqrt5 is not a
    square in Q(sqrt5): (a+b*sqrt5)^2 = 5+2sqrt5 has no rational solution)."""
    f = (phi.numerator, phi.denominator)
    return {
        (1, 6): [-3, 0, 1],          # t^2 - 3        (sqrt 3)
        (1, 8): [-1, -2, 1],         # t^2 - 2t - 1   (1 + sqrt 2)
        (1, 12): [1, -4, 1],         # t^2 - 4t + 1   (2 + sqrt 3)
        (1, 5): [1, 0, -10, 0, 5],   # 5t^4 - 10t^2 + 1  (cot pi/5, quartic)
        (1, 10): [5, 0, -10, 0, 1],  # t^4 - 10t^2 + 5  (cot pi/10, quartic)
    }.get(f)

def _minpoly_str(M):
    def _pstr(c, i):
        if i == 0: return str(c)
        s = "t"
        if i > 1: s = "t^%d" % i
        if c == 1: return s
        if c == -1: return "-" + s
        return "%d%s" % (c, s)
    parts = [_pstr(c, i) for i, c in enumerate(M) if c != 0]
    s = parts[-1]
    for p in reversed(parts[:-1]):
        s += (" - " + p[1:]) if p.startswith("-") else (" + " + p)
    return s

def _exact_collapse_check(phi, k=K):
    """Exact multiplicity census of the model points at t = cot(phi*pi),
    computed in the number field Q[t]/(M) where M is the minimal polynomial
    of cot(phi*pi): every model coordinate polynomial is reduced mod M
    (Fraction arithmetic, NO floats). Covers the quadratic collapse values
    AND the quartic ones (cot(pi/5), cot(pi/10)) that appear first at k=10."""
    M = _collapse_minpoly(phi)
    if M is None: return None
    lc = M[-1]
    Mm = [Fr(c, lc) for c in M]      # monic modulus
    degM = len(Mm) - 1
    def pmod(p):
        p = [Fr(c) for c in p]
        while p and p[-1] == 0: p.pop()
        while len(p) - 1 >= degM and p:
            sh = len(p) - 1 - degM
            c = p[-1]
            for i in range(degM):
                p[sh + i] -= c * Mm[i]
            p.pop()
            while p and p[-1] == 0: p.pop()
        return tuple(p)
    def pnegr(u): return tuple(-c for c in u)
    pts = []
    for j in range(k + 1):
        r = k - j
        re, im = zpoly(j, k)
        H = pmod(re); x = pmod(im)
        if r == 0:
            pts.append(((), H)); pts.append(((), pnegr(H)))
        else:
            for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                pts.append((x if sx > 0 else pnegr(x),
                            H if sy > 0 else pnegr(H)))
    assert len(pts) == 4 * k + 2
    from collections import Counter
    cc = Counter(pts)
    mx = max(cc.values())
    top = {str(pp): v for pp, v in cc.items() if v == mx}
    tv = {(1, 6): "sqrt(3)", (1, 8): "1+sqrt(2)", (1, 12): "2+sqrt(3)",
          (1, 5): "cot(pi/5)", (1, 10): "cot(pi/10)"}[
              (phi.numerator, phi.denominator)]
    fld = {(1, 6): "Q(sqrt(3))", (1, 8): "Q(sqrt(2))",
           (1, 12): "Q(sqrt(3))", (1, 5): "quartic Q(cot(pi/5))",
           (1, 10): "quartic Q(cot(pi/10))"}[
               (phi.numerator, phi.denominator)]
    return {"t": "cot(%d pi / %d)" % (phi.numerator, phi.denominator),
            "field": fld, "t_value": tv,
            "minpoly": _minpoly_str(M), "minpoly_degree": degM,
            "n_points": 4 * k + 2, "n_distinct": len(cc), "max_mult": mx,
            "max_classes": top, "W_D_zero": mx >= 5,
            "W": 0 if mx >= 5 else None, "D": 0 if mx >= 5 else None}

def mode_collapse():
    res = {"lattice": [], "mult5": [], "mult5_phis": [],
           "t1_boundary": None, "all_ok": None}
    ok = True
    phis = _lattice_phis(K)
    for phi in phis:
        mult, classes = _multiplicity_at_lattice(phi, K)
        mx = max(mult.values())
        row = {"phi_over_pi": "%d/%d" % (phi.numerator, phi.denominator),
               "t_cot": 1.0 / math.tan(float(phi) * math.pi),
               "max_mult": mx, "n_distinct": len(mult),
               "max_classes": sorted(
                   "%d:%s" % (a, ",".join(map(str, classes[a])))
                   for a in mult if mult[a] == mx)}
        res["lattice"].append(row)
        if mx >= 5:
            ex = _exact_collapse_check(phi)
            row["exact"] = ex
            res["mult5"].append(row)
            res["mult5_phis"].append(row["phi_over_pi"])
            ok = ok and (ex is not None and ex["W_D_zero"])
    print("COLLAPSE lattice census (k=10): %d phi values, mult>=5 at: %s"
          % (len(phis), res["mult5_phis"]))
    for row in res["lattice"]:
        if row["max_mult"] >= 4:
            print("  phi=%s*pi t~%.9f max_mult=%d classes=%s"
                  % (row["phi_over_pi"], row["t_cot"], row["max_mult"],
                     row["max_classes"]))
    for row in res["mult5"]:
        ex = row["exact"]
        print("  mult>=5 EXACT: phi=%s*pi t=%s field=%s distinct=%d "
              "max_mult=%d W=D=0:%s"
              % (row["phi_over_pi"], ex["t_value"], ex["field"],
                 ex["n_distinct"], ex["max_mult"], ex["W_D_zero"]))
    # exact rational isolation spots around each collapse point (finite
    # support; the isolated-vs-inside-interval reading is done at report
    # stage against the C10 map). Spots cover all four predicted collapse
    # values: cot(pi/5)~1.376, sqrt3~1.732, 1+sqrt2~2.414, cot(pi/10)~3.078.
    iso = []
    for row in res["mult5"]:
        t0 = row["t_cot"]
        spots = set()
        for (A, B) in ((26, 15), (173, 100), (97, 56), (69, 40), (7, 4),
                       (13, 8), (12, 5), (41, 17), (70, 29), (99, 41),
                       (29, 12), (17, 7), (11, 8), (47, 34), (69, 50),
                       (29, 21), (40, 13), (43, 14), (37, 12), (77, 25)):
            if abs(A / B - t0) < 0.06:
                spots.add((A, B))
        for (A, B) in sorted(spots):
            W, D, _, _ = WD_int(A, B)
            iso.append({"phi": row["phi_over_pi"], "t": "%d/%d" % (A, B),
                        "W": W, "D": D, "gap": D - W,
                        "gap_pos": D - W > 0})
    res["collapse_isolation_exact_spots"] = iso
    for r in iso:
        print("  isolation spot (phi=%s) t=%s gap=%d (>0: %s)"
              % (r["phi"], r["t"], r["gap"], r["gap_pos"]))
    # PRE-REGISTERED CG prediction check (Theorem CG, K2664; claim 1330z):
    # predicted k=10 collapse set = {cot(pi/5), sqrt3, 1+sqrt2, cot(pi/10)};
    # class-0 (axial (0,+-R)) rung structure per the CG class formula
    # 1+2*floor(k/D); first-appearance points (pi/5, pi/10) must have max
    # mult EXACTLY 5 attained ONLY at class 0 (CG Corollary C).
    cg_pred = {
        "1/5":  {"t": "cot(pi/5)",  "class0_rungs": [0, 5, 10],  "class0_mult": 5, "first_appearance": True},
        "1/6":  {"t": "sqrt(3)",    "class0_rungs": [0, 3, 6, 9], "class0_mult": 7, "first_appearance": False},
        "1/8":  {"t": "1+sqrt(2)",  "class0_rungs": [0, 4, 8],  "class0_mult": 5, "first_appearance": False},
        "1/10": {"t": "cot(pi/10)", "class0_rungs": [0, 5, 10], "class0_mult": 5, "first_appearance": True},
    }
    cg_rows = []
    cg_ok = (sorted(res["mult5_phis"]) == sorted(cg_pred))
    for phi_s, pred in cg_pred.items():
        row = next((r for r in res["mult5"]
                    if r["phi_over_pi"] == phi_s), None)
        entry = {"phi": phi_s, "predicted": pred,
                 "census_max_mult": None if row is None else row["max_mult"],
                 "census_classes": None if row is None else row["max_classes"],
                 "class0_ok": None, "first_appearance_ok": None}
        if row is not None:
            cls0 = next((c for c in row["max_classes"]
                         if c.startswith("0:")), None)
            if cls0 is not None:
                rungs = sorted(int(s) for s in cls0[2:].split(","))
                entry["class0_ok"] = (rungs == pred["class0_rungs"])
            if pred["first_appearance"]:
                entry["first_appearance_ok"] = (
                    row["max_mult"] == 5
                    and [c for c in row["max_classes"] if c.startswith("0:")]
                    == ["0:" + ",".join(map(str, pred["class0_rungs"]))])
            else:
                entry["first_appearance_ok"] = True
        cg_ok = cg_ok and entry["class0_ok"] is not False \
                and entry["first_appearance_ok"] is not False
        cg_rows.append(entry)
    res["cg_prediction_check"] = {
        "prediction": cg_pred, "rows": cg_rows,
        "set_match": (sorted(res["mult5_phis"]) == sorted(cg_pred)),
        "all_ok": cg_ok}
    print("CG prediction check: set_match=%s all_ok=%s"
          % (res["cg_prediction_check"]["set_match"], cg_ok))
    for e in cg_rows:
        print("  phi=%s pred_mult=%s census_mult=%s class0_ok=%s first_ok=%s"
              % (e["phi"], e["predicted"]["class0_mult"],
                 e["census_max_mult"], e["class0_ok"],
                 e["first_appearance_ok"]))
    # t=1 boundary structure (phi = pi/4, outside the open domain)
    mult1, classes1 = _multiplicity_at_lattice(Fr(1, 4), K)
    mx1 = max(mult1.values())
    res["t1_boundary"] = {"phi_over_pi": "1/4", "max_mult": mx1,
                          "n_distinct": len(mult1),
                          "max_classes": sorted(
                              "%d:%s" % (a, ",".join(map(str, classes1[a])))
                              for a in mult1 if mult1[a] == mx1)}
    print("t=1 boundary: max_mult=%d classes=%s"
          % (mx1, res["t1_boundary"]["max_classes"]))
    # hand-lemma support: off-lattice phi -> all 34 points distinct (float)
    for t in (1.33, 2.11, 4.4):
        md = set()
        for i in range(NPTS):
            md.add((pev(PXp[i], t), pev(PYp[i], t)))
        okc = len(md) == NPTS
        res.setdefault("offlattice_distinct_spot", []).append(
            {"t": t, "distinct": len(md), "ok": okc})
        ok = ok and okc
    res["all_ok"] = ok
    print("COLLAPSE", "OK" if ok else "FAIL")
    _dump("k10collapse.json", res)
    return ok

# ---------------- grid specs (float discovery) --------------------------------

def build_grid():
    grid = []
    t = 1.005
    while t <= 4.0:
        grid.append(round(t, 6)); t += 0.005
    t = 4.02
    while t <= 10.0:
        grid.append(round(t, 6)); t += 0.02
    t = 10.2
    while t <= 30.0:
        grid.append(round(t, 6)); t += 0.2
    return grid

def build_grid_fine():
    grid = []
    t = 1.0005
    while t <= 4.0:
        grid.append(round(t, 7)); t += 0.001
    t = 4.001
    while t <= 10.0:
        grid.append(round(t, 7)); t += 0.005
    t = 10.01
    while t <= 30.0:
        grid.append(round(t, 7)); t += 0.1
    return grid

# ---------------- mode: map (float failure map, discovery only) ---------------

def mode_map():
    grid = build_grid()
    rows = []
    prev = None
    trans = []
    for t in grid:
        W, D, _, _ = WD(t)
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
        rows.append({"t": t, "W": W, "D": D, "fail": f, "ftype": ftype})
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
    # winner-value exchanges inside failure intervals: bisect |xa|-|xb| = 0
    exch = []
    for i in range(len(rows) - 1):
        r0, r1 = rows[i], rows[i + 1]
        if r0["fail"] and r1["fail"] and r0["ftype"] != r1["ftype"] \
           and r0["ftype"] and r1["ftype"] \
           and r0["ftype"][0] == "2" and r1["ftype"][0] == "2":
            a = int(r0["ftype"][2:]); b = int(r1["ftype"][2:])
            lo, hi = r0["t"], r1["t"]
            def g(t):
                xv = xvals_float(t)
                return abs(xv[a]) - abs(xv[b])
            ga, gb = g(lo), g(hi)
            if ga * gb < 0:
                for _ in range(60):
                    m = 0.5 * (lo + hi)
                    if (g(m) > 0) == (ga > 0): lo = m
                    else: hi = m
                exch.append({"between": [r0["ftype"], r1["ftype"]],
                             "t": 0.5 * (lo + hi), "width": hi - lo})
    res = {"n_grid": len(grid), "transitions": refined, "exchanges": exch,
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
    for e in exch:
        print("  exchange %s at t~%.12f (width %.2e)" %
              (e["between"], e["t"], e["width"]))
    for p in probes:
        print("  probe t=%g W=%.6g D=%.6g fail=%s" %
              (p["t"], p["W"], p["D"], p["fail"]))
    print("  failure value types seen:", res["fail_ftypes"])
    print("  first fail t:", res["first_fail_t"])
    _dump("k10map.json", res)
    return True

# ---------------- mode: finescan (fine-grid failure interval check) -----------

def mode_finescan():
    """Supplementary fine-grid failure scan (added at k=8, kept at k=10):
    verifies the coarse map grid (step 0.005) missed no narrow failure
    interval. Grid: (1, 6] step 0.0002, (6, 12] step 0.001, (12, 30] step
    0.005. Every transition bisected to width < 1e-12."""
    grid = []
    t = 1.0001
    while t <= 6.0:
        grid.append(round(t, 6)); t += 0.0002
    t = 6.0005
    while t <= 12.0:
        grid.append(round(t, 6)); t += 0.001
    t = 12.0025
    while t <= 30.0:
        grid.append(round(t, 6)); t += 0.005
    rows = []
    trans = []
    prev = None
    for t in grid:
        W, D, _, _ = WD(t)
        f = abs(W - D) <= 1e-9 * max(1.0, abs(W))
        rows.append({"t": t, "fail": f})
        if prev is not None and prev["fail"] != f:
            trans.append({"lo": prev["t"], "hi": t, "enter": f})
        prev = rows[-1]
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
    ints = []
    cur = None
    for r in refined:
        b = r.get("boundary")
        if b is None: continue
        if r.get("enter"): cur = b
        elif cur is not None: ints.append((cur, b)); cur = None
    res = {"n_grid": len(grid), "n_fail_pts": sum(r["fail"] for r in rows),
           "n_transitions": len(trans), "transitions": refined,
           "intervals": ints, "n_intervals": len(ints),
           "grid_steps": "(1,6] 2e-4 / (6,12] 1e-3 / (12,30] 5e-3"}
    print("FINESCAN: grid %d pts, fail %d, transitions %d, intervals %d"
          % (len(grid), res["n_fail_pts"], len(trans), len(ints)))
    for (lo, hi) in ints:
        print("  interval (%.9f, %.9f) width %.6f" % (lo, hi, hi - lo))
    _dump("k10finescan.json", res)
    return True

# ---------------- mode: cc (crossing census, k=6 calibration) -----------------

def _cc_one(k):
    grid = build_grid_fine()
    data = []
    for t in grid:
        W, D, _, _ = WD(t, k)
        Hv = Hvals_float(t, k)
        data.append((t, W, Hv))
    cands = []
    tang = []
    for i in range(1, k + 1):
        g = [(t, W - 2 * abs(Hv[i])) for (t, W, Hv) in data]
        for j in range(len(g) - 1):
            if (g[j][1] > 0) != (g[j + 1][1] > 0) and g[j][1] != 0:
                a, b = g[j][0], g[j + 1][0]
                ga, gb = g[j][1], g[j + 1][1]
                for _ in range(45):
                    m = 0.5 * (a + b)
                    Wm, _, _, _ = WD(m, k); Hm = Hvals_float(m, k)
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
    g0max_rel = max((W - 2 * abs(Hv[0])) / max(1.0, W) for (t, W, Hv) in data)
    cands.sort(key=lambda r: r["t"])
    return {"n_grid": len(grid), "cc_crossings": cands,
            "n_crossings": len(cands),
            "per_i": {str(i): sum(1 for c in cands if c["i"] == i)
                      for i in range(1, k + 1)},
            "tangency_candidates": tang, "g0_max_rel": g0max_rel,
            "p0_float_support": (g0max_rel < 0.0)}

def mode_cc():
    res = {"k10": _cc_one(K), "k9_calibration": None, "all_ok": None}
    ok = True
    # k=9 methodology calibration: must reproduce published CC9 (K2663)
    c9 = _cc_one(9)
    res["k9_calibration"] = c9
    okc = (c9["n_crossings"] == 48 and len(c9["tangency_candidates"]) == 1
           and c9["per_i"] == {"1": 5, "2": 4, "3": 3, "4": 6, "5": 4,
                               "6": 4, "7": 6, "8": 8, "9": 8})
    res["k9_calibration_reproduces_CC9"] = okc
    ok = ok and okc
    print("CC9 calibration: %d crossings (expect 48), per-i %s (expect "
          "{1:5,2:4,3:3,4:6,5:4,6:4,7:6,8:8,9:8}), tangency %d (expect 1) -> %s"
          % (c9["n_crossings"], c9["per_i"], len(c9["tangency_candidates"]),
             "OK" if okc else "FAIL"))
    print("CC10: %d crossings; per-i: %s; tangency cands: %d"
          % (res["k10"]["n_crossings"], res["k10"]["per_i"],
             len(res["k10"]["tangency_candidates"])))
    for c in res["k10"]["cc_crossings"]:
        print("  CC i=%d t~%.9f width=%.2e %s"
              % (c["i"], c["t"], c["width"], c["sign_lo"]))
    for c in res["k10"]["tangency_candidates"][:30]:
        print("  TANG i=%d t~%.6f g=%.3e" % (c["i"], c["t"], c["g_rel"]))
    print("  g0 max rel (W-2|H0|)/W = %.6g — P0 float support: %s"
          % (res["k10"]["g0_max_rel"], res["k10"]["p0_float_support"]))
    res["all_ok"] = ok
    print("CC", "OK" if ok else "FAIL")
    _dump("k10cc.json", res)
    return ok

# ---------------- mode: farey (exact spot battery) ---------------------------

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
    ccfile = os.path.join(OUT, "k10cc.json")
    if os.path.exists(ccfile):
        with open(ccfile) as f: cc = json.load(f)
        for c in cc.get("k10", {}).get("cc_crossings", []):
            for s in (1, -1):
                tv = c["t"] + s * 1e-6
                if tlo < tv <= thi:
                    A = round(tv * 10**9); B = 10**9
                    g = math.gcd(A, B)
                    if A // g > B // g:
                        tgt.append((A // g, B // g))
    angfile = os.path.join(OUT, "k10ang.json")
    if os.path.exists(angfile):
        with open(angfile) as f: ang = json.load(f)
        for row in ang.get("collision_cot_lattice_k10", []):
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
    print("FAREY chunk B=%d..%d: %d farey + %d targeted + %d random = %d pts"
          % (Bmin, Bmax, len(far), len(tgt), len(rng), len(allpts)), flush=True)
    rows = []
    star_viol = 0; p3_viol = 0; p0_viol = 0; gap_viol = 0
    maxpos = 0; pairs2 = {}
    for (A, B) in allpts:
        W, D, _, _ = WD_int(A, B)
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
    print("FAREY B=%d..%d: n=%d star_viol=%d p3_viol=%d p0_viol=%d gap_viol=%d maxpos=%d"
          % (Bmin, Bmax, len(allpts), star_viol, p3_viol, p0_viol, gap_viol, maxpos))
    if maxpos >= 2 or pairs2:
        print("  pos=2 pairs:", pairs2)
    _dump("k10farey-B%d-%d.json" % (Bmin, Bmax), res)
    return (star_viol == 0 and p3_viol == 0 and p0_viol == 0 and gap_viol == 0)

# ---------------- mode: exchcot (exact exchange identification) ----------------

def _ptrim(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p

def _sturm_chain(p):
    """Sturm chain of poly p (coeffs low->high, int or Fraction)."""
    p = _ptrim(p)
    def deriv(q):
        d = [Fr(i * c) for i, c in enumerate(q)][1:]
        return d if d else [Fr(0)]
    def rem(u, v):
        u = [Fr(c) for c in u]; v = [Fr(c) for c in _ptrim(v)]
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

def _rational_roots_exact(p):
    """ALL rational roots of integer poly p (rational-root theorem,
    complete: p/q with p | c0, q | lc, reduced, plus root 0 when c0 = 0).
    Corrects two gaps of the k8prelim-era _rational_roots_none (which
    missed root 0 when c0 = 0 and non-integer roots p/q with q > 1);
    ported from the published k8bounds._rational_roots_exact (K2661)."""
    p = _ptrim(list(p))
    if not p or not any(p):
        return None
    lc = abs(p[-1]); c0 = p[0]
    if lc == 0:
        return None
    def _divs(n):
        out = set()
        n = abs(n)
        for d in range(1, int(n ** 0.5) + 1):
            if n % d == 0:
                out.add(d); out.add(n // d)
        return out
    def _ev(x):
        r = Fr(0)
        for c in reversed(p): r = r * x + c
        return r
    roots = []
    if c0 == 0:
        roots.append(Fr(0))
        idx0 = 0
        while idx0 < len(p) and p[idx0] == 0:
            idx0 += 1
        rest = _ptrim(p[idx0:])
        if rest and any(rest):
            sub = _rational_roots_exact(rest)
            if sub:
                roots.extend(sub)
        return sorted(set(roots))
    for num in _divs(c0):
        for den in _divs(lc):
            for s in (1, -1):
                cand = Fr(s * num, den)
                if _ev(cand) == 0:
                    roots.append(cand)
    return sorted(set(roots))

def mode_exchcot():
    """Exact identification of the failure-value exchange points:
    each is the unique root in its bracket of one TIE factor
    (x_a - x_b or x_a + x_b), Sturm-certified; no rational root inside
    the bracket (roots outside the bracket, e.g. rational roots of the
    elementary factor, are
    recorded but do not affect uniqueness); equals cot(m*pi/n) by the
    cot lemma (K2656/K2657, k-agnostic)."""
    mapfile = os.path.join(OUT, "k10map.json")
    with open(mapfile) as f: mp = json.load(f)
    res = {"exchanges": [], "all_ok": None}
    ok = True
    for e in mp["exchanges"]:
        ra = int(e["between"][0][2:]); rb = int(e["between"][1][2:])
        a, b = max(ra, rb), min(ra, rb)
        Fsum = padd(MP['x%d' % a], MP['x%d' % b])
        Fdif = padd(MP['x%d' % a], pneg(MP['x%d' % b]))
        t0 = e["t"]
        lo = Fr(round((t0 - 1e-6) * 10**9), 10**9)
        hi = Fr(round((t0 + 1e-6) * 10**9), 10**9)
        cs = sturm_count(Fsum, lo, hi)
        cd = sturm_count(Fdif, lo, hi)
        # the vanishing factor and the cot identification
        mid = Fr(round(t0 * 10**12), 10**12)
        def pev_frac(p, x):
            v = Fr(0)
            for c in reversed(p): v = v * x + c
            return v
        vs = pev_frac(Fsum, mid); vd = pev_frac(Fdif, mid)
        factor = "sum" if abs(vs) < abs(vd) else "dif"
        # TIE factorization of the vanishing factor (machine re-check)
        sab = _cipow_poly(a + b); smb = _cipow_poly(a - b)
        fac = _tsq_pow(K - a)
        exp_sum = [c * -2 for c in pmul(pmul(fac, sab[1]), smb[0])]
        exp_dif = [c * -2 for c in pmul(pmul(fac, sab[0]), smb[1])]
        tie_ok = (_eqz(Fsum, exp_sum) and _eqz(Fdif, exp_dif))
        # cot value from the map/lattice cross-id (report stage recomputes);
        # here: identify n and m from the factor: sum -> Im((t+i)^(a+b)) or
        # Re part; the vanishing elementary factor is Im/Re((t+i)^s), s=a+b
        # (Re((t+i)^(a-b)) and (t^2+1)^(K-a) have no roots > 1 here except
        # t=1 for a-b=2? Re((t+i)^2)=t^2-1 -> t=1 boundary; disclosed).
        rr = None
        if factor == "sum":
            # x_a + x_b = -2 (t^2+1)^(K-a) Im((t+i)^(a+b)) Re((t+i)^(a-b))
            elem = sab[1]; kind = "Im"; s = a + b
        else:
            elem = sab[0]; kind = "Re"; s = a + b
        # roots of Im((t+i)^s): cot(m pi / s)  (s odd -> m=1..)
        # roots of Re((t+i)^s): cot((2m+1) pi / (2s))
        cands = []
        if kind == "Im":
            for m in range(1, s):
                th = math.pi * m / s
                if 0 < th < math.pi / 4: cands.append((m, s, 1, math.tan(th)))
        else:
            for m in range(0, s):
                th = math.pi * (2 * m + 1) / (2 * s)
                if 0 < th < math.pi / 4: cands.append((m, s, 2, math.tan(th)))
        best = min(cands, key=lambda c: abs(1 / c[3] - t0))
        cotv = 1 / best[3]
        # Sturm on the elementary factor in the bracket as well
        ce = sturm_count(elem, lo, hi)
        rr = _rational_roots_exact(elem)
        rr_in = [r for r in rr if lo < r < hi]
        row = {"between": e["between"], "t_float": t0,
               "bracket": ["%.12f" % float(lo), "%.12f" % float(hi)],
               "sturm_full_sum_in_bracket": cs,
               "sturm_full_dif_in_bracket": cd,
               "vanishing_factor": factor,
               "elementary": {"kind": kind, "s": s,
                               "sturm_roots_in_bracket": ce,
                               "rational_roots_all": [str(r) for r in rr],
                               "rational_roots_in_bracket": [str(r) for r in rr_in]},
               "tie_factorization_ok": tie_ok,
               "cot_id": {"theta_over_pi": "%d pi / %d%s" % (
                   best[0] if kind == "Im" else 2 * best[0] + 1,
                   s if kind == "Im" else 2 * s, ""),
                   "t_cot": cotv, "diff_to_float": abs(cotv - t0)},
               "other_factor_roots_note":
                 "Re((t+i)^(a-b)) and (t^2+1)^(K-a) have no zero in the "
                 "bracket (t=1 root of t^2-1 for a-b=2 is outside)",
               "ok": None}
        okc = (cs + cd == 1 and ce == 1 and tie_ok
               and abs(cotv - t0) < 1e-9
               and not rr_in)
        # verify the other full-factor has no root: cs+cd==1 covers it
        row["ok"] = okc
        ok = ok and okc
        res["exchanges"].append(row)
        print("exchcot %s: factor=%s sturm(sum)=%d sturm(dif)=%d elem=%s(%d) "
              "roots_in_bracket=%d cot=%.12f diff=%.2e ok=%s"
              % (e["between"], factor, cs, cd, kind, s, ce, cotv,
                 abs(cotv - t0), okc), flush=True)
    res["all_ok"] = ok
    print("EXCHCOT", "OK" if ok else "FAIL")
    _dump("k10exchcot.json", res)
    return ok

# ---------------- report ------------------------------------------------------

def _dump(name, obj):
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)

def mode_report():
    rep = {}
    for name in ("k10validate.json", "k10calibrate.json", "k10ang.json",
                 "k10tie.json", "k10collapse.json", "k10map.json",
                 "k10finescan.json", "k10cc.json", "k10exchcot.json"):
        p = os.path.join(OUT, name)
        if os.path.exists(p):
            with open(p) as f: rep[name[:-5]] = json.load(f)
    far_rows = []
    agg = {"n_points": 0, "n_farey": 0, "n_targeted": 0, "n_random": 0,
           "star_violations": 0, "p3_violations": 0, "p0_violations": 0,
           "gap_violations": 0, "maxpos": 0, "pos2_pairs": {}, "chunks": []}
    seen_t = set()
    for fn in sorted(os.listdir(OUT)):
        if fn.startswith("k10farey-B") and fn.endswith(".json"):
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
    rep["k10farey"] = agg
    summ = {}
    if "k10validate" in rep: summ["validate_all_ok"] = rep["k10validate"]["all_ok"]
    if "k10calibrate" in rep:
        summ["calibrate_all_ok"] = rep["k10calibrate"]["all_ok"]
        summ["calibrate_cases"] = len(rep["k10calibrate"]["cases"])
    if "k10ang" in rep:
        summ["ang_all_ok"] = rep["k10ang"]["all_ok"]
        summ["n_collisions_k10"] = len(rep["k10ang"]["collision_cot_lattice_k10"])
    if "k10tie" in rep: summ["tie_all_ok"] = rep["k10tie"]["all_ok"]
    if "k10collapse" in rep:
        summ["collapse_all_ok"] = rep["k10collapse"]["all_ok"]
        summ["mult5_phis"] = rep["k10collapse"]["mult5_phis"]
        summ["cg_prediction_check"] = rep["k10collapse"].get("cg_prediction_check")
        summ["collapse_points"] = [
            {"phi": r["phi_over_pi"], "t_cot": r["t_cot"],
             "exact": {k: r["exact"][k] for k in
                       ("t", "field", "t_value", "n_distinct", "max_mult",
                        "W_D_zero")}}
            for r in rep["k10collapse"]["mult5"]]
        summ["collapse_isolation_spots"] = \
            rep["k10collapse"]["collapse_isolation_exact_spots"]
        # collapse points vs failure intervals (float cross-reading)
        if "k10map" in rep:
            ints = []
            cur = None
            for tr in rep["k10map"]["transitions"]:
                b = tr.get("boundary")
                if b is None: continue
                if tr.get("enter"): cur = b
                elif cur is not None: ints.append((cur, b)); cur = None
            summ["collapse_vs_intervals"] = [
                {"phi": r["phi_over_pi"], "t": r["t_cot"],
                 "inside_interval": any(lo < r["t_cot"] < hi
                                        for (lo, hi) in ints),
                 "intervals": ints}
                for r in rep["k10collapse"]["mult5"]]
    if "k10map" in rep:
        m = rep["k10map"]
        summ["failure_boundaries_est"] = [
            r.get("boundary", r.get("near")) for r in m["transitions"]]
        summ["n_fail_intervals_est"] = \
            sum(1 for r in m["transitions"] if r.get("enter"))
        summ["fail_ftypes"] = m["fail_ftypes"]
        summ["first_fail_t"] = m["first_fail_t"]
        summ["t1_touch"] = (m["first_fail_t"] is not None
                            and m["first_fail_t"] < 1.01)
        summ["exchanges"] = m["exchanges"]
        summ["probes_large_t_all_nonfail"] = all(
            not p["fail"] for p in m["probes_large_t"])
        summ["gap_min_rel"] = m["gap_min_rel"]
    # exchange <-> cot-lattice exact cross-identification (float, 1e-9)
    if "k10map" in rep and "k10ang" in rep:
        lat = rep["k10ang"]["collision_cot_lattice_k10"]
        exch_ids = []
        for e in rep["k10map"]["exchanges"]:
            best = None
            for row in lat:
                d = abs(row["t_cot"] - e["t"])
                if best is None or d < best[0]: best = (d, row)
            exch_ids.append({"between": e["between"], "t": e["t"],
                             "lattice_phi": best[1]["phi_over_pi"],
                             "lattice_t": best[1]["t_cot"],
                             "lattice_pairs": best[1]["pairs"],
                             "diff": best[0],
                             "match_1e-9": best[0] < 1e-9})
        summ["exchange_cot_matches"] = exch_ids
    if "k10exchcot" in rep:
        summ["exchcot_all_ok"] = rep["k10exchcot"]["all_ok"]
        summ["exchcot_cot_ids"] = [r["cot_id"]["theta_over_pi"]
                                   for r in rep["k10exchcot"]["exchanges"]]
    if "k10finescan" in rep:
        summ["finescan_n_intervals"] = rep["k10finescan"]["n_intervals"]
        summ["finescan_intervals"] = rep["k10finescan"]["intervals"]
        summ["finescan_n_grid"] = rep["k10finescan"]["n_grid"]
        if "k10map" in rep:
            summ["finescan_map_agree"] = (
                rep["k10finescan"]["n_intervals"] == summ["n_fail_intervals_est"])
    if "k10cc" in rep:
        summ["cc10_n_crossings"] = rep["k10cc"]["k10"]["n_crossings"]
        summ["cc10_per_i"] = rep["k10cc"]["k10"]["per_i"]
        summ["cc10_tangency_candidates"] = len(rep["k10cc"]["k10"]["tangency_candidates"])
        summ["cc9_calibration_reproduces"] = rep["k10cc"]["k9_calibration_reproduces_CC9"]
        summ["g0_max_rel"] = rep["k10cc"]["k10"]["g0_max_rel"]
        summ["p0_float_support"] = rep["k10cc"]["k10"]["p0_float_support"]
    for k in ("n_points", "star_violations", "p3_violations",
              "p0_violations", "gap_violations", "maxpos", "pos2_pairs"):
        summ[k] = agg[k]
    rep["summary"] = summ
    _dump("k10prelim-report.json", rep)
    print(json.dumps(summ, indent=1))
    return True

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "report"
    if mode == "validate": ok = mode_validate()
    elif mode == "calibrate": ok = mode_calibrate()
    elif mode == "ang": ok = mode_ang()
    elif mode == "tie": ok = mode_tie()
    elif mode == "collapse": ok = mode_collapse()
    elif mode == "map": ok = mode_map()
    elif mode == "finescan": ok = mode_finescan()
    elif mode == "cc": ok = mode_cc()
    elif mode == "exchcot": ok = mode_exchcot()
    elif mode == "farey":
        Bmin = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        Bmax = int(sys.argv[3]) if len(sys.argv) > 3 else 12
        ok = mode_farey(Bmin, Bmax)
    elif mode == "report": ok = mode_report()
    else: raise SystemExit("unknown mode " + mode)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
