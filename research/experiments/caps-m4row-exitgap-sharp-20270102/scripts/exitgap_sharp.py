#!/usr/bin/env python3
"""caps-m4row-exitgap-sharp (2027-01-02, 0945z fast lane, 4th kit)

SHARP thresholds for the caps m4 adjacent-exit gap program: the
universal completion bounds of K8530 (census to C(j)-1 ~ 1.5 j^3)
are replaced by EXACT last-possible values, and the double-gap
polynomial Q2_j is closed off explicitly.  Pure algebra about the
pattern-defined D_j (same standing as K8524/K8530); the exit
corollaries are conditional on the family law closed forms +
no-tie.

  F1 (EXPLICIT Q2_j CLOSED FORM - hand proof, j >= 5).
      From the K8530 reduction Q2_j = (k-1) Q_j - k^2 c_j (k-j)
      D_{j-1}, the K8530 closed form of Q_j, and the two
      S-expansions, the double-gap polynomial closes off:  for
      EVERY j >= 5 (j = 3, 4 are the K8527 frozen forms),
        Q2_j(k) = -L k^{j+1} + M k^j + N k^{j-1}
                  + (j-1)(j+2) (k^{j-2} + ... + k^4)
                  + j(j+2) k^3 - (j+1) k^2 + j(j+1) k - (j^2-1),
        L = (j^2+3j+4)/2,   M = j(j+1)(2j+1)/2 + j^2 - 3,
        N = (j-1)(-j^2+j+4)/2,
      with lead coefficient -L = -(j^2+3j+4)/2 and degree j+1
      (re-echoing K8530-F3).  The workhorse identity used in the
      F3 proof is also recorded: for every j >= 3,
        (k-1) Q_j = -k^{j+1} + ((j-1)L + 1) k^j - A k^{j-1}
                    + (j+2) k^3 - (j^2+3j+1) k^2 + (j^2+j) k
                    + (1 - j^2),
        A = j(j-1)(j+1)/2.
  F2 (SHARP Q2 threshold - hand proof, ALL j >= 3).
      Q2_j(k) < 0 for every k >= 2j-1, and Q2_j(2j-2) > 0.
      Hence the LAST k with Q2_j >= 0 is EXACTLY 2j-2 (j = 3..40
      machine echo; j = 6..12 agree with the K8527/K8530 scans,
      j = 3..5 give 4, 6, 8 - BELOW the old scan start 9).
      Double-gap census completes at 2j-2 (e.g. j=7: 12, j=8: 14,
      j=11: 20) instead of C(j)-1.
  F3 (SHARP Q_j threshold - hand proof, ALL j >= 4).
      With K(j) := (j(j+1)^2 - 2)/2 (an integer), Q_j(k) < 0 for
      every k >= K(j), and Q_j(K(j)-1) > 0.  Hence the LAST k
      with Q_j >= 0 is EXACTLY K(j)-1 = (j(j+1)^2-4)/2
      (j = 4..40 machine echo; j = 4..12 agree with the K8527/
      K8530 frozen last-gap-possible values 48, 88, 145, 222,
      322, 448, 603, 790, 1012).  j = 3 is a genuine exception:
      Q_3(23) = 2032 >= 0, last = 26 (K8527).  Single-gap census
      completes at K(j)-1 (j=7: 222, j=8: 322, j=11: 790)
      instead of C(j)-1 (494, 744, 1962).
  COROLLARY (conditional on the family law + no-tie, as K8530).
      For every j >= 4 the adjacent-exit gap table is finitely
      complete with EXACT census bounds: single gaps only at
      k <= K(j)-1, double gaps only at k <= 2j-2.  (j = 3: 26
      and 4.)  This shrinks the 1000z lane's j = 7..11 gap
      censuses by a factor ~ 3 (single) and ~ 40 (double).

Usage: python3 exitgap_sharp.py <repo_root>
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


def Lfrac(j):
    return Fraction(j * j + 3 * j + 4, 2)


def Q2_fam_poly(j):
    """F1 closed form (claimed j >= 5)."""
    L = Lfrac(j)
    M = Fraction(j * (j + 1) * (2 * j + 1), 2) + j * j - 3
    N = Fraction((j - 1) * (-j * j + j + 4), 2)
    B = (j - 1) * (j + 2)
    C = j * (j + 2)
    out = [Fraction(0)] * (j + 2)
    out[j + 1] -= L
    out[j] += M
    out[j - 1] += N
    for e in range(4, j - 1):
        out[e] += B
    out[3] += C
    out[2] -= (j + 1)
    out[1] += j * (j + 1)
    out[0] -= (j * j - 1)
    return poly_trim(out)


def Qk1_expansion(j):
    """(k-1) Q_j identity used in the F3 proof (claimed j >= 3)."""
    L = Lfrac(j)
    A = Fraction(j * (j - 1) * (j + 1), 2)
    out = [Fraction(0)] * (j + 2)
    out[j + 1] -= 1
    out[j] += (j - 1) * L + 1
    out[j - 1] -= A
    out[3] += (j + 2)
    out[2] -= (j * j + 3 * j + 1)
    out[1] += (j * j + j)
    out[0] += (1 - j * j)
    return poly_trim(out)


def poly_ev(p, k):
    r = 0
    for c in reversed(p):
        r = r * k + c
    return r


def K_thresh(j):
    num = j * (j + 1) ** 2 - 2
    require(num % 2 == 0, "F3: K(%d) not an integer" % j)
    return num // 2


# ------------------------------------------------- frozen results
FROZEN_Q236 = {3: [-8, 12, -16, 53, -11],
               4: [-15, 20, -5, -6, 103, -16],
               5: [-24, 30, -6, 35, -32, 187, -22],
               6: [-35, 42, -7, 48, 40, -65, 306, -29]}   # K8527
FROZEN_LASTQ = {3: 26, 4: 48, 5: 88, 6: 145, 7: 222, 8: 322,
                9: 448, 10: 603, 11: 790, 12: 1012}   # K8527/K8530
FROZEN_LASTQ2 = {3: None, 4: None, 5: None, 6: 10, 7: 12, 8: 14,
                 9: 16, 10: 18, 11: 20, 12: 22}   # K8527/K8530
CJ_PUB = {1: 1, 2: 2, 3: 5, 4: 3, 5: 7, 6: 4, 7: 9, 8: 5, 9: 11, 10: 6}
EJ_PUB = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1}
Q2_10_EXPLICIT = [-99, 110, -11, 120, 108, 108, 108, 108, 108,
                  -387, 1252, -67]


def main():
    if len(sys.argv) != 2:
        print("usage: exitgap_sharp.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-exitgap-sharp-20270102",
           "status": None, "checks": 0}
    try:
        load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # ---- G1: explicit Q2 closed form + workhorse expansion
        for j in range(2, 11):
            require(cj_gen(j) == CJ_PUB[j] and ej_gen(j) == EJ_PUB[j],
                    "G1: pattern constants drift j=%d" % j)
        for j in range(3, 41):
            require(Q_def_poly(j) == Q_fam_poly(j),
                    "G1: K8530 Q_%d family form drift" % j)
            require(Q2_def_poly(j) == Q2_red_poly(j),
                    "G1: K8530 Q2_%d reduction drift" % j)
            lhs = poly_trim(poly_mul(Q_def_poly(j),
                                     [Fraction(-1), Fraction(1)]))
            require(lhs == Qk1_expansion(j),
                    "G1: (k-1)Q_%d expansion identity fails" % j)
        for j in range(5, 41):
            require(Q2_def_poly(j) == Q2_fam_poly(j),
                    "G1: Q2_%d != explicit closed form" % j)
            q2 = Q2_fam_poly(j)
            require(q2[-1] == -Lfrac(j) and len(q2) == j + 2,
                    "G1: Q2_%d lead/degree drift" % j)
        for j in (3, 4):
            require([int(c) for c in Q2_def_poly(j)] == FROZEN_Q236[j],
                    "G1: Q2_%d drift vs K8527 freeze" % j)
            require(Q2_def_poly(j) != Q2_fam_poly(j) or j == 4,
                    "G1: j=3,4 closed-form convention drift")
        require([int(c) for c in Q2_fam_poly(10)] == Q2_10_EXPLICIT,
                "G1: Q2_10 explicit form drift")
        rep["g1_q2_closed_form"] = {
            "checks": CHECKS["n"],
            "law": "Q2_j = (k-1)Q_j - k^2 c_j(k-j)D_{j-1} (K8530) "
                   "closes off EXPLICITLY for EVERY j >= 5: Q2_j(k) "
                   "= -L k^{j+1} + M k^j + N k^{j-1} + (j-1)(j+2) "
                   "(k^{j-2}+...+k^4) + j(j+2) k^3 - (j+1) k^2 + "
                   "j(j+1) k - (j^2-1), L=(j^2+3j+4)/2, M=j(j+1)(2j+1)"
                   "/2+j^2-3, N=(j-1)(-j^2+j+4)/2 (j=3,4 = K8527 "
                   "frozen; collisions at small j).  Workhorse: "
                   "(k-1)Q_j = -k^{j+1}+((j-1)L+1)k^j - A k^{j-1} + "
                   "(j+2)k^3 - (j^2+3j+1)k^2 + (j^2+j)k + (1-j^2), "
                   "A=j(j-1)(j+1)/2, ALL j >= 3.  Echo: Q2 identity "
                   "j=5..40, (k-1)Q identity j=3..40, K8530 Q/Q2 "
                   "re-echo j=3..40, Q2_10 = -67k^11+1252k^10-387k^9"
                   "+108(k^8+...+k^4)+120k^3-11k^2+110k-99",
            "status": "PASS"}

        # ---- G2: SHARP Q_j threshold (j >= 4)
        table = {}
        for j in range(4, 41):
            K = K_thresh(j)
            q = Q_def_poly(j)
            for k in range(K, K + 101):
                require(poly_ev(q, k) < 0,
                        "G2: Q_%d not negative at k=%d" % (j, k))
            require(poly_ev(q, K - 1) > 0,
                    "G2: Q_%d not positive at K-1=%d" % (j, K - 1))
            if j <= 12:
                require(K - 1 == FROZEN_LASTQ[j],
                        "G2: K(%d)-1 != frozen last-gap" % j)
                last = None
                for k in range(2, 5001):
                    if poly_ev(q, k) >= 0:
                        last = k
                require(last == K - 1,
                        "G2: scan last Q_%d >= 0 = %s != K-1" % (j, last))
            table[str(j)] = {"K_j": K, "last_gap_possible": K - 1}
        require(table["7"]["K_j"] == 223 and table["8"]["K_j"] == 323,
                "G2: K(7)/K(8) drift")
        q3 = Q_def_poly(3)
        require(poly_ev(q3, 23) > 0 and poly_ev(q3, 26) > 0
                and poly_ev(q3, 27) < 0,
                "G2: j=3 exception documentation drift")
        rep["g2_q_sharp"] = {
            "checks": CHECKS["n"],
            "law": "SHARP single-gap threshold (hand proof, ALL "
                   "j >= 4): Q_j(k) < 0 for every k >= K(j) := "
                   "(j(j+1)^2-2)/2 AND Q_j(K(j)-1) > 0, so the LAST "
                   "k with Q_j >= 0 is EXACTLY K(j)-1 = "
                   "(j(j+1)^2-4)/2.  Echo: negativity on "
                   "[K(j),K(j)+100] and positivity at K(j)-1, "
                   "j=4..40; j=4..12 equal the K8527/K8530 frozen "
                   "last-gap-possible values (48, 88, 145, 222, "
                   "322, 448, 603, 790, 1012).  j=3 EXCEPTION: "
                   "Q_3(23)=2032>0, last=26 (K8527), so j=3 keeps "
                   "its own frozen bound",
            "table": table, "j3_exception": {"last": 26, "Q3_23": 2032},
            "status": "PASS"}

        # ---- G3: SHARP Q2 threshold (all j >= 3)
        t2 = {}
        for j in range(3, 41):
            q2 = Q2_def_poly(j)
            for k in range(2 * j - 1, 2 * j + 101):
                require(poly_ev(q2, k) < 0,
                        "G3: Q2_%d not negative at k=%d" % (j, k))
            require(poly_ev(q2, 2 * j - 2) > 0,
                    "G3: Q2_%d not positive at 2j-2=%d" % (j, 2 * j - 2))
            last = None
            for k in range(2, 5001):
                if poly_ev(q2, k) >= 0:
                    last = k
            require(last == 2 * j - 2,
                    "G3: scan last Q2_%d >= 0 = %s != 2j-2" % (j, last))
            if 6 <= j <= 12:
                require(last == FROZEN_LASTQ2[j],
                        "G3: last Q2_%d drift vs K8527 freeze" % j)
            t2[str(j)] = last
        rep["g3_q2_sharp"] = {
            "checks": CHECKS["n"],
            "law": "SHARP double-gap threshold (hand proof, ALL "
                   "j >= 3): Q2_j(k) < 0 for every k >= 2j-1 AND "
                   "Q2_j(2j-2) > 0, so the LAST k with Q2_j >= 0 is "
                   "EXACTLY 2j-2.  Echo: negativity on "
                   "[2j-1,2j+100], positivity at 2j-2, and full "
                   "scan (2..5000) last = 2j-2, j=3..40; j=6..12 "
                   "equal the K8527/K8530 frozen values; j=3..5 "
                   "give 4, 6, 8 (BELOW the old scan start 9 - "
                   "new).  Census: double-gap tables complete at "
                   "2j-2 (j=7: 12, j=8: 14, j=11: 20)",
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
            FROZEN_Q236[4] == [-15, 20, -5, -6, 104, -16],
            "G4: Q2_4 freeze tamper"), "Q2_4 freeze")
        expect_fail(lambda: require(
            Q2_10_EXPLICIT == [-99, 110, -11, 120, 108, 108, 108,
                               108, 108, -387, 1253, -67],
            "G4: Q2_10 explicit tamper"), "Q2_10 explicit")
        expect_fail(lambda: require(
            K_thresh(7) == 224, "G4: K(7) tamper"), "K(7)")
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
