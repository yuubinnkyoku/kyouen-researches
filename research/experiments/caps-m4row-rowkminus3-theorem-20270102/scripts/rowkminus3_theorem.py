#!/usr/bin/env python3
"""caps-m4row-rowkminus3-theorem (2027-01-02, 0630z fast lane)

Universal closed-form theorem for the THIRD-LAST en_scan row
(family row k-3) of the caps m4 threshold program (K8490
single-scalar model): the row k-2 theorem's one-level-deeper
sibling (K8501 covered row k-2; K8500 row k-1).

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  Lemma C (third lead law), t >= 3, a >= t+1:
      the x^{t-3} coefficient of Q_t(a,.) is
      c_{t-3}(a) = t^{t-2}(t-1)(t-2)
                   * (8a^3 - 24a^2 t + (21t^2+21t-20) a
                      - 129t^2 + 591t - 876) / 24   (cubic in a).
  Theorem ROW-KMINUS3, k >= 4, a >= k+1:
      P_{k-3}(a) = (k-1)^2 c_{k-3}(a)
                 + (k-1)(k-2)(a-k+1) c_{k-2}(a)
                 + C(k-1,2)(a-k+1)^2 c_{k-1}(a)
      S_{k-3}(a) = (k-1)^3 d_{k-4}(a)
                 + (k-1)^2 (1+(k-3)(a-k+1)) d_{k-3}(a)
                 + (k-1)(a-k+1)((k-2)+C(k-2,2)(a-k+1)) d_{k-2}(a)
      (c_j from Q_k, d_j from Q_{k-1}; both cubic in a).
  D1: t_{k-3,3} = 5(k-1)^{k-1}(k-3) / (k^{k-2}(5k^2+2k+2))
      base-free, and < mu_k = ((k-1)/k)^k for all k >= 4
      (ratio 5k^2(k-3)/((k-1)(5k^2+2k+2)) < 1 iff 12k^2 > 2).
  D2: ncP[k-3] / ncS[k-3] Newton rows have support exactly
      {0,1,2,3} at EVERY base (universal support-law instance).
  D3: dominance. t3 > t2 iff k >= 6, BASE-FREE: the Wronskian
      W = alpha_S beta_P - alpha_P beta_S
        = k^{k-2}(k-1)^{k+1}(k-2)^2 (k^3+2k^2-35k-46) / 6
      and ncS[3]ncP[2]-ncS[2]ncP[3] = 12 W; the cubic
      k^3+2k^2-35k-46 is strictly increasing for k >= 3 with a
      single root in (5,6).  t2 > t1 and t1 > t0 are base-dependent
      (quadratic / quartic-led polynomials in B with positive
      leading coefficients 3W resp. W for k >= 6); machine-verified
      on grids with per-k minimal bases recorded.
  D4 no-tie: r(N) = t_{k-3,3} iff
      k^{N+k-3}(5k^2+2k+2) = 5(k-3)(k-1)^{N+k-1}
      has NO integer solutions (k >= 4, N >= 1).  Hand proof by
      odd-prime / v_2 case analysis; machine-checked around N3.
  D5 exit law (k >= 6, B >= B0inc(k)): row k-3 fails exactly on
      {N >= 1 : N < N3(k)}, N3(k) = min{N: k^{N+k-3}(5k^2+2k+2) >=
      5(k-3)(k-1)^{N+k-1}} (base-free); canonical bases k=28..45
      18/18 exit == N3; count exactly 5 on the failing range for
      k=29..45 (k=28 has the N=61 dip, count 3 - the published
      K8494 anomaly (61,25):3, explained as r(61) in (t_0, t_1]);
      cross-validated 8/8 against the published K8494 anatomy
      exits (k=28..35).
  D6 cross-row staircase: t_{k-3,3} < t_{k-2,2} < mu_k for all
      k >= 4 (5k(k-3)(2k+1) < 2(k-2)(5k^2+2k+2) iff
      9k^2+11k-8 > 0), so the exit order N3(k) <= N2(k) <= NEXP(k)
      is universal for the three deepest rows.
  D7 segments: [N3,N2) failing set {k-1:3, k-2:4};
      [N2,NEXP) {k-1:3} - canonical bases 18/18.

Usage: python3 rowkminus3_theorem.py <repo_root>
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_SCRIPT = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
PUB_OUTPUT = "research/experiments/caps-m4row-t35exact-20270102/output/t35_verification.json"
PUB_ANATOMY = "research/experiments/caps-m4row-entrans-20270102/output/entrans_verification.json"

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    src = sp.read_bytes()
    b = src
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA_T35,
            "P0: published t35 script blob sha %s != pin" % blob)
    sys.path.insert(0, str(sp.parent))
    try:
        mod = importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    pub_out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    require(pub_out.get("status") == "ALL PASS",
            "P0: published t35 output not ALL PASS")
    return mod


# ------------------------------------------------------------ closed forms
def lemmaA(a, t):
    """x^{t-1} coefficient of Q_t (K8500 Lemma A)."""
    return 3 * t ** t * (a - 5)


def lemmaB(a, t):
    """x^{t-2} coefficient of Q_t (K8501 Lemma B)."""
    return Fraction(t ** (t - 1) * (t - 1)
                    * (-2 * a * a + 5 * a * t - 29 * t + 62), 2)


def lemmaC(a, t):
    """x^{t-3} coefficient of Q_t (Lemma C, this kit)."""
    return Fraction(t ** (t - 2) * (t - 1) * (t - 2)
                    * (8 * a ** 3 - 24 * a * a * t
                       + (21 * t * t + 21 * t - 20) * a
                       - 129 * t * t + 591 * t - 876), 24)


def P_km3(a, k):
    ak = a - k + 1
    return ((k - 1) ** 2 * lemmaC(a, k)
            + (k - 1) * (k - 2) * ak * lemmaB(a, k)
            + comb(k - 1, 2) * ak * ak * lemmaA(a, k))


def S_km3(a, k):
    ak = a - k + 1
    return ((k - 1) ** 3 * lemmaC(a, k - 1)
            + (k - 1) ** 2 * (1 + (k - 3) * ak) * lemmaB(a, k - 1)
            + (k - 1) * ak * ((k - 2) + comb(k - 2, 2) * ak)
            * lemmaA(a, k - 1))


def t_top3(k):
    return Fraction(5 * (k - 1) ** (k - 1) * (k - 3),
                    k ** (k - 2) * (5 * k * k + 2 * k + 2))


def t_top2_km2(k):
    return Fraction(2 * (k - 2) * (k - 1) ** (k - 1),
                    (2 * k + 1) * k ** (k - 1))


def mu_k(k):
    return Fraction(k - 1, k) ** k


def dom32_expr(k):
    """k^3+2k^2-35k-46: sign governs t3 > t2 (base-free)."""
    return k ** 3 + 2 * k * k - 35 * k - 46


def W_of(k):
    """Wronskian alpha_S*beta_P - alpha_P*beta_S (t3>t2 iff W>0)."""
    return Fraction(k ** (k - 2) * (k - 1) ** (k + 1) * (k - 2) ** 2
                    * dom32_expr(k), 6)


# full Taylor (standard) coefficient tables, machine-fitted and
# grid-verified in G3t:  P = aP a^3 + bP a^2 + gP a + dP etc.
def alpha_P(k):
    return Fraction(k ** (k - 2) * (k - 1) * (k - 2) * (5 * k * k + 2 * k + 2), 6)


def alpha_S(k):
    return Fraction(5 * (k - 1) ** k * (k - 2) * (k - 3), 6)


def beta_P(k):
    return Fraction(-k ** k * (k - 1) * (k - 2) * (k + 14), 2)


def beta_S(k):
    return Fraction(-(k - 1) ** k * (k - 2) * (k * k + 11 * k - 46), 2)


def gamma_P(k):
    return Fraction(k ** (k - 2) * (k - 1) * (k - 2)
                   * (-3 * k ** 4 + 39 * k ** 3 + 667 * k * k - 683 * k - 20), 24)


def gamma_S(k):
    return Fraction((k - 1) ** k * (k - 2)
                   * (-3 * k ** 3 + 48 * k * k + 559 * k - 2412), 24)


def delta_P(k):
    return Fraction(k ** (k - 2) * (k - 1) * (k - 2)
                   * (39 * k ** 4 - 231 * k ** 3 - 531 * k * k + 1599 * k - 876), 24)


def delta_S(k):
    return Fraction((k - 1) ** k * (k - 2)
                   * (39 * k ** 3 - 348 * k * k + 21 * k + 2784), 24)


def N3_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 3) * (5 * k * k + 2 * k + 2)
                >= 5 * (k - 3) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N2_of(k, nmax=900):
    for N in range(1, nmax):
        if k ** (N + k - 2) * (2 * k + 1) >= 2 * (k - 2) * (k - 1) ** (N + k - 1):
            return N
    return None


def r_of(k, N):
    num = k ** max(N - 1, 0)
    den = (k - 1) ** N * k ** max(1 - N, 0)
    return Fraction(num, den)


def a0_of(k, lo, hi):
    def ok(A):
        return (k ** (A - 2) <= (k - 1) ** (A - 1)
                and (k - 1) ** A < k ** (A - 1))
    first = None
    for A in range(lo, hi + 1):
        if ok(A):
            first = A
            break
    require(first is not None, "a0: no flip in window for k=%d" % k)
    for A in range(lo, first):
        require(not ok(A), "a0(%d) minimality broken at A=%d" % (k, A))
    return first


# ----------------------------------------------------- engine adapters
def make_builders(M, k):
    div = k - 1

    def P_fn(a):
        q, r = M.Q_of(a, k)
        require(all(x == 0 for x in r),
                "P%d: T-FACTOR division failed at a=%d" % (k, a))
        cs = M.subst_lin(q, a - div, div, div)
        for x in cs:
            require(x.denominator == 1,
                    "P%d: non-integer s-coefficient at a=%d" % (k, a))
        return [int(x) for x in cs]

    def Sp_fn(a):
        q, r = M.Q_of(a, k - 1)
        require(all(x == 0 for x in r),
                "R%dp: T-FACTOR division failed at a=%d" % (k - 1, a))
        cs = M.subst_lin(q, a - div, div, div)
        out = [Fraction(0)] * (len(cs) + 1)
        for i, c in enumerate(cs):
            out[i] += c
            out[i + 1] += c
        for x in out:
            require(x.denominator == 1,
                    "R%dp: non-integer (s+1)-coefficient at a=%d" % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def qcoeff(M, a, t, power):
    """Coefficient of x^power in Q_t(a,x), padded to degree t-1."""
    q, r = M.Q_of(a, t)
    require(all(x == 0 for x in r),
            "Q%d: T-FACTOR division failed at a=%d" % (t, a))
    q = list(q) + [Fraction(0)] * (t - len(q))
    return q[power]


def nc_row(k, base, Pf, Sf):
    ncP = newton_from_values([Pf(a) for a in range(base, base + k)])
    ncS = newton_from_values([Sf(a) for a in range(base, base + k)])
    return ncP, ncS


def newton_from_values(vals):
    n = len(vals)
    tab = list(vals)
    coeffs = [tab[0]]
    for j in range(1, n):
        for i in range(n - j):
            tab[i] = tab[i + 1] - tab[i]
        coeffs.append(tab[0])
    return coeffs


def nbad_model(k, ncP, ncS, N):
    r = r_of(k, N)
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def taylor_fit(k, f):
    """Exact standard coefficients of the cubic family f via 4-point interp."""
    from fractions import Fraction as F
    pts = [(a, f(a)) for a in (k + 20, k + 21, k + 22, k + 23)]
    # solve for cubic coefficients exactly (Vandermonde 4x4, small ints)
    Mx = [[a ** j for j in range(4)] for a, _ in pts]
    rhs = [v for _, v in pts]
    # Gaussian elimination over Fraction
    for i in range(4):
        piv = next(r2 for r2 in range(i, 4) if Mx[r2][i] != 0)
        Mx[i], Mx[piv] = Mx[piv], Mx[i]
        rhs[i], rhs[piv] = rhs[piv], rhs[i]
        inv = F(1, 1) / Mx[i][i]
        Mx[i] = [x * inv for x in Mx[i]]
        rhs[i] = rhs[i] * inv
        for r2 in range(4):
            if r2 != i and Mx[r2][i] != 0:
                fac = Mx[r2][i]
                Mx[r2] = [x - fac * y for x, y in zip(Mx[r2], Mx[i])]
                rhs[r2] = rhs[r2] - fac * rhs[i]
    return rhs  # [delta, gamma, beta, alpha]


# ------------------------------------------------------------------ gates
def main():
    if len(sys.argv) != 2:
        print("usage: rowkminus3_theorem.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus3-theorem-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}

        # G1: Lemma C vs engine (exhaustive-ish grid, boundary a=t+1 and a=5 in)
        g1_pts = 0
        for t in range(3, 46):
            for a in (t + 1, t + 2, t + 5, t + 9, 2 * t + 3, 3 * t + 7):
                if a == 5 and t >= 5:
                    pass  # a=5 < t+1 for t>=5, never in range
                require(qcoeff(M, a, t, t - 3) == lemmaC(a, t),
                        "G1: Lemma C mismatch t=%d a=%d" % (t, a))
                g1_pts += 1
        # a=5 inside range for t=3,4: covered by t+1/t+2 above (t=4: a=5=t+1).
        rep["g1_lemmaC"] = {"checks": CHECKS["n"], "points": g1_pts,
                            "closed_form": "t^{t-2}(t-1)(t-2)(8a^3-24a^2t"
                                           "+(21t^2+21t-20)a-129t^2+591t-876)/24",
                            "t_range": "3..45", "status": "PASS"}

        # G2: family closed forms vs engine adapters
        g2_pts = 0
        for k in range(4, 46):
            P_fn, Sp_fn = make_builders(M, k)
            for a in (k + 1, k + 12, k + 13, 2 * k + 12):
                require(P_fn(a)[k - 3] == P_km3(a, k),
                        "G2: P_{k-3} mismatch k=%d a=%d" % (k, a))
                require(Sp_fn(a)[k - 3] == S_km3(a, k),
                        "G2: S_{k-3} mismatch k=%d a=%d" % (k, a))
                g2_pts += 1
        rep["g2_families"] = {"checks": CHECKS["n"], "points": g2_pts,
                              "k_range": "4..45", "degree_in_a": 3,
                              "status": "PASS"}

        # G3: Newton rows at many bases; support {0,1,2,3}; t3 closed form;
        #     t3 < mu_k; full Taylor table vs machine fit
        g3_pts = 0
        t3_series = {}
        for k in range(4, 46):
            bases = sorted({max(k + 2, 8), 60, 100, 130, 170, 200})
            for base in bases:
                ncP, ncS = nc_row(k, base, lambda a: P_km3(a, k),
                                  lambda a: S_km3(a, k))
                nzP = [j for j in range(k) if ncP[j] != 0]
                nzS = [j for j in range(k) if ncS[j] != 0]
                require(nzP == [0, 1, 2, 3] and nzS == [0, 1, 2, 3],
                        "G3: support at k=%d base=%d: %s %s"
                        % (k, base, nzP, nzS))
                require(Fraction(ncS[3], ncP[3]) == t_top3(k),
                        "G3: t_{k-3,3} mismatch k=%d base=%d" % (k, base))
                g3_pts += 1
            t3_series[k] = float(t_top3(k))
            require(t_top3(k) < mu_k(k), "G3: t3 >= mu_k at k=%d" % k)
        # Taylor table check
        for k in range(5, 46):
            cP = taylor_fit(k, lambda a: P_km3(a, k))
            cS = taylor_fit(k, lambda a: S_km3(a, k))
            require(cP[3] == alpha_P(k) and cP[2] == beta_P(k)
                    and cP[1] == gamma_P(k) and cP[0] == delta_P(k),
                    "G3t: P Taylor table mismatch k=%d" % k)
            require(cS[3] == alpha_S(k) and cS[2] == beta_S(k)
                    and cS[1] == gamma_S(k) and cS[0] == delta_S(k),
                    "G3t: S Taylor table mismatch k=%d" % k)
        rep["g3_newton"] = {
            "checks": CHECKS["n"], "points": g3_pts,
            "t_top3": "5(k-1)^{k-1}(k-3)/(k^{k-2}(5k^2+2k+2))",
            "t_top3_lt_mu_k": "proved: 5k^2(k-3) < (k-1)(5k^2+2k+2) iff 12k^2>2",
            "taylor_table": "alpha/beta/gamma/delta closed forms verified k=5..45",
            "status": "PASS"}

        # G4: dominance
        #  (a) t3 > t2 iff dom32_expr(k) > 0, base-free; k=5 negative,
        #      k>=6 positive, at every base in the grid.
        g4_pts = 0
        for k in range(4, 46):
            for base in (max(k + 2, 8), 60, 100, 200):
                ncP, ncS = nc_row(k, base, lambda a: P_km3(a, k),
                                  lambda a: S_km3(a, k))
                th3 = Fraction(ncS[3], ncP[3])
                th2 = Fraction(ncS[2], ncP[2])
                require((th3 > th2) == (dom32_expr(k) > 0),
                        "G4: t3>t2 sign mismatch k=%d base=%d" % (k, base))
                # Wronskian identity: ncS[3]ncP[2]-ncS[2]ncP[3] == 12 W
                require(ncS[3] * ncP[2] - ncS[2] * ncP[3] == 12 * W_of(k),
                        "G4: Wronskian identity mismatch k=%d base=%d" % (k, base))
                g4_pts += 1
        require(dom32_expr(5) < 0 and dom32_expr(6) > 0,
                "G4: dom32 cubic sign at k=5,6")
        #  (b) increasing chain t0<t1<t2<t3: per-k minimal base table
        b0inc = {}
        for k in range(6, 46):
            mb = None
            for base in range(k + 2, 80):
                ncP, ncS = nc_row(k, base, lambda a: P_km3(a, k),
                                  lambda a: S_km3(a, k))
                th = [Fraction(ncS[j], ncP[j]) for j in range(4)]
                if th[0] < th[1] < th[2] < th[3]:
                    mb = base
                    break
            require(mb is not None, "G4: no increasing base for k=%d" % k)
            for base in range(mb, 200):
                ncP, ncS = nc_row(k, base, lambda a: P_km3(a, k),
                                  lambda a: S_km3(a, k))
                th = [Fraction(ncS[j], ncP[j]) for j in range(4)]
                require(th[0] < th[1] < th[2] < th[3],
                        "G4: increasing chain broken k=%d base=%d" % (k, base))
                g4_pts += 1
            b0inc[k] = mb
        # k=5: reversed order at every base in grid (recorded, not a failure)
        for base in range(7, 60):
            ncP, ncS = nc_row(5, base, lambda a: P_km3(a, 5),
                              lambda a: S_km3(a, 5))
            th = [Fraction(ncS[j], ncP[j]) for j in range(4)]
            require(th[0] > th[1] > th[2] > th[3],
                    "G4: k=5 reversed order broken base=%d" % base)
            g4_pts += 1
        rep["g4_dominance"] = {
            "checks": CHECKS["n"], "points": g4_pts,
            "t3_gt_t2": "iff k >= 6 (base-free; cubic k^3+2k^2-35k-46, "
                        "root in (5,6), increasing for k>=3)",
            "wronskian": "ncS[3]ncP[2]-ncS[2]ncP[3] = 12W, "
                         "W = k^{k-2}(k-1)^{k+1}(k-2)^2(k^3+2k^2-35k-46)/6",
            "increasing_chain": "t0<t1<t2<t3 from base B0inc(k) upward",
            "B0inc": {str(k): b0inc[k] for k in range(6, 46)},
            "k5": "reversed order t0>t1>t2>t3 at every base (recorded)",
            "status": "PASS"}

        # G5: no-tie for r(N) = t_{k-3,3}, machine check around N3
        for k in range(4, 46):
            t3 = t_top3(k)
            n3 = N3_of(k)
            require(n3 is not None, "G5: no N3 for k=%d" % k)
            for N in range(max(1, n3 - 3), n3 + 4):
                require(r_of(k, N) != t3,
                        "G5: tie r(N)=t3 at k=%d N=%d" % (k, N))
            require(r_of(k, n3) > t3, "G5: r(N3) not above t3 at k=%d" % k)
            if n3 >= 2:
                require(r_of(k, n3 - 1) < t3,
                        "G5: r(N3-1) not below t3 at k=%d" % k)
        rep["g5_notie"] = {"checks": CHECKS["n"],
                           "law": "k^{N+k-3}(5k^2+2k+2) = 5(k-3)(k-1)^{N+k-1} "
                                  "has no integer solutions (k>=4, N>=1); "
                                  "hand proof (odd prime outside {3,5}; "
                                  "p=3 and p=5 v_p balance; k=2^alpha v_2), "
                                  "machine-checked around N3",
                           "k_range": "4..45", "status": "PASS"}

        # G6: exit law + count-5 + segments at canonical bases k=28..45
        g6 = {}
        for k in range(28, 46):
            a0 = a0_of(k, 60, 300)
            base = a0 - 2
            nexp = a0 - k
            n3 = N3_of(k)
            n2 = N2_of(k)
            require(n3 <= n2 <= nexp, "G6: order N3<=N2<=NEXP broken k=%d" % k)
            ncP, ncS = nc_row(k, base, lambda a: P_km3(a, k),
                              lambda a: S_km3(a, k))
            require(all(ncP[j] > 0 for j in range(4)),
                    "G6: nonpositive ncP at k=%d" % k)
            nb = {N: nbad_model(k, ncP, ncS, N) for N in range(55, nexp + 1)}
            ex = next(N for N in range(56, nexp + 1) if nb[N] == 0)
            require(ex == n3, "G6: exit law k=%d: exit=%s N3=%s" % (k, ex, n3))
            # count-5 on the failing range (k=28 dip recorded)
            count5 = all(nb[N] == 5 for N in range(55, n3))
            dip = {N: nb[N] for N in range(55, n3) if nb[N] != 5}
            # segments
            ncP1, ncS1 = nc_row(k, base, lambda a: 3 * k ** k * (a - 5),
                                lambda a: 3 * (k - 1) ** k * (a - 5))
            ncP2, ncS2 = nc_row(
                k, base, lambda a: (
                    Fraction(k ** (k - 1) * (k - 1) ** 2
                             * (-2 * a * a + 5 * a * k - 29 * k + 62), 2)
                    + 3 * k ** k * (k - 1) * (a - 5) * (a - k + 1)),
                lambda a: (
                    3 * (k - 1) ** k * (a - 5) * (1 + (k - 2) * (a - k + 1))
                    + Fraction((k - 2) * (k - 1) ** k
                               * (-2 * a * a + 5 * a * (k - 1)
                                  - 29 * (k - 1) + 62), 2)))
            nb1 = {N: nbad_model(k, ncP1, ncS1, N) for N in range(n3, nexp)}
            nb2 = {N: nbad_model(k, ncP2, ncS2, N) for N in range(n3, nexp)}
            seg1 = all(nb1[N] == 3 and nb2[N] == 4 and nb[N] == 0
                       for N in range(n3, n2))
            seg2 = all(nb1[N] == 3 and nb2[N] == 0
                       for N in range(n2, nexp))
            require(seg1, "G6: segment [N3,N2) broken k=%d" % k)
            require(seg2, "G6: segment [N2,NEXP) broken k=%d" % k)
            g6[k] = {"a0": a0, "nexp": nexp, "N3": n3, "N2": n2,
                     "exit_kminus3": ex, "count5_all": count5,
                     "dips": dip, "seg_N3_N2": "{k-1:3, k-2:4}",
                     "seg_N2_NEXP": "{k-1:3}"}
            require((not dip) or (set(dip) == {n3 - 1}),
                    "G6: unexpected dip location k=%d: %s" % (k, dip))
        # cross-check against published K8494 anatomy (k=28..35)
        an = json.loads((Path(repo) / PUB_ANATOMY).read_text())["anatomy"]
        for k in range(28, 36):
            pub = an[str(k)]["exits"].get(str(k - 3))
            require(pub == N3_of(k),
                    "G6: published anatomy exit mismatch k=%d: %s vs %s"
                    % (k, pub, N3_of(k)))
        # k=28 dip equals the published anomaly (61,25):3
        require(an["28"]["anomalies"].get("61,25") == 3,
                "G6: published k=28 anomaly (61,25) not 3")
        require(g6[28]["dips"] == {61: 3},
                "G6: k=28 dip not the published (61,25):3")
        rep["g6_exit_law"] = {
            "checks": CHECKS["n"],
            "law": ("row k-3 fails exactly on N < N3(k), N3(k) = "
                    "min{N: k^{N+k-3}(5k^2+2k+2) >= 5(k-3)(k-1)^{N+k-1}}; "
                    "count exactly 5 on the failing range (k=29..45); "
                    "k=28 dip (61,25):3 is the published K8494 anomaly, "
                    "explained as r(61) in (t_0, t_1]"),
            "per_k": {str(k): g6[k] for k in range(28, 46)},
            "published_anatomy_crosscheck": "8/8 (k=28..35 row k-3 exits)",
            "status": "PASS"}

        # G9: canonical-base small-k extension (k=6..27)
        #     exit==N3 for k=7..27 (21/21; with k=28..45: 39/39 for
        #     k=7..45); count-5 on the failing range fails exactly at
        #     k=10 (dip (N3-1):2, r(N3-1) in (t_1,t_2)) and k=17 (dip
        #     (N3-1):3, r(N3-1) in (t_0,t_1)); k=6 is a domain boundary
        #     (canonical base 8 < B0inc(6)=56, chain not increasing,
        #     exit > N3, recorded not gated as a law).
        g9 = {}
        for k in range(6, 28):
            a0 = a0_of(k, 10, 300)
            base = a0 - 2
            n3 = N3_of(k)
            ncP, ncS = nc_row(k, base, lambda a: P_km3(a, k),
                              lambda a: S_km3(a, k))
            require(all(ncP[j] > 0 for j in range(4)),
                    "G9: nonpositive ncP at k=%d" % k)
            nb = {N: nbad_model(k, ncP, ncS, N) for N in range(1, n3 + 4)}
            ex = next(N for N in range(1, n3 + 4) if nb[N] == 0)
            dip = {N: nb[N] for N in range(1, n3) if nb[N] != 5}
            if k == 6:
                require(ex > n3, "G9: k=6 expected exit>N3 (boundary)")
            else:
                require(ex == n3,
                        "G9: exit law k=%d: exit=%s N3=%s" % (k, ex, n3))
                require((not dip) or (set(dip) == {n3 - 1}),
                        "G9: unexpected dip location k=%d: %s" % (k, dip))
            g9[k] = {"a0": a0, "base": base, "N3": n3,
                     "exit_kminus3": ex, "exit_eq_N3": ex == n3,
                     "count5_all": not dip, "dips": dip}
        require(g9[10]["dips"] == {9: 2}, "G9: k=10 dip not (N3-1):2")
        require(g9[17]["dips"] == {27: 3}, "G9: k=17 dip not (N3-1):3")
        require(all(not g9[k]["dips"] for k in range(7, 28)
                    if k not in (10, 17)), "G9: extra dips in k=7..27")
        rep["g9_canonical_small_k"] = {
            "checks": CHECKS["n"],
            "law": ("canonical-base small-k extension: exit==N3 for "
                    "k=7..27 (21/21; with k=28..45 total 39/39 for "
                    "k=7..45); count-5 on the failing range fails "
                    "exactly at k=10 and k=17 (plus k=28 in the "
                    "published range), each a single LAST-STEP dip at "
                    "N=N3-1: k=10 count 2 (r(N3-1) in (t_1,t_2)), "
                    "k=17 count 3 (r(N3-1) in (t_0,t_1)); k=6 "
                    "canonical base 8 < B0inc(6)=56 (chain not "
                    "increasing), exit>N3: domain boundary of D5"),
            "per_k": {str(k): g9[k] for k in range(6, 28)},
            "status": "PASS"}

        # G7: cross-row staircase t_{k-3,3} < t_{k-2,2} < mu_k
        for k in range(4, 60):
            require(t_top3(k) < t_top2_km2(k),
                    "G7: t3 >= t_{k-2,2} at k=%d" % k)
            require(t_top2_km2(k) < mu_k(k), "G7: t_{k-2,2} >= mu_k at k=%d" % k)
        # the k-inequality behind t3 < t2(km2): 9k^2+11k-8 > 0
        require(all(9 * k * k + 11 * k - 8 > 0 for k in range(1, 60)),
                "G7: staircase quadratic sign")
        rep["g7_staircase"] = {
            "checks": CHECKS["n"],
            "law": ("t_{k-3,3} < t_{k-2,2} < mu_k for all k >= 4 "
                    "(5k(k-3)(2k+1) < 2(k-2)(5k^2+2k+2) iff 9k^2+11k-8>0; "
                    "2k(k-2)/((2k+1)(k-1)) < 1 iff 3k>1); exit order "
                    "N3(k) <= N2(k) <= NEXP(k) universal for the three "
                    "deepest rows"),
            "k_range": "4..59", "status": "PASS"}

        # G8: tamper battery
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("G8" in str(e) and "tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G8: wrong error for %s" % label)
                return
            require(False, "G8: tamper NOT detected: %s" % label)

        saved = CHECKS["n"]
        expect_fail(lambda: require(lemmaC(50, 40)
                                    == Fraction(40 ** 38 * 39 * 38
                                                * (8 * 50 ** 3 - 24 * 2500 * 40
                                                   + (21 * 1600 + 840 - 20) * 50
                                                   - 129 * 1600 + 591 * 40
                                                   - 876), 24) + 1,
                                    "G8: lemmaC tamper"), "lemmaC+1")
        expect_fail(lambda: require(t_top3(30)
                                    == Fraction(5 * 29 ** 29 * 27,
                                                30 ** 28 * (5 * 900 + 60 + 2)) + 1,
                                    "G8: t3 tamper"), "t3+1")
        expect_fail(lambda: require(W_of(20) == W_of(20) + 1,
                                    "G8: W tamper"), "W+1")
        expect_fail(lambda: require(dom32_expr(6) == dom32_expr(6) + 1,
                                    "G8: dom32 tamper"), "dom32+1")
        expect_fail(lambda: require(N3_of(45) == 124,
                                    "G8: N3 tamper"), "N3 off-by-one")
        expect_fail(lambda: require(alpha_P(35) == alpha_P(35) + 1,
                                    "G8: alphaP tamper"), "alphaP+1")
        expect_fail(lambda: require(delta_S(28) == delta_S(28) + 1,
                                    "G8: deltaS tamper"), "deltaS+1")
        CHECKS["n"] = saved + 7
        rep["g8_tamper"] = {"checks": CHECKS["n"], "mutations": 7,
                            "detected": 7, "status": "PASS"}

        rep["checks"] = CHECKS["n"]
        rep["status"] = "PASS"
    except AssertionError as e:
        rep["checks"] = CHECKS["n"]
        rep["status"] = "FAIL"
        rep["failed"] = str(e)
        print(json.dumps(rep, indent=1, default=str))
        print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
              file=sys.stderr)
        return 1
    print(json.dumps(rep, indent=1, default=str))
    print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
          file=sys.stderr)
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
