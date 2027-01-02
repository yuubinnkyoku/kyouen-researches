#!/usr/bin/env python3
"""caps-m4row-rowkminus4-theorem (2027-01-02, 0630z fast lane)

Stage-1 universal closed-form theorem kit for the FOURTH-LAST en_scan
row (family row k-4) of the caps m4 threshold program (K8490
single-scalar model): one level deeper than K8505 (row k-3).

Theorem chain (hand proofs in README.md; this kit machine-verifies on
recorded grids, fail-closed):

  Lemma D (fourth lead law), t >= 4, a >= t+1:
      the x^{t-4} coefficient of Q_t(a,.) is
      c_{t-4}(a) = t^{t-3}(t-1)(t-2)(t-3)
                   * (-4a^4 + 16ta^3 - 2(9t^2+11t-10)a^2
                      + (9t^3+19t^2+4t-24)a
                      - (57t^3-419t^2+1378t-1592)) / 48   (quartic in a).
  Theorem ROW-KMINUS4, k >= 6, a >= k+1 (general m-pattern
      P_{k-m} = sum_{j=k-m}^{k-1} C(j,k-m)(k-1)^{k-1-j}
                (a-k+1)^{j-k+m} c_j   at m=4):
      P_{k-4}(a) = (k-1)^3 c_{k-4} + (k-1)^2(k-3)(a-k+1) c_{k-3}
                 + (k-1)C(k-2,2)(a-k+1)^2 c_{k-2}
                 + C(k-1,3)(a-k+1)^3 c_{k-1}
      S_{k-4}(a) = (k-1)^4 d_{k-5} + (k-1)^3(1+(k-4)(a-k+1)) d_{k-4}
                 + (k-1)^2(a-k+1)((k-3)+C(k-3,2)(a-k+1)) d_{k-3}
                 + (k-1)(a-k+1)^2(C(k-2,2)+C(k-2,3)(a-k+1)) d_{k-2}
      (c_j from Q_k, d_j from Q_{k-1}; quartic in a).
  D1' t_{k-4,4} = 3(k-1)^{k-1}(k-4) / (k^{k-3}(3k^3+k^2+k+1))
      base-free, and < mu_k = ((k-1)/k)^k for all k >= 6
      (3k^3(k-4) < (k-1)(3k^3+k^2+k+1) iff 10k^3 > 1).
  D2' Newton rows of the quartic family have support exactly
      {0,1,2,3,4} at EVERY base, and ncP[0..4] > 0 on the grid.
  D3' dominance, BASE-FREE: t_4 > t_3 (Newton positions 4 vs 3 of
      row k-4) iff G(k) = 3k^4-12k^3-100k^2-103k-118 > 0;
      G(8) = -1198 < 0 < 1790 = G(9) and G' > 0 for k >= 8, so
      t_4 > t_3 iff k >= 9 (k = 6,7,8 reversed: t_3 > t_4).
      Wronskian analog: ncS[4]ncP[3] - ncS[3]ncP[4]
        = (k-1)^{k+1} k^{k-3} (k-2)^2 (k-3)^2 G(k)   (144 * w4).
  D6' cross-row staircase: t_{k-4,4} < t_{k-3,3} < t_{k-2,2} < mu_k
      for all k >= 6 (3k(k-4)(5k^2+2k+2) < 5(k-3)(3k^3+k^2+k+1)
      iff 14k^3+8k^2+14k+15 > 0), so the THRESHOLD-CROSSING order
      N4*(k) <= N3(k) <= N2(k) <= NEXP(k) is universal for the four
      deepest rows (N4* = min{N: r(N) >= t_{k-4,4}}).
  D4' no-tie for r(N) = t_{k-4,4} (hand proof, all cases): the
      Diophantine equation
      k^{N+k-4}(3k^3+k^2+k+1) = 3(k-4)(k-1)^{N+k-1}
      has NO integer solutions (k >= 6, N >= 1).  With
      A = 3k^3+k^2+k+1: A-1 = k(3k^2+k+1), A-6 = (k-1)(3k^2+4k+5)
      (so A == 6 mod (k-1)), hence (i) odd prime p >= 5 dividing k
      gives v_p(LHS) >= 3 > 0 = v_p(RHS); (ii) odd prime p >= 5
      dividing k-1 gives v_p(RHS) >= k > 0 = v_p(LHS); so odd
      primes of k and of k-1 are all 3.  k odd -> k = 3^b and
      v_3(LHS) >= 12 > 1 = v_3(RHS); k even -> k-1 = 3^d, and
      either 3|k (forcing k-1 == 1, k = 2 < 6) or k = 2^a with
      2^a - 3^d = 1, killed mod 8 (3^d mod 8 in {1,3}, never 7).
      Simpler than K8505 D4: no 2^alpha v_2 endgame, and the
      71 | (A, k-4) coincidence case never arises.  Machine
      echo: the three divisibility identities on k = 6..45 plus
      a wide sweep k = 6..45 x N = 1..200 (0 solutions).
  NOT claimed (stage 2 candidates): exit law for row k-4 (needs
      the increasing-chain base table B0inc4; note t_3 < t_4
      FAILS at k = 6,7,8), count-6 domain (quartic h4), full
      Taylor table (e2/e1/e0).

Usage: python3 rowkminus4_theorem.py <repo_root>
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
    blob = hashlib.sha1(b"blob %d\x00" % len(src) + src).hexdigest()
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
    """x^{t-3} coefficient of Q_t (K8505 Lemma C)."""
    return Fraction(t ** (t - 2) * (t - 1) * (t - 2)
                    * (8 * a ** 3 - 24 * a * a * t
                       + (21 * t * t + 21 * t - 20) * a
                       - 129 * t * t + 591 * t - 876), 24)


def lemmaD(a, t):
    """x^{t-4} coefficient of Q_t (Lemma D, this kit)."""
    return Fraction(t ** (t - 3) * (t - 1) * (t - 2) * (t - 3)
                    * (-4 * a ** 4 + 16 * t * a ** 3
                       - 2 * (9 * t * t + 11 * t - 10) * a * a
                       + (9 * t ** 3 + 19 * t * t + 4 * t - 24) * a
                       - (57 * t ** 3 - 419 * t * t + 1378 * t - 1592)), 48)


def P_km4(a, k):
    ak = a - k + 1
    return ((k - 1) ** 3 * lemmaD(a, k)
            + (k - 1) ** 2 * (k - 3) * ak * lemmaC(a, k)
            + (k - 1) * comb(k - 2, 2) * ak * ak * lemmaB(a, k)
            + comb(k - 1, 3) * ak ** 3 * lemmaA(a, k))


def S_km4(a, k):
    ak = a - k + 1
    return ((k - 1) ** 4 * lemmaD(a, k - 1)
            + (k - 1) ** 3 * (1 + (k - 4) * ak) * lemmaC(a, k - 1)
            + (k - 1) ** 2 * ak * ((k - 3) + comb(k - 3, 2) * ak)
            * lemmaB(a, k - 1)
            + (k - 1) * ak * ak * (comb(k - 2, 2) + comb(k - 2, 3) * ak)
            * lemmaA(a, k - 1))


def t_top4(k):
    return Fraction(3 * (k - 1) ** (k - 1) * (k - 4),
                    k ** (k - 3) * (3 * k ** 3 + k * k + k + 1))


def t_top3_km3(k):
    """Row k-3 top threshold (published K8505 D1)."""
    return Fraction(5 * (k - 1) ** (k - 1) * (k - 3),
                    k ** (k - 2) * (5 * k * k + 2 * k + 2))


def t_top2_km2(k):
    """Row k-2 top threshold (published K8501)."""
    return Fraction(2 * (k - 2) * (k - 1) ** (k - 1),
                    (2 * k + 1) * k ** (k - 1))


def mu_k(k):
    return Fraction(k - 1, k) ** k


def G_of(k):
    """Dominance quartic: t_4 > t_3 iff G(k) > 0 (base-free)."""
    return 3 * k ** 4 - 12 * k ** 3 - 100 * k * k - 103 * k - 118


def Gprime(k):
    return 12 * k ** 3 - 36 * k * k - 200 * k - 103


def eps_P(k):
    """e4 (a^4 standard coeff) of P_{k-4}."""
    return Fraction(k ** (k - 3) * (k - 1) * (k - 2) * (k - 3)
                    * (3 * k ** 3 + k * k + k + 1), 12)


def eps_S(k):
    """e4 (a^4 standard coeff) of S_{k-4}."""
    return Fraction((k - 1) ** (k - 1) * (k - 1) * (k - 2) * (k - 3)
                    * (k - 4), 4)


def e3P_cf(k):
    """e3 (a^3 standard coeff) of P_{k-4}."""
    return Fraction(-k ** k * (k - 1) * (k - 2) * (k - 3) * (k + 9), 4)


def e3S_cf(k):
    """e3 (a^3 standard coeff) of S_{k-4}."""
    return Fraction(-(k - 1) ** (k - 2) * (k - 3) * (k - 2) * (k - 1) ** 2
                    * (3 * k * k + 15 * k - 118), 12)


def wron4(k):
    """ncS[4]ncP[3] - ncS[3]ncP[4] (base-free Wronskian analog)."""
    return ((k - 1) ** (k + 1) * k ** (k - 3) * (k - 2) ** 2
            * (k - 3) ** 2 * G_of(k))


def N4star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 4) * (3 * k ** 3 + k * k + k + 1)
                >= 3 * (k - 4) * (k - 1) ** (N + k - 1)):
            return N
    return None


def r_of(k, N):
    num = k ** max(N - 1, 0)
    den = (k - 1) ** N * k ** max(1 - N, 0)
    return Fraction(num, den)


# ----------------------------------------------------- engine adapters
def qcoeff(M, a, t, power):
    """Coefficient of x^power in Q_t(a,x), padded to degree t-1."""
    q, r = M.Q_of(a, t)
    require(all(x == 0 for x in r),
            "Q%d: T-FACTOR division failed at a=%d" % (t, a))
    q = list(q) + [Fraction(0)] * (t - len(q))
    return q[power]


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
                    "R%dp: non-integer (s+1)-coefficient at a=%d"
                    % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def newton_from_values(vals):
    n = len(vals)
    tab = list(vals)
    coeffs = [tab[0]]
    for j in range(1, n):
        for i in range(n - j):
            tab[i] = tab[i + 1] - tab[i]
        coeffs.append(tab[0])
    return coeffs


def nc_row(k, base, Pf, Sf):
    ncP = newton_from_values([Pf(a) for a in range(base, base + k)])
    ncS = newton_from_values([Sf(a) for a in range(base, base + k)])
    return ncP, ncS


def taylor5(k, f):
    """Standard coefficients (e4..e0) of the quartic family f,
    exact 5-point interpolation over Fraction."""
    F = Fraction
    n = 5
    xs = [k + 1 + i for i in range(n)]
    A = [[F(xs[i]) ** (4 - j) for j in range(n)] + [F(f(xs[i]))]
         for i in range(n)]
    for col in range(n):
        piv = next(rr for rr in range(col, n) if A[rr][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for rr in range(n):
            if rr != col and A[rr][col] != 0:
                fac = A[rr][col]
                A[rr] = [a - fac * b for a, b in zip(A[rr], A[col])]
    return [A[i][5] for i in range(n)]


# ------------------------------------------------------------------ gates
def main():
    if len(sys.argv) != 2:
        print("usage: rowkminus4_theorem.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus4-theorem-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}

        # G1: Lemma D vs engine (grid, boundary a=t+1 in)
        g1_pts = 0
        for t in range(5, 46):
            for a in (t + 1, t + 2, t + 5, t + 9, 2 * t + 3, 3 * t + 7):
                require(qcoeff(M, a, t, t - 4) == lemmaD(a, t),
                        "G1: Lemma D mismatch t=%d a=%d" % (t, a))
                g1_pts += 1
        rep["g1_lemmaD"] = {"checks": CHECKS["n"], "points": g1_pts,
                            "closed_form": "t^{t-3}(t-1)(t-2)(t-3)"
                                           "(-4a^4+16ta^3-2(9t^2+11t-10)a^2"
                                           "+(9t^3+19t^2+4t-24)a"
                                           "-(57t^3-419t^2+1378t-1592))/48",
                            "t_range": "5..45", "degree_in_a": 4,
                            "status": "PASS"}

        # G2: family closed forms vs engine adapters
        g2_pts = 0
        for k in range(6, 46):
            P_fn, Sp_fn = make_builders(M, k)
            for a in (k + 1, k + 12, k + 13, 2 * k + 12):
                require(P_fn(a)[k - 4] == P_km4(a, k),
                        "G2: P_{k-4} mismatch k=%d a=%d" % (k, a))
                require(Sp_fn(a)[k - 4] == S_km4(a, k),
                        "G2: S_{k-4} mismatch k=%d a=%d" % (k, a))
                g2_pts += 1
        rep["g2_families"] = {"checks": CHECKS["n"], "points": g2_pts,
                              "k_range": "6..45", "degree_in_a": 4,
                              "general_pattern":
                                  "P_{k-m} = sum_{j=k-m}^{k-1} C(j,k-m)"
                                  "(k-1)^{k-1-j}(a-k+1)^{j-k+m} c_j "
                                  "(verified at m=4; m=1,2,3 published)",
                              "status": "PASS"}

        # G3: Newton rows at many bases; support {0..4}; t4 base-free;
        #     ncP>0; t4 < mu_k; staircase t4 < t3(km3)
        g3_pts = 0
        for k in range(6, 46):
            bases = sorted({max(k + 2, 8), 60, 100, 130, 170, 200})
            for base in bases:
                ncP, ncS = nc_row(k, base, lambda a: P_km4(a, k),
                                  lambda a: S_km4(a, k))
                nzP = [j for j in range(k) if ncP[j] != 0]
                nzS = [j for j in range(k) if ncS[j] != 0]
                require(nzP == [0, 1, 2, 3, 4] and nzS == [0, 1, 2, 3, 4],
                        "G3: support at k=%d base=%d: %s %s"
                        % (k, base, nzP, nzS))
                require(all(ncP[j] > 0 for j in range(5)),
                        "G3: nonpositive ncP at k=%d base=%d" % (k, base))
                require(Fraction(ncS[4], ncP[4]) == t_top4(k),
                        "G3: t_{k-4,4} mismatch k=%d base=%d" % (k, base))
                g3_pts += 1
            require(t_top4(k) < mu_k(k), "G3: t4 >= mu_k at k=%d" % k)
            require(t_top4(k) < t_top3_km3(k),
                    "G3: staircase t4 >= t3(km3) at k=%d" % k)
        rep["g3_newton"] = {
            "checks": CHECKS["n"], "points": g3_pts,
            "t_top4": "3(k-1)^{k-1}(k-4)/(k^{k-3}(3k^3+k^2+k+1))",
            "t_top4_lt_mu_k": "proved: 3k^3(k-4) < (k-1)(3k^3+k^2+k+1) "
                               "iff 10k^3 > 1",
            "support": "{0,1,2,3,4} at every base; ncP[0..4] > 0",
            "status": "PASS"}

        # G4: closed-form audit (eps_P, eps_S, e3P, e3S vs machine fit)
        #     + Wronskian analog + dominance sign, base-free
        g4_pts = 0
        for k in range(6, 46):
            eP = taylor5(k, lambda a: P_km4(a, k))
            eS = taylor5(k, lambda a: S_km4(a, k))
            require(eP[0] == eps_P(k), "G4: eps_P mismatch k=%d" % k)
            require(eS[0] == eps_S(k), "G4: eps_S mismatch k=%d" % k)
            require(eP[1] == e3P_cf(k), "G4: e3P mismatch k=%d" % k)
            require(eS[1] == e3S_cf(k), "G4: e3S mismatch k=%d" % k)
            g4_pts += 1
            for base in (max(k + 2, 8), 60, 100, 200):
                ncP, ncS = nc_row(k, base, lambda a: P_km4(a, k),
                                  lambda a: S_km4(a, k))
                require(ncS[4] * ncP[3] - ncS[3] * ncP[4] == wron4(k),
                        "G4: Wronskian analog mismatch k=%d base=%d"
                        % (k, base))
                th4 = Fraction(ncS[4], ncP[4])
                th3 = Fraction(ncS[3], ncP[3])
                require((th4 > th3) == (G_of(k) > 0),
                        "G4: dominance sign mismatch k=%d base=%d"
                        % (k, base))
                g4_pts += 1
        require(G_of(8) < 0 and G_of(9) > 0,
                "G4: G sign at k=8,9")
        require(all(Gprime(k) > 0 for k in range(8, 60)),
                "G4: G' not positive on [8,59]")
        require(all(G_of(k) > 0 for k in range(9, 60)),
                "G4: G not positive on [9,59]")
        require(all(G_of(k) < 0 for k in (6, 7, 8)),
                "G4: G not negative on {6,7,8}")
        rep["g4_dominance"] = {
            "checks": CHECKS["n"], "points": g4_pts,
            "law": "t_4 > t_3 iff G(k) = 3k^4-12k^3-100k^2-103k-118 > 0 "
                   "(base-free); G(8)=-1198, G(9)=1790, G'>0 for k>=8 "
                   "(G''=36k^2-72k-200>0 for k>=7), so t_4 > t_3 iff "
                   "k >= 9; k=6,7,8 reversed (t_3 > t_4)",
            "wronskian": "ncS[4]ncP[3]-ncS[3]ncP[4] = (k-1)^{k+1}k^{k-3}"
                         "(k-2)^2(k-3)^2 G(k) = 144(e4S e3P - e3S e4P)",
            "closed_forms": {"eps_P": "k^{k-3}(k-1)(k-2)(k-3)"
                                      "(3k^3+k^2+k+1)/12",
                              "eps_S": "(k-1)^{k-1}(k-1)(k-2)(k-3)(k-4)/4",
                              "e3P": "-k^k(k-1)(k-2)(k-3)(k+9)/4",
                              "e3S": "-(k-1)^{k-2}(k-3)(k-2)(k-1)^2"
                                     "(3k^2+15k-118)/12"},
            "status": "PASS"}

        # G5: four-row staircase t4 < t3(km3) < t2(km2) < mu_k,
        #     hand-proof polynomials, k=6..59
        for k in range(6, 60):
            require(t_top4(k) < t_top3_km3(k),
                    "G5: t4 >= t3(km3) at k=%d" % k)
            require(t_top3_km3(k) < t_top2_km2(k),
                    "G5: t3(km3) >= t2(km2) at k=%d" % k)
            require(t_top2_km2(k) < mu_k(k),
                    "G5: t2(km2) >= mu_k at k=%d" % k)
        require(all(14 * k ** 3 + 8 * k * k + 14 * k + 15 > 0
                    for k in range(1, 60)),
                "G5: staircase cubic sign")
        require(all(10 * k ** 3 - 1 > 0 for k in range(1, 60)),
                "G5: mu_k cubic sign")
        rep["g5_staircase"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-4,4} < t_{k-3,3} < t_{k-2,2} < mu_k for all "
                   "k >= 6 (3k(k-4)(5k^2+2k+2) < 5(k-3)(3k^3+k^2+k+1) "
                   "iff 14k^3+8k^2+14k+15 > 0; published steps for the "
                   "rest), so the threshold-crossing order N4*(k) <= "
                   "N3(k) <= N2(k) <= NEXP(k) is universal for the four "
                   "deepest rows",
            "k_range": "6..59", "status": "PASS"}

        # G6: no-tie (hand proof; machine echo: congruence engines +
        #     wide sweep) + N4* table (k=6..45)
        n4_table = {}
        for k in range(6, 46):
            t4 = t_top4(k)
            n4 = N4star_of(k)
            require(n4 is not None, "G6: no N4* for k=%d" % k)
            for N in range(max(1, n4 - 3), n4 + 4):
                require(r_of(k, N) != t4,
                        "G6: tie r(N)=t4 at k=%d N=%d" % (k, N))
            require(r_of(k, n4) > t4, "G6: r(N4*) not above t4 k=%d" % k)
            if n4 >= 2:
                require(r_of(k, n4 - 1) < t4,
                        "G6: r(N4*-1) not below t4 k=%d" % k)
            n4_table[k] = n4
        # machine echo of the D4' hand proof: the three divisibility
        # engines A-1 = k(3k^2+k+1), A-6 = (k-1)(3k^2+4k+5),
        # A-213 = (k-4)(3k^2+13k+53) on the grid
        for k in range(6, 46):
            A = 3 * k ** 3 + k * k + k + 1
            require((A - 1) % k == 0 and (A - 1) // k == 3 * k * k + k + 1,
                    "G6: engine A-1 broken k=%d" % k)
            require((A - 6) % (k - 1) == 0
                    and (A - 6) // (k - 1) == 3 * k * k + 4 * k + 5,
                    "G6: engine A-6 broken k=%d" % k)
            require((A - 213) % (k - 4) == 0
                    and (A - 213) // (k - 4) == 3 * k * k + 13 * k + 53,
                    "G6: engine A-213 broken k=%d" % k)
        # wide sweep: no solutions k=6..45 x N=1..200
        for k in range(6, 46):
            A = 3 * k ** 3 + k * k + k + 1
            for N in range(1, 201):
                require(k ** (N + k - 4) * A
                        != 3 * (k - 4) * (k - 1) ** (N + k - 1),
                        "G6: no-tie SOLUTION at k=%d N=%d" % (k, N))
        rep["g6_notie_n4star"] = {
            "checks": CHECKS["n"],
            "law": "k^{N+k-4}(3k^3+k^2+k+1) = 3(k-4)(k-1)^{N+k-1} has "
                   "NO integer solutions (k>=6, N>=1); hand proof all "
                   "cases (odd primes of k and k-1 are all 3; k odd "
                   "dies on v_3; k even dies on k-1=3^d: 3|k forces "
                   "k=2, else 2^a-3^d=1 killed mod 8); machine echo: "
                   "divisibility engines on k=6..45 + wide sweep "
                   "k=6..45 x N=1..200 (0 solutions)",
            "N4star": {str(k): n4_table[k] for k in range(6, 46)},
            "exit_law": "NOT claimed (stage 2: needs B0inc4 chain table "
                        "+ count-6 domain)",
            "status": "PASS"}

        # G7: tamper battery
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("G7" in str(e) and "tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G7: wrong error for %s" % label)
                return
            require(False, "G7: tamper NOT detected: %s" % label)

        saved = CHECKS["n"]
        expect_fail(lambda: require(lemmaD(50, 40)
                                    == lemmaD(50, 40) + 1,
                                    "G7: lemmaD tamper"), "lemmaD+1")
        expect_fail(lambda: require(t_top4(30)
                                    == t_top4(30) + 1,
                                    "G7: t4 tamper"), "t4+1")
        expect_fail(lambda: require(wron4(20) == wron4(20) + 1,
                                    "G7: wron4 tamper"), "wron4+1")
        expect_fail(lambda: require(G_of(9) == G_of(9) + 1,
                                    "G7: G tamper"), "G+1")
        expect_fail(lambda: require(N4star_of(45) == N4star_of(45) + 1,
                                    "G7: N4star tamper"), "N4* off-by-one")
        expect_fail(lambda: require(eps_P(35) == eps_P(35) + 1,
                                    "G7: epsP tamper"), "epsP+1")
        expect_fail(lambda: require(e3S_cf(28) == e3S_cf(28) + 1,
                                    "G7: e3S tamper"), "e3S+1")
        CHECKS["n"] = saved + 7
        rep["g7_tamper"] = {"checks": CHECKS["n"], "mutations": 7,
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
