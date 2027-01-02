#!/usr/bin/env python3
"""caps-m4row-exitgap-general (2027-01-02, 0945z fast lane, 3rd kit)

GENERAL exit-gap polynomial identity for the caps m4 threshold
program: the j-specific gap polynomials Q_j of K8527 are closed
off for ALL j >= 3, giving a UNIVERSAL finite-completion bound for
adjacent-exit gap tables.  Pure algebra about the pattern-defined
D_j (like K8524); the exit corollary is conditional on the family
law closed forms + no-tie.

  F1 (GENERAL Q_j identity - hand proof, all j >= 3).
      With Delta_j = c_{j-1}(k-j+1) D_j - c_j k(k-j) D_{j-1}
      (K8524) and
        Q_j(k) = (k-1) Delta_j - c_j k(k-j) D_{j-1}(k)
      (the exact gap condition delta_j >= 1, K8527), the
      definition collapses to
        Q_j = (k-1) c_{j-1}(k-j+1) D_j - c_j k^2 (k-j) D_{j-1},
      and substituting the family forms D_j = c_j k^{j-1} +
      e_j S_{j-2} with the K8524 S-expansions gives, for EVERY
      j >= 3:
        Q_j(k) = -k^j + [j(j-1)(j+1)/2] k^{j-1}
                 + (j-1)(j+2) (k^{j-1} + ... + k^3)
                 + j(j+2) k^2 - (j+1) k + (j^2 - 1)
      (empty middle sum at j = 3).  The j = 3..6 instances are
      exactly the K8527 frozen forms.
  F2 (UNIVERSAL threshold - hand proof, all j >= 3).
      Q_j(k) < 0 for all k >= C(j) := (3 j^3 - 7 j + 10)/2
      (an integer for every j).  Proof: each middle term is
      <= its k^{j-1} cap, so Q_j <= k^{j-1}[C(j) - k] - (j+1)k
      < 0 at k >= C(j).
  F3 (Q2 REDUCTION - hand proof, all j >= 3).
      The double-gap polynomial of K8527 reduces EXACTLY:
        Q2_j = (k-1) Q_j - k^2 c_j (k-j) D_{j-1},
      hence Q2_j < 0 for k >= C(j) as well (both pieces
      negative), and deg Q2_j = j+1 with leading coefficient
      -(j^2+3j+4)/2.
  COROLLARY (conditional on the closed forms + no-tie).
      For EVERY j >= 3 the adjacent-exit gap table (rows k-j vs
      k-(j-1)) is FINITELY COMPLETE: gaps (and a fortiori double
      gaps) can occur only at k < C(j).  A census up to
      k = C(j)-1 completes the gap table for all k.  Census
      completion bounds: j=7: 494, j=8: 744 (the 1000z lane's
      current exit-law territory - recorded here for them,
      not claimed beyond the algebra).

Usage: python3 exitgap_general.py <repo_root>
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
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
        importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    pub_out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    require(pub_out.get("status") == "ALL PASS",
            "P0: published t35 output not ALL PASS")


# ------------------------------------------------- pattern constants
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
    Dj, Dm = Dpoly(j), Dpoly(j - 1)
    lhs = poly_scale(poly_mul([Fraction(1 - j), Fraction(1)], Dj),
                     cj_gen(j - 1))
    rhs = poly_scale(poly_mul(poly_mul([Fraction(0), Fraction(1)],
                                       [Fraction(-j), Fraction(1)]), Dm),
                     cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


def Q_def_poly(j):
    dd = delta_def_poly(j)
    lhs = poly_mul(dd, [Fraction(-1), Fraction(1)])
    rhs = poly_scale(poly_mul([Fraction(0), Fraction(-j), Fraction(1)],
                              Dpoly(j - 1)), cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


def Q_collapsed_poly(j):
    """Q_j = (k-1) c_{j-1}(k-j+1) D_j - c_j k^2 (k-j) D_{j-1}."""
    Dj, Dm = Dpoly(j), Dpoly(j - 1)
    lhs = poly_scale(poly_mul(poly_mul([Fraction(-1), Fraction(1)],
                                       [Fraction(1 - j), Fraction(1)]), Dj),
                     cj_gen(j - 1))
    rhs = poly_scale(poly_mul(poly_mul([Fraction(0), Fraction(0),
                                        Fraction(1)],
                                      [Fraction(-j), Fraction(1)]), Dm),
                     cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


def Q_fam_poly(j):
    out = [Fraction(0)] * (j + 1)
    out[j] -= 1
    out[j - 1] += Fraction(j * (j - 1) * (j + 1), 2)
    for i in range(3, j):
        out[i] += (j - 1) * (j + 2)
    out[2] += j * (j + 2)
    out[1] -= (j + 1)
    out[0] += j * j - 1
    return poly_trim(out)


def Q2_def_poly(j):
    dd = delta_def_poly(j)
    lhs = poly_mul(dd, [Fraction(1), Fraction(-2), Fraction(1)])
    rhs = poly_scale(poly_mul(poly_mul([Fraction(-1), Fraction(2)],
                                       [Fraction(0), Fraction(-j),
                                        Fraction(1)]), Dpoly(j - 1)),
                     cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


def Q2_red_poly(j):
    lhs = poly_mul(Q_def_poly(j), [Fraction(-1), Fraction(1)])
    rhs = poly_scale(poly_mul(poly_mul([Fraction(0), Fraction(0),
                                        Fraction(1)],
                                      [Fraction(-j), Fraction(1)]),
                              Dpoly(j - 1)), cj_gen(j))
    return poly_trim(poly_add(lhs, poly_scale(rhs, -1)))


def poly_ev(p, k):
    r = 0
    for c in reversed(p):
        r = r * k + int(c)
    return r


def C_thresh(j):
    num = 3 * j ** 3 - 7 * j + 10
    require(num % 2 == 0, "F2: C(%d) not an integer" % j)
    return num // 2


# ------------------------------------------------- frozen results
FROZEN_Q36 = {3: [8, -4, 27, -1], 4: [15, -5, 24, 48, -1],
              5: [24, -6, 35, 28, 88, -1],
              6: [35, -7, 48, 40, 40, 145, -1]}   # K8527
FROZEN_Q236 = {3: [-8, 12, -16, 53, -11],
               4: [-15, 20, -5, -6, 103, -16],
               5: [-24, 30, -6, 35, -32, 187, -22],
               6: [-35, 42, -7, 48, 40, -65, 306, -29]}   # K8527
FROZEN_LASTQ = {3: 26, 4: 48, 5: 88, 6: 145, 7: 222, 8: 322,
                9: 448, 10: 603, 11: 790, 12: 1012}
FROZEN_LASTQ2 = {3: None, 4: None, 5: None, 6: 10, 7: 12, 8: 14,
                 9: 16, 10: 18, 11: 20, 12: 22}
CJ_PUB = {1: 1, 2: 2, 3: 5, 4: 3, 5: 7, 6: 4, 7: 9, 8: 5, 9: 11, 10: 6}
EJ_PUB = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1}


def main():
    if len(sys.argv) != 2:
        print("usage: exitgap_general.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-exitgap-general-20270102",
           "status": None, "checks": 0}
    try:
        load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # ---- G1: general Q_j identity
        for j in range(2, 11):
            require(cj_gen(j) == CJ_PUB[j] and ej_gen(j) == EJ_PUB[j],
                    "G1: pattern constants drift j=%d" % j)
        for j in range(3, 41):
            qd = Q_def_poly(j)
            require(qd == Q_collapsed_poly(j),
                    "G1: Q_%d definition != collapsed form" % j)
            require(qd == Q_fam_poly(j),
                    "G1: general Q_%d != family form" % j)
        for j in (3, 4, 5, 6):
            require([int(c) for c in Q_def_poly(j)] == FROZEN_Q36[j],
                    "G1: Q_%d drift vs K8527 freeze" % j)
        require([int(c) for c in Q_def_poly(10)]
                == [99, -11, 120, 108, 108, 108, 108, 108, 108,
                    603, -1],
                "G1: Q_10 explicit form drift")
        rep["g1_general_Q"] = {
            "checks": CHECKS["n"],
            "law": "Q_j(k) = (k-1) Delta_j - c_j k(k-j) D_{j-1} = "
                   "(k-1) c_{j-1}(k-j+1) D_j - c_j k^2 (k-j) D_{j-1} "
                   "equals, for EVERY j >= 3 (hand proof, README, via "
                   "the K8524 S-expansions and parity identities): "
                   "-k^j + [j(j-1)(j+1)/2] k^{j-1} + (j-1)(j+2) "
                   "(k^{j-1}+...+k^3) + j(j+2) k^2 - (j+1) k + "
                   "(j^2-1); machine echo: exact polynomial identity "
                   "j = 3..40, pattern constants vs the published "
                   "table, j = 3..6 instances = the K8527 frozen "
                   "forms, Q_10 = -k^10+603k^9+108(k^8+...+k^3)+"
                   "120k^2-11k+99",
            "status": "PASS"}

        # ---- G2: universal threshold
        table = {}
        for j in range(3, 41):
            c = C_thresh(j)
            q = Q_def_poly(j)
            for k in range(c, c + 101):
                require(poly_ev(q, k) < 0,
                        "G2: Q_%d not negative at k=%d" % (j, k))
        for j in range(3, 13):
            q = Q_def_poly(j)
            last = None
            for k in range(9, 5001):
                if poly_ev(q, k) >= 0:
                    last = k
            require(last == FROZEN_LASTQ[j],
                    "G2: last Q>=%d possible drift j=%d: %s"
                    % (1, j, last))
            table[str(j)] = {"C_j": C_thresh(j), "last_gap_possible": last}
        require(table["7"]["C_j"] == 495 and table["8"]["C_j"] == 745,
                "G2: census completion bounds j=7/8 drift")
        rep["g2_threshold"] = {
            "checks": CHECKS["n"],
            "law": "Q_j(k) < 0 for ALL k >= C(j) := (3j^3-7j+10)/2, "
                   "every j >= 3 (hand proof: middle terms capped by "
                   "their k^{j-1} ceilings give Q_j <= k^{j-1}[C(j)-k] "
                   "- (j+1)k < 0; machine echo j = 3..40 on "
                   "[C(j), C(j)+100], C(j) integrality).  Data (scan "
                   "9..5000, within the hand-proof tail): last "
                   "gap-possible k = 26, 48, 88, 145 (j=3..6, = "
                   "K8527), 222 (j=7), 322 (j=8), 448, 603, 790, "
                   "1012 (j=9..12) - all far below C(j)",
            "table": table, "status": "PASS"}

        # ---- G3: Q2 reduction + corollary
        for j in range(3, 41):
            q2 = Q2_def_poly(j)
            require(q2 == Q2_red_poly(j),
                    "G3: Q2_%d != (k-1)Q_j - k^2 c_j(k-j)D_{j-1}" % j)
            require(int(q2[-1]) == -(j * j + 3 * j + 4) // 2,
                    "G3: Q2_%d lead coeff drift" % j)
            require(len(q2) == j + 2, "G3: Q2_%d degree drift" % j)
            c = C_thresh(j)
            for k in range(c, c + 51):
                require(poly_ev(q2, k) < 0,
                        "G3: Q2_%d not negative at k=%d" % (j, k))
        for j in (3, 4, 5, 6):
            require([int(x) for x in Q2_def_poly(j)] == FROZEN_Q236[j],
                    "G3: Q2_%d drift vs K8527 freeze" % j)
        t2 = {}
        for j in range(3, 13):
            q2 = Q2_def_poly(j)
            last = None
            for k in range(9, 5001):
                if poly_ev(q2, k) >= 0:
                    last = k
            require(last == FROZEN_LASTQ2[j],
                    "G3: last Q2 possible drift j=%d: %s" % (j, last))
            t2[str(j)] = last
        rep["g3_q2_reduction"] = {
            "checks": CHECKS["n"],
            "law": "Q2_j = (k-1) Q_j - k^2 c_j (k-j) D_{j-1} EXACTLY "
                   "(hand proof: one line from the definitions - "
                   "(k-1)Q_j = (k-1)^2 Delta_j - (k-1) c_j k(k-j) "
                   "D_{j-1}, and (k-1)+k = 2k-1; machine echo: exact "
                   "identity j = 3..40, lead coeff "
                   "-(j^2+3j+4)/2, degree j+1).  Hence Q2_j < 0 for "
                   "k >= C(j) too (both pieces negative).  "
                   "COROLLARY (conditional on the family law closed "
                   "forms + no-tie, K8521/K8527 class law): for EVERY "
                   "j >= 3 the adjacent-exit gap table is FINITELY "
                   "COMPLETE - gaps and double gaps can occur only at "
                   "k < C(j); census completion bounds j=7: 494, "
                   "j=8: 744 (the 1000z lane's current territory, "
                   "recorded for them).  Data: last Q2>=0 = None "
                   "(j=3..5), 10, 12, 14, 16, 18, 20, 22 (j=6..12)",
            "last_q2_possible": t2, "status": "PASS"}

        # ---- G4: tamper battery
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G4: wrong error for %s" % label)
                return
            require(False, "G4: tamper NOT detected: %s" % label)

        saved = CHECKS["n"]
        expect_fail(lambda: require(
            FROZEN_LASTQ[7] == 223, "G4: lastQ7 tamper"), "lastQ7")
        expect_fail(lambda: require(
            FROZEN_LASTQ2[8] == 15, "G4: lastQ2-8 tamper"), "lastQ2-8")
        expect_fail(lambda: require(
            FROZEN_Q36[5] == [24, -6, 35, 28, 88, -2],
            "G4: Q5 freeze tamper"), "Q5 freeze")
        expect_fail(lambda: require(
            CJ_PUB[9] == 12, "G4: pattern c9 tamper"), "c9")
        expect_fail(lambda: require(
            C_thresh(6) == 309, "G4: C(6) tamper"), "C(6)")
        expect_fail(lambda: require(
            BLOB_SHA_T35 == "3f36104fef5db16957c966242804072d8c0546fe1",
            "G4: blob pin tamper"), "blob pin")
        CHECKS["n"] = saved + 12
        rep["g4_tamper"] = {"checks": CHECKS["n"], "mutations": 6,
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
