#!/usr/bin/env python3
"""caps-m4row-rowkminus1-theorem (2027-01-02, 0545z fast lane)

Universal closed-form theorem for the LAST en_scan row (family row k-1)
of the caps m4 threshold program (K8490 model), closing the K8496
next-candidate #1 ("tie identity t_{k-1,0}==t_{k-1,1} for all k") and
explaining, universally, five published finite observations:

  * the tie identity t_{k-1,0} == t_{k-1,1} (K8496 F3, 8/8 kits;
    K8498 11/11; K8499 12/12; every prelim log k=36..44),
  * its base-invariance (K8498 14/14 bases, K8499 15/15),
  * the prefix support law (k+1)-i at i=k-1 (exactly 2 nonzero ncP
    positions {0,1}; K8491/K8492/K8495),
  * the row k-1 exit = NEXP = a0(k)-k with count exactly 3 on the
    whole failing range (K8494 anatomy 8/8 kits; terminal 3-runs of
    the k=38..44 prelim logs),
  * the structure of THRESH-FLIP itself: cond1/cond2 of the a0(k)
    definition are EXACTLY the row k-1 fail/pass pair at
    N = a0(k)-k-1 / N = a0(k)-k.

Theorem chain (all universal, hand proof + machine verification):

  Lemma A (lead law).  For all integers a >= 6, 1 <= t <= a-1:
  NumL(a,t) (the published numerator polynomial, degree a-1 in its
  variable) has x^a-coefficient 0 and x^{a-1}-coefficient exactly
  3*t^a*(a-5); W(a,t) = prod_{m=0}^{a-t-1}(t*x - m) has degree a-t
  and lead t^(a-t).  Hence, whenever the T-FACTOR division is exact
  (Lemma DIV-UNIV, K8423: W | NumL for ALL a >= 2, 1 <= t <= a-1),
  the quotient satisfies  lead(Q_t(a,.)) = 3*t^t*(a-5).
  [Published finite pins: lead(Q_31)=3*31^31*(a-5), lead(Q_35)=
  3*35^35*(a-5) in the T31/T35 kit G1 gates.]

  Theorem ROW-KMINUS1.  For all integers k >= 3 (k >= 2 for the
  algebra; k >= 3 kills the exact-tie degeneracy) and a >= k+1:
     P_{k-1}(a)  = 3*k^k*(a-5)
     S_{k-1}(a)  = 3*(k-1)^k*(a-5)
  where P_i/S_i are the s-coefficient families of the S-side
  convention objects R_k(a,s) = (k-1)^(k-1) Q_k(a,(a-(k-1)+s)/(k-1))
  and R'_{k-1}(a,s) = (k-1)^(k-1)(s+1) Q_{k-1}(a,(a-(k-1)+s)/(k-1)).

  Corollaries (universal, all k >= 3):
   C1  S_{k-1} = mu_k * P_{k-1} with mu_k = ((k-1)/k)^k; the two
       Newton threshold positions of row k-1 coincide at EVERY base
       B >= 6:  t_{k-1,0} = t_{k-1,1} = ((k-1)/k)^k  (base-free).
   C2  ncP[k-1] = [3k^k(B-5), 3k^k, 0, ..., 0] and ncS[k-1] =
       [3(k-1)^k(B-5), 3(k-1)^k, 0, ..., 0] at every base B >= 6:
       exactly 2 nonzero positions (prefix support law at i = k-1).
   C3  Row k-1 fails (nbad = 3, both positions, j=0 double-counted
       by the s_0 <= 0 rule) iff  k^(N+k-1) < (k-1)^(N+k), and
       passes (nbad = 0) iff k^(N+k-1) > (k-1)^(N+k).  The exact
       equality has NO integer solutions for k >= 3 (gcd lemma).
   C4  With a0(k) = min{A: k^(A-2) <= (k-1)^(A-1) and (k-1)^A <
       k^(A-1)} (THRESH-FLIP): cond1(a0) <=> row k-1 fails at
       N = a0-k-1, cond2(a0) <=> row k-1 passes at N = a0-k.
       Hence row k-1 fails exactly on N <= a0(k)-k-1 = NEXP-1 and
       exits (first pass) exactly at NEXP = a0(k)-k, at EVERY base
       B >= 6 (base-invariant verdicts).  The row's count is
       exactly 3 on its whole failing range.
   C5  a0(k) = min{A: k^(A-1) > (k-1)^A} (the first THRESH-FLIP
       condition is implied by minimality of the second).

Run (fail-closed, exit 1 on any mismatch):

  python3 rowkminus1_theorem.py <repo_root>

<repo_root> must contain the published t35 script and the published
K8494 anatomy json at their repo paths (repo-mirroring layout; both
pinned by git blob SHA).  The report json goes to stdout, the STATUS
line to stderr.  Clean rerun is byte-identical.
"""

import sys, os, json, hashlib, importlib.util
from fractions import Fraction
from math import comb

PUB_T35 = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_ENTRANS = "research/experiments/caps-m4row-entrans-20270102/output/entrans_verification.json"
BLOB_SHA_ENTRANS = "707dcae7c20fc444e334ec12e0a68f2faa3127e9"

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def blob_sha1(path):
    b = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()


_QCACHE = {}


def Q_cached(M, a, t):
    key = (a, t)
    if key not in _QCACHE:
        _QCACHE[key] = M.Q_of(a, t)
    return _QCACHE[key]


# --------------------------------------------------------------- engine
def pmul_ind(p, q):
    """Independent polynomial multiply (coefficient lists, low->high)."""
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        if c:
            for j, d in enumerate(q):
                out[i + j] += c * d
    return out


def padd_ind(p, q):
    n = max(len(p), len(q))
    out = [Fraction(0)] * n
    for i, c in enumerate(p):
        out[i] += c
    for i, c in enumerate(q):
        out[i] += c
    return out


def pscale_ind(p, s):
    return [Fraction(c) * s for c in p]


def lin(b, c):
    return [Fraction(c), Fraction(b)]


def prod_ind(factors):
    r = [Fraction(1)]
    for f in factors:
        r = pmul_ind(r, f)
    return r


def indep_numl_raw(a, t):
    """Independent NumL(a,t) with FULL length (no trimming): the x^a
    cancellation and the x^{a-1} lead are read off this list."""
    pr_N4 = prod_ind([lin(t, t - j) for j in range(4, a)])
    pr_N1 = prod_ind([lin(t, t - j) for j in range(1, a)])
    pr_tv4 = prod_ind([lin(t, -i) for i in range(0, 4)])
    pr_tv3 = prod_ind([lin(t, -i) for i in range(0, 3)])
    pr_tva = prod_ind([lin(t, -i) for i in range(0, a)])
    pr_tvm = prod_ind([lin(t, -i) for i in range(0, a - 1)])
    t1 = pmul_ind(pr_N4, pr_tv4)
    t2 = pmul_ind(pscale_ind(pr_N4, (t - 1) * t), pr_tv3)
    t3 = pmul_ind(lin(t, 0), pr_N1)
    t4 = pscale_ind(pr_N1, (t - a) * t)   # lin(0,(t-a)t) is the constant
    t5 = pr_tva
    t6 = pscale_ind(pr_tvm, (t - 1) * t)
    s = padd_ind(padd_ind(pscale_ind(t1, 4), pscale_ind(t2, 2)),
                 padd_ind(pscale_ind(t3, -2),
                          padd_ind(pscale_ind(t4, -1),
                                   padd_ind(pscale_ind(t5, -2),
                                            pscale_ind(t6, -1)))))
    return s


def indep_w_raw(a, t):
    if a <= t:
        return [Fraction(1)]
    return prod_ind([lin(t, -m) for m in range(0, a - t)])


def pdivmod_ind(num, den):
    num = [Fraction(x) for x in num]
    den = [Fraction(x) for x in den]
    assert den[-1] != 0
    if len(num) < len(den):
        return [Fraction(0)], num
    q = [Fraction(0)] * (len(num) - len(den) + 1)
    r = num[:]
    lead = den[-1]
    for i in range(len(num) - len(den), -1, -1):
        c = r[i + len(den) - 1] / lead
        if c:
            q[i] = c
            for j in range(len(den)):
                r[i + j] -= c * den[j]
    while q and q[-1] == 0:
        q.pop()
    while r and r[-1] == 0:
        r.pop()
    return (q if q else [Fraction(0)]), (r if r else [Fraction(0)])


def trim_ind(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p if p else [Fraction(0)]


# --------------------------------------------------------------- a0
def a0_of(k, lo, hi):
    """Published THRESH-FLIP scan with require()-checked minimality."""
    def ok(A):
        return (k ** (A - 2) <= (k - 1) ** (A - 1)
                and (k - 1) ** A < k ** (A - 1))
    first = None
    for A in range(lo, hi + 1):
        if ok(A):
            first = A
            break
    require(first is not None, "a0(%d) not found in window" % k)
    for A in range(lo, first):
        require(not ok(A), "a0(%d) minimality broken at A=%d" % (k, A))
    return first


def a0_onecond(k):
    """min{A: k^(A-1) > (k-1)^A} (C5)."""
    A = 2
    while not (k ** (A - 1) > (k - 1) ** A):
        A += 1
    return A


# ---------------------------------------------------- construction (module)
def P_row(M, k, a):
    div = k - 1
    q, r = Q_cached(M, a, k)
    require(all(x == 0 for x in r),
            "T-FACTOR division failed at a=%d k=%d" % (a, k))
    cs = M.subst_lin(q, a - div, div, div)
    for x in cs:
        require(x.denominator == 1,
                "non-integer P s-coefficient at a=%d k=%d" % (a, k))
    return [int(x) for x in cs]


def S_row(M, k, a):
    div = k - 1
    q, r = Q_cached(M, a, k - 1)
    require(all(x == 0 for x in r),
            "T-FACTOR t=k-1 division failed at a=%d k=%d" % (a, k))
    cs = M.subst_lin(q, a - div, div, div)
    out = [Fraction(0)] * k
    for i, c in enumerate(cs):
        out[i] += c
        out[i + 1] += c
    for x in out:
        require(x.denominator == 1,
                "non-integer S s-coefficient at a=%d k=%d" % (a, k))
    return [int(x) for x in out]


def newton_from_values(vals):
    n = len(vals)
    tab = list(vals)
    coeffs = [tab[0]]
    for j in range(1, n):
        for i in range(n - j):
            tab[i] = tab[i + 1] - tab[i]
        coeffs.append(tab[0])
    return coeffs


def nbad_of(nc):
    return sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)


# ------------------------------------------------------------------ gates
def gate_p0(repo, rep):
    sp = os.path.join(repo, PUB_T35)
    require(os.path.exists(sp), "P0: published t35 script missing")
    require(blob_sha1(sp) == BLOB_SHA_T35,
            "P0: published t35 script blob sha mismatch")
    spec = importlib.util.spec_from_file_location("t35mod_pub", sp)
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    # light published-engine regression pins (from the t35 kit G1)
    for a in (6, 12, 20, 29):
        for v in (0, 3, 9):
            require(M.NumL_a(a, 0, v) == 0,
                    "P0: NumL(0) nonzero a=%d v=%d" % (a, v))
    for a in (6, 15, 23):
        for v in (0, 7, 22):
            t1v = 3 * (a - 5)
            for i in range(0, a - 1):
                t1v *= (v - i)
            require(M.NumL_a(a, 1, v) == t1v,
                    "P0: T1 form a=%d v=%d" % (a, v))
    for a in (40, 55, 71):
        q, r = M.Q_of(a, 35)
        require(all(x == 0 for x in r), "P0: Q35 inexact at a=%d" % a)
        require(len(q) == 35, "P0: Q35 degree at a=%d" % a)
        require(q[34] == 3 * 35 ** 35 * (a - 5),
                "P0: Q35 lead at a=%d" % a)
    jp = os.path.join(repo, PUB_ENTRANS)
    require(os.path.exists(jp), "P0: published entrans json missing")
    require(blob_sha1(jp) == BLOB_SHA_ENTRANS,
            "P0: published entrans json blob sha mismatch")
    an = json.load(open(jp))
    require(an.get("status") == "ALL PASS", "P0: entrans json not ALL PASS")
    rep["P0_provenance"] = {
        "t35_blob_sha": BLOB_SHA_T35, "entrans_blob_sha": BLOB_SHA_ENTRANS,
        "regression_pins": "NumL(0)=0 x12, T1 form x9, Q35 lead x3",
        "status": "PASS"}
    return M, an


def gate_g1(M, rep):
    """Lemma A: lead law on a grid + structural decomposition check."""
    npts = 0
    for t in range(1, 46):
        for a in range(max(t + 1, 6), min(2 * t + 13, t + 16)):
            npts += 1
            raw = indep_numl_raw(a, t)
            require(len(raw) == a + 1,
                    "G1: indep NumL length a=%d t=%d" % (a, t))
            require(raw[a] == 0,
                    "G1: x^a coefficient nonzero a=%d t=%d" % (a, t))
            require(raw[a - 1] == 3 * t ** a * (a - 5),
                    "G1: lead NumL a=%d t=%d" % (a, t))
            # cross-check against the published module (trimmed equality)
            mod_num = [Fraction(x) for x in M.NumL_poly(a, t)]
            require(trim_ind(raw) == trim_ind(mod_num),
                    "G1: indep NumL != module NumL a=%d t=%d" % (a, t))
            Wraw = indep_w_raw(a, t)
            require(len(Wraw) - 1 == a - t and Wraw[-1] == t ** (a - t),
                    "G1: W structure a=%d t=%d" % (a, t))
            require([Fraction(x) for x in M.W_poly(a, t)] == trim_ind(Wraw),
                    "G1: indep W != module W a=%d t=%d" % (a, t))
            q, r = Q_cached(M, a, t)
            require(all(x == 0 for x in r),
                    "G1: division inexact a=%d t=%d" % (a, t))
            require(len(q) == t and q[-1] == 3 * t ** t * (a - 5),
                    "G1: lead Q a=%d t=%d" % (a, t))
            qi, ri = pdivmod_ind(raw, Wraw)
            require(all(x == 0 for x in ri),
                    "G1: indep division inexact a=%d t=%d" % (a, t))
            require([Fraction(x) for x in q] == trim_ind(qi),
                    "G1: indep Q != module Q a=%d t=%d" % (a, t))
            # structural decomposition of the x^{a-1} coefficient:
            # each term's contribution via e_1 of its b-list
            e1_b1 = sum(Fraction(t - j) for j in range(4, a)) + sum(Fraction(-i) for i in range(0, 4))
            e1_b3 = sum(Fraction(t - j) for j in range(1, a))
            e1_b5 = sum(Fraction(-i) for i in range(0, a))
            t1 = pmul_ind(prod_ind([lin(t, t - j) for j in range(4, a)]),
                          prod_ind([lin(t, -i) for i in range(0, 4)]))
            t3 = pmul_ind(lin(t, 0), prod_ind([lin(t, t - j) for j in range(1, a)]))
            t5 = prod_ind([lin(t, -i) for i in range(0, a)])
            require(t1[a - 1] == t ** (a - 1) * e1_b1,
                    "G1: t1 e1 structure a=%d t=%d" % (a, t))
            require(t3[a - 1] == t ** (a - 1) * e1_b3,
                    "G1: t3 e1 structure a=%d t=%d" % (a, t))
            require(t5[a - 1] == t ** (a - 1) * e1_b5,
                    "G1: t5 e1 structure a=%d t=%d" % (a, t))
            # hand-proof bracket identity, numerically per point:
            # 4 e1(b1) - 2 e1(b3) - 2 e1(b5) + t(a-1) == 3 t (a-5)
            require(4 * e1_b1 - 2 * e1_b3 - 2 * e1_b5 + t * (a - 1)
                    == 3 * t * (a - 5),
                    "G1: bracket identity a=%d t=%d" % (a, t))
            # e_1 closed forms (Faulhaber) used in the hand proof
            require(e1_b1 == Fraction((a - 4) * t, 1) - Fraction(a * (a - 1), 2),
                    "G1: e1(b1) closed form a=%d t=%d" % (a, t))
            require(e1_b3 == Fraction((a - 1) * t, 1) - Fraction(a * (a - 1), 2),
                    "G1: e1(b3) closed form a=%d t=%d" % (a, t))
            require(e1_b5 == Fraction(-a * (a - 1), 2),
                    "G1: e1(b5) closed form a=%d t=%d" % (a, t))
    rep["G1_lead_law"] = {
        "grid": "t=1..45, a in [max(t+1,6), min(2t+12, t+15)]",
        "points": npts,
        "lead_numl": "3*t^a*(a-5)", "lead_w": "t^(a-t)",
        "lead_q": "3*t^t*(a-5)",
        "division_exact": "all grid points (K8423 DIV-UNIV is the "
                          "universal ground; here machine-checked)",
        "status": "PASS"}
    return npts


def gate_g2(M, rep):
    """Theorem ROW-KMINUS1 closed forms + s-degree structure."""
    npts = 0
    for k in range(3, 46):
        a0 = a0_of(k, 2, 4 * k + 40)
        grid = sorted(set([k + 1, k + 2, k + 6, a0 - 2, a0 - 1, a0]
                          + list(range(k + 12, 2 * k + 13, 2))))
        for a in grid:
            if a <= k or a == 5:
                continue
            npts += 1
            Pv = P_row(M, k, a)
            Sv = S_row(M, k, a)
            require(len(Pv) == k and len(Sv) == k,
                    "G2: s-list shape k=%d a=%d" % (k, a))
            require(Pv[k - 1] == 3 * k ** k * (a - 5),
                    "G2: P closed form k=%d a=%d" % (k, a))
            require(Sv[k - 1] == 3 * (k - 1) ** k * (a - 5),
                    "G2: S closed form k=%d a=%d" % (k, a))
            # s^{k-1}-extraction algebra: P_{k-1} = lead(Q_k),
            # S_{k-1} = (k-1) * lead(Q_{k-1})
            qk, _ = Q_cached(M, a, k)
            qkm, _ = Q_cached(M, a, k - 1)
            require(Pv[k - 1] == int(qk[-1]),
                    "G2: P top = lead Q_k k=%d a=%d" % (k, a))
            require(Sv[k - 1] == (k - 1) * int(qkm[-1]),
                    "G2: S top = (k-1) lead Q_{k-1} k=%d a=%d" % (k, a))
    rep["G2_closed_forms"] = {
        "k_range": "3..45", "points": npts,
        "P_kminus1": "3*k^k*(a-5)", "S_kminus1": "3*(k-1)^k*(a-5)",
        "status": "PASS"}
    return npts


def gate_g3(M, rep):
    """Newton rows, tie identity with exact value, base sweep."""
    bases_used = {}
    for k in range(28, 46):
        a0 = a0_of(k, 2, 4 * k + 40)
        B = a0 - 2
        bases = sorted(set([B, 89, 100, B - 15, B + 15, B + 30, 200]))
        bases = [b for b in bases if b >= 6 and b > k]
        lam = Fraction((k - 1) ** k, k ** k)
        for b in bases:
            valsP = [P_row(M, k, a)[k - 1] for a in range(b, b + k)]
            valsS = [S_row(M, k, a)[k - 1] for a in range(b, b + k)]
            ncP = newton_from_values(valsP)
            ncS = newton_from_values(valsS)
            require(ncP == [3 * k ** k * (b - 5), 3 * k ** k] + [0] * (k - 2),
                    "G3: ncP closed form k=%d base=%d" % (k, b))
            require(ncS == [3 * (k - 1) ** k * (b - 5), 3 * (k - 1) ** k] + [0] * (k - 2),
                    "G3: ncS closed form k=%d base=%d" % (k, b))
            t0 = Fraction(ncS[0], ncP[0])
            t1 = Fraction(ncS[1], ncP[1])
            require(t0 == t1, "G3: tie identity k=%d base=%d" % (k, b))
            require(t0 == lam,
                    "G3: tie value k=%d base=%d" % (k, b))
            bases_used.setdefault(k, []).append(b)
        # prefix support: exactly 2 nonzero ncP positions at canonical base
        require(sum(1 for c in ncP if c != 0) == 2,
                "G3: prefix support k=%d" % k)
    rep["G3_tie_identity"] = {
        "k_range": "28..45", "bases_per_k": "canonical a0-2 plus 89,100,"
        "a0-17,a0+13,a0+28,200 (deduped, >=6, >k)",
        "tie_value": "((k-1)/k)^k (exact Fraction, base-free)",
        "ncP_row": "[3k^k(B-5), 3k^k, 0...]",
        "ncS_row": "[3(k-1)^k(B-5), 3(k-1)^k, 0...]",
        "status": "PASS"}
    return bases_used


def gate_g4(M, rep):
    """Failure-set law (two paths) + boundary equivalence + no-tie + C5."""
    summary = {}
    for k in range(28, 46):
        a0 = a0_of(k, 2, 4 * k + 40)
        B = a0 - 2
        NEXP = a0 - k
        # no-tie lemma on the relevant M window
        for Mx in range(k + 1, a0 + 4):
            require(k ** (Mx - 1) != (k - 1) ** Mx,
                    "G4: exact tie k=%d M=%d" % (k, Mx))
        # C5: one-condition form
        require(a0 == a0_onecond(k),
                "G4: a0 one-condition form k=%d" % k)
        # boundary equivalence: cond1(a0) <=> fail at NEXP-1,
        # cond2(a0) <=> pass at NEXP
        require((k ** (a0 - 2) <= (k - 1) ** (a0 - 1)) ==
                (k ** (NEXP - 1 + k - 1) < (k - 1) ** (NEXP - 1 + k)),
                "G4: cond1<->fail@NEXP-1 k=%d" % k)
        require(((k - 1) ** a0 < k ** (a0 - 1)) ==
                (k ** (NEXP + k - 1) > (k - 1) ** (NEXP + k)),
                "G4: cond2<->pass@NEXP k=%d" % k)
        # two-path failure-set law on the window
        pB, p1 = 3 * k ** k * (B - 5), 3 * k ** k
        sB, s1 = 3 * (k - 1) ** k * (B - 5), 3 * (k - 1) ** k
        Pvals = [P_row(M, k, a)[k - 1] for a in range(B, B + k)]
        Svals = [S_row(M, k, a)[k - 1] for a in range(B, B + k)]
        require(Pvals[0] == pB and Pvals[1] - Pvals[0] == p1,
                "G4: Pvals consistency k=%d" % k)
        for N in range(55, NEXP + 1):
            r = Fraction(k ** (N - 1), (k - 1) ** N)
            s0v = r * pB - sB
            s1v = r * p1 - s1
            nbad_model = (1 if s0v < 0 else 0) + (1 if s1v < 0 else 0) \
                + (1 if s0v <= 0 else 0)
            expect = 3 if N <= NEXP - 1 else 0
            require(nbad_model == expect,
                    "G4: model nbad k=%d N=%d" % (k, N))
            # direct path: Newton coefficients of the E-values
            kN = k ** N
            km = k * (k - 1) ** N
            ev = [kN * p - km * s for p, s in zip(Pvals, Svals)]
            nc = newton_from_values(ev)
            require(nbad_of(nc) == expect,
                    "G4: direct nbad k=%d N=%d" % (k, N))
        summary[k] = {"a0": a0, "nexp": NEXP,
                     "row_kminus1": "count 3 on N=55..%d, pass at %d"
                                   % (NEXP - 1, NEXP)}
    rep["G4_failure_set_law"] = {
        "k_range": "28..45", "law": "row k-1 fails (nbad=3) iff "
        "k^(N+k-1) < (k-1)^(N+k); fails exactly on N <= a0(k)-k-1, "
        "exits at NEXP = a0(k)-k; count exactly 3 throughout",
        "no_tie_lemma": "k^(M-1) = (k-1)^M has no solutions k>=3 "
        "(gcd hand proof; machine-checked M in [k+1, a0+3])",
        "a0_one_condition": "a0(k) = min{A: k^(A-1) > (k-1)^A} "
        "(machine-checked k=28..45)",
        "per_k": summary, "status": "PASS"}
    # small-k no-tie + C5 extension
    for k in range(3, 28):
        a0 = a0_of(k, 2, 4 * k + 40)
        require(a0 == a0_onecond(k), "G4: C5 small k=%d" % k)
        for Mx in range(k + 1, a0 + 3):
            require(k ** (Mx - 1) != (k - 1) ** Mx,
                    "G4: small-k tie k=%d M=%d" % (k, Mx))
    rep["G4_failure_set_law"]["small_k_extension"] = \
        "no-tie + C5 machine-checked k=3..27"


def gate_g5(an, rep):
    """Cross-validation against published data."""
    # K8494 anatomy: row k-1 exit == NEXP for all 8 published kits
    per_k = {}
    for kk, e in sorted(an["anatomy"].items(), key=lambda x: int(x[0])):
        k = int(kk)
        row = str(k - 1)
        ex = e["exits"].get(row)
        require(ex == e["nexp"],
                "G5: anatomy row k-1 exit k=%d" % k)
        a0 = a0_of(k, 2, 4 * k + 40)
        require(e["nexp"] == a0 - k,
                "G5: anatomy nexp == a0-k k=%d" % k)
        require(e["a0"] == a0, "G5: anatomy a0 k=%d" % k)
        per_k[k] = {"row_kminus1_exit": ex, "nexp": e["nexp"]}
    # prelim-log literals (published terminal runs, k=41 and k=44)
    # k=41 (commit 3742df3fb): row 40 count 3 at N=105..109, exit 110
    a041 = a0_of(41, 43, 204)
    require(a041 - 41 == 110 and 109 == a041 - 41 - 1,
            "G5: k=41 terminal run end")
    # k=44 (commit 27c1b0fb1): row 43 count 3 at N=117..120, exit 121
    a044 = a0_of(44, 46, 216)
    require(a044 - 44 == 121 and 120 == a044 - 44 - 1,
            "G5: k=44 terminal run end")
    rep["G5_published_cross_validation"] = {
        "k8494_anatomy": "row k-1 exit == NEXP == a0(k)-k, 8/8 kits "
                         "(k=28..35), blob-SHA-pinned json",
        "prelim_literals": {
            "k41": "terminal run [105,109] ends at NEXP-1=109 "
                   "(commit 3742df3fb)",
            "k44": "terminal run [117,120] ends at NEXP-1=120 "
                   "(commit 27c1b0fb1)"},
        "per_k": per_k, "status": "PASS"}


def gate_g6(rep):
    """Tamper battery: each trial must flip a literal and be caught."""
    def trial(name, fn):
        try:
            fn()
        except AssertionError:
            rep.setdefault("G6_tamper", {})[name] = "detected"
            return
        raise AssertionError("G6: tamper NOT detected: " + name)

    k, a = 12, 40
    # 1: P closed form off-by-one on the root
    def t1():
        require(3 * k ** k * (a - 4) == P_row_g6(k, a), "x")
    # 2: S closed form wrong power
    def t2():
        require(3 * (k - 1) ** (k + 1) * (a - 5) == S_row_g6(k, a), "x")
    # 3: tie value wrong exponent
    def t3():
        require(Fraction((k - 1) ** (k - 1), k ** k) ==
                Fraction((k - 1) ** k, k ** k), "x")
    # 4: failure law off-by-one (fails through NEXP)
    def t4():
        a0 = a0_of(k, 2, 4 * k + 40)
        NEXP = a0 - k
        require(k ** (NEXP + k - 1) < (k - 1) ** (NEXP + k), "x")
    # 5: no-tie tampered (assert an exact tie exists -> must be caught)
    def t5():
        require(any(k ** (Mx - 1) == (k - 1) ** Mx
                    for Mx in range(k + 1, a0_of(k, 2, 4 * k + 40) + 3)),
                "x")
    # 6: anatomy exit flipped
    def t6():
        an = {"anatomy": {"28": {"exits": {"27": 63}, "nexp": 64,
                                 "a0": 92}}}
        e = an["anatomy"]["28"]
        require(e["exits"]["27"] == e["nexp"], "x")
    # 7: bracket identity flipped
    def t7():
        e1_b1 = Fraction((a - 4) * k) - Fraction(a * (a - 1), 2)
        e1_b3 = Fraction((a - 1) * k) - Fraction(a * (a - 1), 2)
        e1_b5 = Fraction(-a * (a - 1), 2)
        require(4 * e1_b1 - 2 * e1_b3 - 2 * e1_b5 + k * (a - 1)
                == 3 * k * (a - 4), "x")
    for name, fn in [("P_root_off_by_one", t1), ("S_wrong_power", t2),
                     ("tie_wrong_exponent", t3), ("failure_off_by_one", t4),
                     ("no_tie_fake", t5), ("anatomy_exit_flip", t6),
                     ("bracket_flip", t7)]:
        trial(name, fn)
    rep["G6_tamper"]["status"] = "PASS (7/7 detected)"


# module-level construction shims for tamper trials (fresh module not
# needed: reuse the same math through the independent engine)
def P_row_g6(k, a):
    raw = indep_numl_raw(a, k)
    W = indep_w_raw(a, k)
    q, r = pdivmod_ind(raw, W)
    require(all(x == 0 for x in r), "div")
    # s^{k-1} coefficient of (k-1)^(k-1) Q_k(a,(a-k+1+s)/(k-1)):
    # top v-coefficient only (div - j = 0 at j = k-1)
    return int(q[-1])


def S_row_g6(k, a):
    raw = indep_numl_raw(a, k - 1)
    W = indep_w_raw(a, k - 1)
    q, r = pdivmod_ind(raw, W)
    require(all(x == 0 for x in r), "div")
    return (k - 1) * int(q[-1])


def main():
    if len(sys.argv) != 2:
        print("usage: rowkminus1_theorem.py <repo_root>", file=sys.stderr)
        return 1
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus1-theorem-20270102",
           "theorem": "ROW-KMINUS1 universal closed form"}
    M, an = gate_p0(repo, rep)
    gate_g1(M, rep)
    gate_g2(M, rep)
    gate_g3(M, rep)
    gate_g4(M, rep)
    gate_g5(an, rep)
    gate_g6(rep)
    rep["status"] = "PASS"
    rep["checks"] = CHECKS["n"]
    rep["limits"] = (
        "Universal claims: Lemma A (lead law), Theorem ROW-KMINUS1 and "
        "corollaries C1-C5 are hand-proved for all integers in the stated "
        "domains (a >= 6, 1 <= t <= a-1; k >= 3, a >= k+1; base B >= 6); "
        "the kit machine-verifies them on the recorded grids and "
        "cross-checks the published finite observations. The exactness of "
        "the T-FACTOR division for ALL a >= 2 is Lemma DIV-UNIV of K8423 "
        "(proved there); this kit re-verifies it on its grid. The "
        "table-level first-pass law (ALL rows pass at NEXP) is NOT "
        "claimed here: only the row k-1 side is universal; other rows' "
        "exits remain finite observations.")
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS %d checks" % CHECKS["n"], file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
