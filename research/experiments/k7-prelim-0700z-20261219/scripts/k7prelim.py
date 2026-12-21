#!/usr/bin/env python3
"""k7prelim.py — k=7 (m = p^7 u) prelim: T7a model, calibration, exact collapse
theorem, float failure map (C7), CC7 crossing census, exact Farey spot battery.

Generalizes k6prelim.py (k6-prelim-0511z kit) to k=7.
- model: z_j = (t-i)^(14-j)(t+i)^j, rung r = 7-j, 30 points (Tka, K2649)
- exact integer side: Z[i] classes, mod-4 filter, calibration (Tka machine
  check extended from k<=6 to k=7)
- W/D via exact extreme-pair decomposition (NO C(30,5) enumeration):
  W = min over x-extreme pairs (i,j) of max(X_j-X_i, minyspan(band_ij)),
  D likewise in the 45-degree frame (u = x-y, v = x+y). Proof of
  equivalence: for the optimal subset S with x-extremes i,j,
  yspan(S) >= minyspan(band_ij) hence W >= RHS; conversely any 5-subset T of
  the band has xspan(T) <= X_j-X_i hence W <= RHS. Validated against full
  subset enumeration (float spots, exact integer spots, k=6 published anchor).
- COLLAPSE (exact, universal over real t>1): point multiplicity >= 2 iff phi
  is a lattice value (hand lemma, k6collapse analog); exact integer
  enumeration over ALL lattice phi of the k=7 rung pairs gives the complete
  multiplicity census; W=D=0 iff max multiplicity >= 5 (5 coincident points
  <=> zero spans in both frames; distinct points on a circle always give
  positive span). Q(sqrt3) exact verification at the collapse point.
- discovery-only float failure map (C7) and CC7 census; boundaries are NOT
  Sturm-certified here (k7bounds analog = next task). CC methodology
  calibration: the same code at k=6 must reproduce the published CC6
  (22 crossings, per-i 1:3 2:2 3:3 4:4 5:4 6:6, 0 tangency, K2655).
- exact Farey spot battery: (star) W != 2|H_i|, (P3) pos <= 2, (P0)
  2|H_0| > W, gap = D - W >= 0 — finite support, exact integers
- ANG lemma (exact polynomial identities) and TIE trigonometry identities
  extended to k=7 (k=6 rerun as calibration)

Deterministic. Stdlib only. Modes (argv[1], optional argv[2:3] = Bmin Bmax):
  validate | calibrate | ang | tie | collapse | map | cc | farey [Bmin Bmax] | report
JSON fragments go to outputs/ (merged by `report`).
"""
import sys, os, json, math
from fractions import Fraction as Fr
from itertools import combinations

K = 7
DEG = 2 * K          # 14
NPTS = 4 * K + 2     # 30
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
    res = {"float_spots": [], "int_spots": [], "k6_anchor": None,
           "full_counts": {}, "all_ok": None}
    ok = True
    # (1) float spots, k=7: extreme-pair == full C(30,5) enumeration
    nf = math.comb(NPTS, 5)
    res["full_counts"]["k7_C_30_5"] = nf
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
    # (2) exact integer spots, k=7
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
    # (3) k=6 published anchor: p=13, t=3/2 -> W=2,636,400 D=3,787,368 (K2655)
    _, PX6, PY6 = build_points(6)
    X = [iev(p, 3, 2, 12) for p in PX6]; Y = [iev(p, 3, 2, 12) for p in PY6]
    We, De, _, _ = WD_core(X, Y)
    Wf, Df = WD_full_subsets(X, Y)
    okc = (We == Wf == 2636400 and De == Df == 3787368)
    res["k6_anchor"] = {"t": "3/2", "W_ep": We, "W_full": Wf, "D_ep": De,
                        "D_full": Df, "published_W": 2636400,
                        "published_D": 3787368, "ok": okc}
    ok = ok and okc
    print("validate k6 anchor p=13 t=3/2: W=%d D=%d (published 2636400/3787368) ok=%s"
          % (We, De, okc), flush=True)
    res["all_ok"] = ok
    print("VALIDATE", "OK" if ok else "FAIL")
    _dump("k7validate.json", res)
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
            Wi, Di = brute_int_full(pts)              # full C(30,5), int layout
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
    _dump("k7calibrate.json", res)
    return res["all_ok"]

# ---------------- mode: ang (equidistance, circle, collision lattice) --------

def mode_ang():
    res = {"equidistance": [], "on_circle": [], "unit_circle_spot": [],
           "collision_cot_lattice_k7": [], "all_ok": None}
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
        res["collision_cot_lattice_k7"].append({
            "phi_over_pi": "%d/%d" % (phi.numerator, phi.denominator),
            "t_cot": 1.0 / math.tan(ph), "s": s, "pairs": pairs})
    print("ANG collisions (k=7): %d (phi,s) rows" % len(res["collision_cot_lattice_k7"]))
    for row in res["collision_cot_lattice_k7"]:
        print("  phi=%s*pi  t=%.9f  s=%d  pairs=%s" % (
            row["phi_over_pi"], row["t_cot"], row["s"], row["pairs"]))
    res["all_ok"] = ok
    print("ANG", "OK" if ok else "FAIL")
    _dump("k7ang.json", res)
    return ok

# ---------------- mode: tie (exact trigonometric identities) -----------------

def mode_tie():
    res = {"identities": [], "all_ok": None}
    ok = True
    for k in (6, K):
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
    print("TIE identities: %d/%d ok (k=6 rerun calibration + k=7)" % (n_ok, n_tot))
    # k=6 published reproduction: x5+x6 == -2t*Im((t+i)^11) (K2656/K2657)
    R6 = {}
    for j in range(7):
        re, im = zpoly(j, 6)
        R6['H%d' % (6 - j)] = re; R6['x%d' % (6 - j)] = im
    s11 = _cipow_poly(11)
    res["k6_x5_plus_x6_is_-2t_Im_tpi_11"] = _eqz(
        padd(R6['x5'], R6['x6']), pmul([0, -2], s11[1]))
    # k=7 exchange-relevant identities: x6+x7 and x5+x7
    s13 = _cipow_poly(13); s12 = _cipow_poly(12)
    res["k7_x6_plus_x7_is_-2t_Im_tpi_13"] = _eqz(
        padd(MP['x6'], MP['x7']), pmul([0, -2], s13[1]))
    res["k7_x5_plus_x7_is_-2tm1_Im_tpi_12"] = _eqz(
        padd(MP['x5'], MP['x7']),
        pmul(pmul([-1, 0, 1], [-2]), s12[1]))
    ok = ok and res["k6_x5_plus_x6_is_-2t_Im_tpi_11"] \
         and res["k7_x6_plus_x7_is_-2t_Im_tpi_13"] \
         and res["k7_x5_plus_x7_is_-2tm1_Im_tpi_12"]
    print("k6 x5+x6 == -2t Im((t+i)^11):", res["k6_x5_plus_x6_is_-2t_Im_tpi_11"])
    print("k7 x6+x7 == -2t Im((t+i)^13):", res["k7_x6_plus_x7_is_-2t_Im_tpi_13"])
    print("k7 x5+x7 == -2(t^2-1) Im((t+i)^12):", res["k7_x5_plus_x7_is_-2tm1_Im_tpi_12"])
    res["all_ok"] = ok
    print("TIE", "OK" if ok else "FAIL")
    _dump("k7tie.json", res)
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

def mode_collapse():
    res = {"lattice": [], "mult5_phis": [], "sqrt3_exact": None,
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
            res["mult5_phis"].append(row["phi_over_pi"])
    print("COLLAPSE lattice census (k=7): %d phi values, mult>=5 at: %s"
          % (len(phis), res["mult5_phis"]))
    for row in res["lattice"]:
        if row["max_mult"] >= 4:
            print("  phi=%s*pi t~%.9f max_mult=%d classes=%s"
                  % (row["phi_over_pi"], row["t_cot"], row["max_mult"],
                     row["max_classes"]))
    # exact Q(sqrt3) verification at t = sqrt3 (if pi/6 is mult>=5)
    if "1/6" in res["mult5_phis"]:
        s3 = (0, 1)   # element c0 + c1*sqrt3 as (c0, c1)
        def q3mul(u, v):
            return (u[0]*v[0] + 3*u[1]*v[1], u[0]*v[1] + u[1]*v[0])
        def q3add(u, v): return (u[0]+v[0], u[1]+v[1])
        def q3neg(u): return (-u[0], -u[1])
        # (t - i) = (s3, -1) etc as pairs (re, im), re/im in Z[sqrt3]
        tmi = (s3, (-1, 0)); tpi = (s3, (1, 0))
        def cmul(p, q):
            pr, pi = p; qr, qi = q
            return (q3add(q3mul(pr, qr), q3neg(q3mul(pi, qi))),
                    q3add(q3mul(pr, qi), q3mul(pi, qr)))
        # z_j = (t-i)^(14-j)(t+i)^j with re/im in Z[sqrt3]
        one = (1, 0); zero = (0, 0)
        zs = []
        for j in range(K + 1):
            z = (one, zero)
            for _ in range(2 * K - j): z = cmul(z, tmi)
            for _ in range(j): z = cmul(z, tpi)
            zs.append(z)
        # points: rung r = K - j: H = Re z, x = Im z
        pts = []
        for j in range(K + 1):
            r = K - j
            H = zs[j][0]; x = zs[j][1]
            if r == 0:
                pts.append(((0, 0), H)); pts.append(((0, 0), q3neg(H)))
            else:
                for (sx, sy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    pts.append((x if sx > 0 else q3neg(x),
                                H if sy > 0 else q3neg(H)))
        assert len(pts) == NPTS
        from collections import Counter
        cc = Counter(pts)
        mx = max(cc.values())
        dist = len(cc)
        top = {str(k): v for k, v in cc.items() if v == mx}
        # W = D = 0 check: a mult>=5 class gives a zero-span 5-subset
        wd0 = (mx >= 5)
        res["sqrt3_exact"] = {"t": "sqrt3", "n_points": NPTS,
                              "n_distinct": dist, "max_mult": mx,
                              "max_classes": {"%s" % k: v for k, v in top.items()},
                              "W_D_zero": wd0, "W": 0 if wd0 else None,
                              "D": 0 if wd0 else None}
        print("sqrt3 exact: distinct=%d max_mult=%d W=D=0:%s" % (dist, mx, wd0))
        ok = ok and wd0 and mx == 5
    # exact rational spot checks around sqrt3: gap > 0 on both sides
    # (finite support for "sqrt3 is an ISOLATED failure point")
    iso = []
    for (A, B) in ((26, 15), (173, 100), (97, 56), (69, 40), (7, 4), (13, 8)):
        W, D, _, _ = WD_int(A, B)
        iso.append({"t": "%d/%d" % (A, B), "W": W, "D": D,
                    "gap": D - W, "gap_pos": D - W > 0})
        ok = ok and D - W > 0
    res["sqrt3_isolated_exact_spots"] = iso
    for r in iso:
        print("  isolated spot t=%s gap=%d (>0: %s)"
              % (r["t"], r["gap"], r["gap_pos"]))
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
    # hand-lemma support: off-lattice phi -> all 30 points distinct (float spot)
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
    _dump("k7collapse.json", res)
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
    _dump("k7map.json", res)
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
    res = {"k7": _cc_one(K), "k6_calibration": None, "all_ok": None}
    ok = True
    # k=6 methodology calibration: must reproduce published CC6
    c6 = _cc_one(6)
    res["k6_calibration"] = c6
    okc = (c6["n_crossings"] == 22 and len(c6["tangency_candidates"]) == 0
           and c6["per_i"] == {"1": 3, "2": 2, "3": 3, "4": 4, "5": 4, "6": 6})
    res["k6_calibration_reproduces_CC6"] = okc
    ok = ok and okc
    print("CC6 calibration: %d crossings (expect 22), per-i %s (expect "
          "{1:3,2:2,3:3,4:4,5:4,6:6}), tangency %d (expect 0) -> %s"
          % (c6["n_crossings"], c6["per_i"], len(c6["tangency_candidates"]),
             "OK" if okc else "FAIL"))
    print("CC7: %d crossings; per-i: %s; tangency cands: %d"
          % (res["k7"]["n_crossings"], res["k7"]["per_i"],
             len(res["k7"]["tangency_candidates"])))
    for c in res["k7"]["cc_crossings"]:
        print("  CC i=%d t~%.9f width=%.2e %s"
              % (c["i"], c["t"], c["width"], c["sign_lo"]))
    for c in res["k7"]["tangency_candidates"][:30]:
        print("  TANG i=%d t~%.6f g=%.3e" % (c["i"], c["t"], c["g_rel"]))
    print("  g0 max rel (W-2|H0|)/W = %.6g — P0 float support: %s"
          % (res["k7"]["g0_max_rel"], res["k7"]["p0_float_support"]))
    res["all_ok"] = ok
    print("CC", "OK" if ok else "FAIL")
    _dump("k7cc.json", res)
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
    ccfile = os.path.join(OUT, "k7cc.json")
    if os.path.exists(ccfile):
        with open(ccfile) as f: cc = json.load(f)
        for c in cc.get("k7", {}).get("cc_crossings", []):
            for s in (1, -1):
                tv = c["t"] + s * 1e-6
                if tlo < tv <= thi:
                    A = round(tv * 10**9); B = 10**9
                    g = math.gcd(A, B)
                    if A // g > B // g:
                        tgt.append((A // g, B // g))
    angfile = os.path.join(OUT, "k7ang.json")
    if os.path.exists(angfile):
        with open(angfile) as f: ang = json.load(f)
        for row in ang.get("collision_cot_lattice_k7", []):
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
    _dump("k7farey-B%d-%d.json" % (Bmin, Bmax), res)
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

def _rational_roots_none(p):
    """Rational root test: p int coeffs; no rational root at all."""
    p = list(p)
    while p and p[-1] == 0: p.pop()
    if not p: return False
    lc = p[-1]; c0 = p[0]
    # rational root q/p with q | c0, p | lc; c0 = +-1 -> candidates +-1, +-1/lc..
    divs = set([1])
    a = abs(c0)
    if a != 1:
        for d in range(2, a + 1):
            if a % d == 0: divs.update((d, a // d))
    def ev(x):
        r = 0
        for c in reversed(p): r = r * x + c
        return r
    for d in divs:
        for s in (1, -1):
            if ev(s * d) == 0: return False
    return True

def mode_exchcot():
    """Exact identification of the 3 failure-value exchange points:
    each is the unique root in its bracket of one TIE factor
    (x_a - x_b or x_a + x_b), Sturm-certified; no rational roots;
    equals cot(m*pi/n) by the cot lemma (K2656/K2657, k-agnostic)."""
    mapfile = os.path.join(OUT, "k7map.json")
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
        row = {"between": e["between"], "t_float": t0,
               "bracket": ["%.12f" % float(lo), "%.12f" % float(hi)],
               "sturm_full_sum_in_bracket": cs,
               "sturm_full_dif_in_bracket": cd,
               "vanishing_factor": factor,
               "elementary": {"kind": kind, "s": s,
                               "sturm_roots_in_bracket": ce,
                               "no_rational_roots": _rational_roots_none(elem)},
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
               and _rational_roots_none(elem))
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
    _dump("k7exchcot.json", res)
    return ok

# ---------------- report ------------------------------------------------------

def _dump(name, obj):
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)

def mode_report():
    rep = {}
    for name in ("k7validate.json", "k7calibrate.json", "k7ang.json",
                 "k7tie.json", "k7collapse.json", "k7map.json", "k7cc.json",
                 "k7exchcot.json"):
        p = os.path.join(OUT, name)
        if os.path.exists(p):
            with open(p) as f: rep[name[:-5]] = json.load(f)
    far_rows = []
    agg = {"n_points": 0, "n_farey": 0, "n_targeted": 0, "n_random": 0,
           "star_violations": 0, "p3_violations": 0, "p0_violations": 0,
           "gap_violations": 0, "maxpos": 0, "pos2_pairs": {}, "chunks": []}
    seen_t = set()
    for fn in sorted(os.listdir(OUT)):
        if fn.startswith("k7farey-B") and fn.endswith(".json"):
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
    rep["k7farey"] = agg
    summ = {}
    if "k7validate" in rep: summ["validate_all_ok"] = rep["k7validate"]["all_ok"]
    if "k7calibrate" in rep:
        summ["calibrate_all_ok"] = rep["k7calibrate"]["all_ok"]
        summ["calibrate_cases"] = len(rep["k7calibrate"]["cases"])
    if "k7ang" in rep:
        summ["ang_all_ok"] = rep["k7ang"]["all_ok"]
        summ["n_collisions_k7"] = len(rep["k7ang"]["collision_cot_lattice_k7"])
    if "k7tie" in rep: summ["tie_all_ok"] = rep["k7tie"]["all_ok"]
    if "k7collapse" in rep:
        summ["collapse_all_ok"] = rep["k7collapse"]["all_ok"]
        summ["mult5_phis"] = rep["k7collapse"]["mult5_phis"]
    if "k7map" in rep:
        m = rep["k7map"]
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
    if "k7map" in rep and "k7ang" in rep:
        lat = rep["k7ang"]["collision_cot_lattice_k7"]
        exch_ids = []
        for e in rep["k7map"]["exchanges"]:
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
    if "k7exchcot" in rep:
        summ["exchcot_all_ok"] = rep["k7exchcot"]["all_ok"]
        summ["exchcot_cot_ids"] = [r["cot_id"]["theta_over_pi"]
                                   for r in rep["k7exchcot"]["exchanges"]]
    if "k7cc" in rep:
        summ["cc7_n_crossings"] = rep["k7cc"]["k7"]["n_crossings"]
        summ["cc7_per_i"] = rep["k7cc"]["k7"]["per_i"]
        summ["cc7_tangency_candidates"] = len(rep["k7cc"]["k7"]["tangency_candidates"])
        summ["cc6_calibration_reproduces"] = rep["k7cc"]["k6_calibration_reproduces_CC6"]
        summ["g0_max_rel"] = rep["k7cc"]["k7"]["g0_max_rel"]
        summ["p0_float_support"] = rep["k7cc"]["k7"]["p0_float_support"]
    for k in ("n_points", "star_violations", "p3_violations",
              "p0_violations", "gap_violations", "maxpos", "pos2_pairs"):
        summ[k] = agg[k]
    rep["summary"] = summ
    _dump("k7prelim-report.json", rep)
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
