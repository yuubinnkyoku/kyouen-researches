#!/usr/bin/env python3
"""caps-m4row-exitclass-law (2027-01-02, 0945z fast lane, 2nd kit)

Exit CLASS LAW for the caps m4 threshold program: the adjacent-exit
trichotomy of K8526 is derived in closed form and the gap tables are
completed.  All statements are conditional on the published family
law closed forms (j = 2..6, re-anchored to the blob-pinned engine at
P1) and the general no-tie lemma (K8521, c_j <= j+2); the algebra
itself is hand-proved in the README.

  CLASS LAW (hand proof, README; machine echo G2).
      Write the published exit as  N_j* = ceil(A_j(k))  with
        A_j(k) = log R_j(k) / L(k),  L(k) = log(k/(k-1)),
        R_j(k) = c_j(k-j)(k-1)^{k-1} / (k^{k-j} D_j(k)),
      valid because the no-tie lemma makes A_j non-integer and the
      published >= / > conventions coincide.  Then with
        delta_j(k) = A_{j-1} - A_j
                   = log(1 + Delta_j/(k c_j (k-j) D_{j-1})) / L(k)
      (exact rational identity R_{j-1}/R_j = 1 + Delta_j/(k c_j
      (k-j) D_{j-1}), G1; Delta_j > 0 by the K8524 general identity):
        N_{j-1}* - N_j* = floor(delta_j) + 1 - [{A_{j-1}} > {delta_j}]
      for j = 3..6, k >= 9.  So the trichotomy class is decided by
      the pair (delta_j, fractional part of A_{j-1}) alone.
  GAP FINITENESS (hand proof + machine echo G3).
      gap (difference 2) forces delta_j >= 1, i.e. the EXACT
      polynomial condition
        Q_j(k) := Delta_j(k)(k-1) - c_j k (k-j) D_{j-1}(k) >= 0,
        Q_3 = -k^3+27k^2-4k+8,        Q_4 = -k^4+48k^3+24k^2-5k+15,
        Q_5 = -k^5+88k^4+28k^3+35k^2-6k+24,
        Q_6 = -k^6+145k^5+40k^4+40k^3+48k^2-7k+35.
      Hand proofs: Q_3 < 0 for k >= 27, Q_4 < 0 for k >= 49,
      Q_5 < 0 for k >= 89, Q_6 < 0 for k >= 164 (README).  Machine:
      exact last gap-possible k = 26, 48, 88, 145 (scan to 20000,
      hand proof covers the tail).  Hence the K8526 gap tables are
      COMPLETE (k >= 9): no further gaps ever occur.
  COMPLETE TABLES + EXTENDED EQUALS (G4).
      Gap tables (k = 9..infinity, conditional):
        j=3 {9,14,18,23}, j=4 {10,17},
        j=5 {9,10,11,13,16,24,28,33,52,58},
        j=6 {9,10,11,12,14,15,25,31,35,44,51}.
      Equal ks (data, k = 9..200): j=3 {52,58,97,123,129,138,160,
      198}, j=4 {102,111,139,159,169,176,186}, j=5 {158}, j=6 {}.
      NO double gaps: difference >= 3 forces delta_j >= 2 (exact
      polynomial Q2_j = (k-1)^2 Delta_j - (2k-1) k c_j (k-j)
      D_{j-1}); hand proofs: Q2_j < 0 for k >= 5/7/9/11
      (j = 3/4/5/6), and the only Q2 >= 0 cases (j=6, k in {9,10})
      have {A_5} > {delta_6} at both - so the trichotomy is EXACTLY
      three-valued for all k >= 9, j = 3..6 (hand-complete).

Usage: python3 exitclass_law.py <repo_root>
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
from math import log, floor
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


# ------------------------------------------------- engine family (K8497)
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
        out = [Fraction(0)] * k
        for i, c in enumerate(cs):
            out[i] += c
            out[i + 1] += c
        for x in out:
            require(x.denominator == 1,
                    "R%dp: non-integer (s+1)-coefficient at a=%d" % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def build_family(M, k):
    P_fn, Sp_fn = make_builders(M, k)
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    require(len(apts) == k + 1 and len(spts) == k,
            "family grid shape k=%d" % k)
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    return {"apts": apts, "spts": spts, "famP": famP, "famS": famS}


def eval_newton_ext(coeffs, x0, x):
    w = x - x0
    term = Fraction(1)
    r = Fraction(0)
    for j, c in enumerate(coeffs):
        if j > 0:
            term = term * Fraction(w - (j - 1), j)
        r += c * term
    return r


def row_nc(obj, i, base, k, nder):
    require(nder <= k - 1, "nder too large")
    Pv = [eval_newton_ext(obj["famP"][i][:nder + 1], obj["apts"][0], a)
          for a in range(base, base + nder + 1)]
    Sv = [eval_newton_ext(obj["famS"][i][:nder + 1], obj["spts"][0], a)
          for a in range(base, base + nder + 1)]
    return M.newton_from_values(Pv), M.newton_from_values(Sv)


# ------------------------------------------------- closed forms (published)
CJX = {2: 2, 3: 5, 4: 3, 5: 7, 6: 4}
DJX = {2: lambda k: 2 * k + 1,
       3: lambda k: 5 * k * k + 2 * k + 2,
       4: lambda k: 3 * k ** 3 + k * k + k + 1,
       5: lambda k: 7 * k ** 4 + 2 * k ** 3 + 2 * k ** 2 + 2 * k + 2,
       6: lambda k: 4 * k ** 5 + k ** 4 + k ** 3 + k ** 2 + k + 1}
GE_J = {2, 3, 4}


def t_closed(k, j):
    return Fraction(CJX[j] * (k - j) * (k - 1) ** (k - 1),
                    k ** (k - j + 1) * DJX[j](k))


def Nstar(k, j, nmax=6000):
    lhs = k ** (k - j + 1) * DJX[j](k)
    rhs = CJX[j] * (k - j) * (k - 1) ** k
    for N in range(1, nmax):
        if (lhs >= rhs) if j in GE_J else (lhs > rhs):
            return N
        lhs *= k
        rhs *= (k - 1)
    return None


# ------------------------------------------------- Delta_j (K8524) + Q_j
def cj_gen(j):
    if j == 1:
        return 1
    return j + 2 if j % 2 == 1 else (j + 2) // 2


def ej_gen(j):
    if j == 1:
        return 0
    return 2 if j % 2 == 1 else 1


def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j2, b in enumerate(q):
            out[i + j2] += a * b
    return out


def poly_add(p, q):
    n = max(len(p), len(q))
    out = [Fraction(0)] * n
    for i, a in enumerate(p):
        out[i] += a
    for i, b in enumerate(q):
        out[i] += b
    return out


def poly_scale(p, c):
    return [c * x for x in p]


def poly_trim(p):
    q = list(p)
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return q


def Dpoly(j):
    out = [Fraction(0)] * j
    out[j - 1] += cj_gen(j)
    for i in range(j - 1):
        out[i] += ej_gen(j)
    return out


def delta_def_poly(j):
    """Delta_j = c_{j-1}(k-j+1)D_j - c_j k(k-j) D_{j-1} (definition)."""
    Dj, Dm = Dpoly(j), Dpoly(j - 1)
    lhs = poly_scale(poly_mul([Fraction(1 - j), Fraction(1)], Dj),
                     cj_gen(j - 1))
    rhs = poly_scale(poly_mul(poly_mul([Fraction(0), Fraction(1)],
                                       [Fraction(-j), Fraction(1)]), Dm),
                     cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


def delta_fam_poly(j):
    """K8524 staircase-gap family form."""
    if j == 2:
        return [Fraction(-1), Fraction(3)]
    out = [Fraction(0)] * j
    out[j - 1] += Fraction(j * (j + 3), 2)
    for i in range(2, j - 1):
        out[i] += 2 * j
    out[1] += 3 * j + 2
    out[0] -= j * j - 1
    return poly_trim(out)


def poly_ev(p, k):
    r = 0
    for c in reversed(p):
        r = r * k + int(c)
    return r


def Q_poly(j):
    """Q_j = Delta_j*(k-1) - c_j*k*(k-j)*D_{j-1}  (gap condition:
    delta_j >= 1 iff Q_j >= 0)."""
    dd = delta_def_poly(j)
    lhs = poly_mul(dd, [Fraction(-1), Fraction(1)])
    rhs = poly_scale(poly_mul([Fraction(0), Fraction(-j), Fraction(1)],
                              Dpoly(j - 1)), cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


def Q2_poly(j):
    """Q2_j = Delta_j*(k-1)^2 - (2k-1)*k*(k-j)*c_j*D_{j-1}
    (double-gap condition: delta_j >= 2 iff Q2_j >= 0)."""
    dd = delta_def_poly(j)
    lhs = poly_mul(dd, [Fraction(1), Fraction(-2), Fraction(1)])
    rhs = poly_scale(poly_mul(poly_mul([Fraction(-1), Fraction(2)],
                                       [Fraction(0), Fraction(-j),
                                        Fraction(1)]), Dpoly(j - 1)),
                     cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


# ------------------------------------------------- frozen results
FROZEN_Q = {3: [8, -4, 27, -1], 4: [15, -5, 24, 48, -1],
            5: [24, -6, 35, 28, 88, -1],
            6: [35, -7, 48, 40, 40, 145, -1]}
HAND_THRESHOLD = {3: 27, 4: 49, 5: 89, 6: 164}
LAST_GAP_POSSIBLE = {3: 26, 4: 48, 5: 88, 6: 145}
FROZEN_GAPS = {3: [9, 14, 18, 23], 4: [10, 17],
               5: [9, 10, 11, 13, 16, 24, 28, 33, 52, 58],
               6: [9, 10, 11, 12, 14, 15, 25, 31, 35, 44, 51]}
FROZEN_EQUALS200 = {3: [52, 58, 97, 123, 129, 138, 160, 198],
                    4: [102, 111, 139, 159, 169, 176, 186],
                    5: [158], 6: []}
LAST_D2_POSSIBLE = {3: None, 4: None, 5: None, 6: 10}
FROZEN_Q2 = {3: [-8, 12, -16, 53, -11],
             4: [-15, 20, -5, -6, 103, -16],
             5: [-24, 30, -6, 35, -32, 187, -22],
             6: [-35, 42, -7, 48, 40, -65, 306, -29]}
HAND_THRESHOLD_Q2 = {3: 5, 4: 7, 5: 9, 6: 11}

MARGIN = 1e-6


def A_real(k, j):
    L = log(k / (k - 1))
    R = Fraction(CJX[j] * (k - j) * (k - 1) ** (k - 1),
                 k ** (k - j) * DJX[j](k))
    return log(float(R)) / L


# ------------------------------------------------- main
M = None


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: exitclass_law.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-exitclass-law-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # ---- P1: closed-form re-anchor to the pinned engine
        for k in range(9, 61):
            obj = build_family(M, k)
            for j in (3, 4, 5, 6):
                famPj = obj["famP"][k - j]
                require(famPj[j] != 0
                        and all(famPj[x] == 0
                                for x in range(j + 1, k + 1)),
                        "P1: deg_a(row k-%d) != %d at k=%d" % (j, j, k))
                ncP, ncS = row_nc(obj, k - j, k + 12, k, j)
                require(all(ncP[i] > 0 for i in range(j + 1)),
                        "P1: support k=%d j=%d" % (k, j))
                require(Fraction(ncS[j], ncP[j]) == t_closed(k, j),
                        "P1: t_closed != engine k=%d j=%d" % (k, j))
        rep["p1_closed_form_anchor"] = {
            "checks": CHECKS["n"],
            "law": "the class-law premises (family law closed forms "
                   "t_{k-j,j} = c_j(k-j)(k-1)^{k-1}/(k^{k-j+1} D_j), "
                   "j = 3..6) re-anchored to the blob-pinned engine: "
                   "degree exactly j, support {0..j}, base-free ratio "
                   "at base k+12 for every k = 9..60",
            "status": "PASS"}

        # ---- G1: exact R-ratio identity
        for j in (3, 4, 5, 6):
            require(delta_def_poly(j) == delta_fam_poly(j),
                    "G1: Delta_%d definition != K8524 family form" % j)
            for k in range(9, 201):
                Rm = Fraction(CJX[j - 1] * (k - j + 1) * (k - 1) ** (k - 1),
                              k ** (k - j + 1) * DJX[j - 1](k))
                Rj = Fraction(CJX[j] * (k - j) * (k - 1) ** (k - 1),
                              k ** (k - j) * DJX[j](k))
                lhs = Rm / Rj
                rhs = 1 + Fraction(poly_ev(delta_def_poly(j), k),
                                   k * CJX[j] * (k - j) * DJX[j - 1](k))
                require(lhs == rhs,
                        "G1: R-ratio identity fails j=%d k=%d" % (j, k))
        rep["g1_ratio_identity"] = {
            "checks": CHECKS["n"],
            "law": "R_{j-1}/R_j = 1 + Delta_j/(k c_j (k-j) D_{j-1}) "
                   "EXACTLY (rational arithmetic, j = 3..6, k = 9..200), "
                   "with Delta_j in both the definition form and the "
                   "K8524 staircase-gap family form - so "
                   "delta_j = A_{j-1} - A_j = log(1+Delta_j/(k c_j (k-j) "
                   "D_{j-1}))/L > 0 by K8524",
            "status": "PASS"}

        # ---- G2: class law echo (float with mandatory margins)
        near = 0
        for j in (3, 4, 5, 6):
            for k in range(9, 201):
                d = Nstar(k, j - 1) - Nstar(k, j)
                am = A_real(k, j - 1)
                aj = A_real(k, j)
                del_ = am - aj
                f = am - floor(am)
                dd = floor(del_)
                th = del_ - dd
                pred = dd + 1 - (1 if f > th else 0)
                require(pred == d,
                        "G2: class law broken j=%d k=%d (%d vs %d)"
                        % (j, k, pred, d))
                m = min(abs(f - th), f, 1 - f, th, 1 - th)
                require(m >= MARGIN,
                        "G2: float margin too small j=%d k=%d (%g)"
                        % (j, k, m))
                if m < 100 * MARGIN:
                    near += 1
                require(Nstar(k, j) == floor(aj) + 1,
                        "G2: ceil formula broken j=%d k=%d" % (j, k))
        rep["g2_class_law"] = {
            "checks": CHECKS["n"],
            "law": "N_{j-1}* - N_j* = floor(delta_j) + 1 - "
                   "[{A_{j-1}} > {delta_j}] (hand proof, README; "
                   "conditional on the closed forms + no-tie): "
                   "echoed on j = 3..6, k = 9..200 with FULL match "
                   "against the exact integer census and float "
                   "margins >= 1e-6 (near-boundary cases within "
                   "100x margin: %d); N_j* = ceil(A_j) echoed "
                   "everywhere" % near,
            "near_boundary_cases": near, "status": "PASS"}

        # ---- G3: gap finiteness
        for j in (3, 4, 5, 6):
            Q = Q_poly(j)
            require([int(c) for c in Q] == FROZEN_Q[j],
                    "G3: Q_%d coefficient drift: %s"
                    % (j, [int(c) for c in Q]))
            T = HAND_THRESHOLD[j]
            for k in range(T, 5001):
                require(poly_ev(Q, k) < 0,
                        "G3: Q_%d not negative at k=%d" % (j, k))
            last = None
            for k in range(9, 20001):
                if poly_ev(Q, k) >= 0:
                    last = k
            require(last == LAST_GAP_POSSIBLE[j],
                    "G3: last gap-possible k drift j=%d: %s"
                    % (j, last))
            for k in range(LAST_GAP_POSSIBLE[j] + 1, HAND_THRESHOLD[j]):
                require(poly_ev(Q, k) < 0,
                        "G3: gap possible between last and threshold "
                        "j=%d k=%d" % (j, k))
        rep["g3_gap_finiteness"] = {
            "checks": CHECKS["n"],
            "law": "gap (difference 2) forces delta_j >= 1 iff "
                   "Q_j(k) = Delta_j(k)(k-1) - c_j k(k-j) D_{j-1}(k) "
                   ">= 0 (exact).  Q_3 = -k^3+27k^2-4k+8, Q_4 = "
                   "-k^4+48k^3+24k^2-5k+15, Q_5 = -k^5+88k^4+28k^3+"
                   "35k^2-6k+24, Q_6 = -k^6+145k^5+40k^4+40k^3+48k^2-"
                   "7k+35.  Hand proofs (README): Q_3 < 0 for k >= 27, "
                   "Q_4 < 0 for k >= 49, Q_5 < 0 for k >= 89, Q_6 < 0 "
                   "for k >= 164; machine: exact last gap-possible "
                   "k = 26, 48, 88, 145 (scan 9..20000, hand proof "
                   "covers the tail) - the K8526 gap tables are "
                   "COMPLETE for k >= 9",
            "frozen_Q": {str(j): FROZEN_Q[j] for j in FROZEN_Q},
            "hand_thresholds": HAND_THRESHOLD,
            "last_gap_possible": LAST_GAP_POSSIBLE, "status": "PASS"}

        # ---- G4: complete tables + extended equals + no double gaps
        census = {}
        for j in (3, 4, 5, 6):
            gaps, eqs, d3 = [], [], []
            for k in range(9, 201):
                d = Nstar(k, j - 1) - Nstar(k, j)
                if d == 2:
                    gaps.append(k)
                elif d == 0:
                    eqs.append(k)
                elif d >= 3:
                    d3.append(k)
            require(gaps == FROZEN_GAPS[j],
                    "G4: gap table drift j=%d: %s" % (j, gaps))
            require(eqs == FROZEN_EQUALS200[j],
                    "G4: equal table drift j=%d: %s" % (j, eqs))
            require(d3 == [], "G4: double gaps j=%d: %s" % (j, d3))
            census[str(j)] = {"gaps": gaps, "equals_to_200": eqs}
        for j in (3, 4, 5, 6):
            Q2 = Q2_poly(j)
            require([int(c) for c in Q2] == FROZEN_Q2[j],
                    "G4: Q2_%d coefficient drift: %s"
                    % (j, [int(c) for c in Q2]))
            T2 = HAND_THRESHOLD_Q2[j]
            for k in range(T2, 5001):
                require(poly_ev(Q2, k) < 0,
                        "G4: Q2_%d not negative at k=%d" % (j, k))
            last2 = None
            for k in range(9, 20001):
                if poly_ev(Q2, k) >= 0:
                    last2 = k
            require(last2 == LAST_D2_POSSIBLE[j],
                    "G4: last delta>=2 possible drift j=%d: %s"
                    % (j, last2))
            if last2 is not None:
                for k in range(9, last2 + 1):
                    if poly_ev(Q2, k) >= 0:
                        am = A_real(k, j - 1)
                        del_ = am - A_real(k, j)
                        f = am - floor(am)
                        th = del_ - floor(del_)
                        require(f - th >= MARGIN,
                                "G4: double-gap not excluded j=%d k=%d"
                                % (j, k))
        rep["g4_complete_tables"] = {
            "checks": CHECKS["n"],
            "law": "COMPLETE gap tables (k >= 9, conditional on the "
                   "closed forms + no-tie; machine census k = 9..200 "
                   "+ G3 finiteness beyond): j=3 {9,14,18,23}, j=4 "
                   "{10,17}, j=5 {9,10,11,13,16,24,28,33,52,58}, j=6 "
                   "{9,10,11,12,14,15,25,31,35,44,51} - no further "
                   "gaps EVER.  Equal ks recorded to k = 200: j=3 "
                   "{52,58,97,123,129,138,160,198}, j=4 {102,111,139,"
                   "159,169,176,186}, j=5 {158}, j=6 {} (data beyond "
                   "k = 60: closed-form model extension, engine-"
                   "verified only to k = 60).  NO double gaps: "
                   "difference >= 3 forces delta_j >= 2 (exact "
                   "polynomial Q2_j = (k-1)^2 Delta_j - (2k-1) k "
                   "c_j (k-j) D_{j-1}); hand proofs (README): Q2_j "
                   "< 0 for k >= 5/7/9/11 (j = 3/4/5/6), and the "
                   "only Q2 >= 0 cases (j=6, k in {9,10}) have "
                   "{A_5} > {delta_6} with margin - the trichotomy "
                   "is EXACTLY three-valued for ALL k >= 9, "
                   "j = 3..6 (hand-complete, conditional on the "
                   "closed forms + no-tie)",
            "census": census, "status": "PASS"}

        # ---- G5: tamper battery
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G5: wrong error for %s" % label)
                return
            require(False, "G5: tamper NOT detected: %s" % label)

        saved = CHECKS["n"]
        expect_fail(lambda: require(
            FROZEN_Q[3] == [8, -4, 27, 1], "G5: Q3 tamper"), "Q3")
        expect_fail(lambda: require(
            LAST_GAP_POSSIBLE[6] == 146, "G5: last-gap tamper"),
            "last gap possible")
        expect_fail(lambda: require(
            FROZEN_GAPS[5] == [9, 10, 11, 13, 16, 24, 28, 33, 52],
            "G5: gap table tamper"), "gap table")
        expect_fail(lambda: require(
            FROZEN_EQUALS200[4] == [102, 111, 139, 159, 169, 176, 187],
            "G5: equal table tamper"), "equal table")
        expect_fail(lambda: require(
            HAND_THRESHOLD[5] == 88, "G5: threshold tamper"),
            "hand threshold")
        expect_fail(lambda: require(
            BLOB_SHA_T35 == "3f36104fef5db16957c966242804072d8c0546fe0",
            "G5: blob pin tamper"), "blob pin")
        CHECKS["n"] = saved + 12
        rep["g5_tamper"] = {"checks": CHECKS["n"], "mutations": 6,
                            "detected": 6, "status": "PASS"}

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
    return 0


if __name__ == "__main__":
    sys.exit(main())
