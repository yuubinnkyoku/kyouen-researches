#!/usr/bin/env python3
"""caps-m4row-taylor-audit (2027-01-02, 0545z fast lane)

Audit of the published newton_to_taylor in the T35 kit
(caps-m4row-t35exact-20270102): it uses Stirling numbers of the
SECOND kind where the SIGNED FIRST kind is required, so it does
NOT reproduce the interpolated values.  The T35 kit uses it only
for the redundant "Taylor certificate" positivity gates
(G3 rows + exception, G4 S/E rows, G6 shift slices).

This audit recomputes the CORRECT Taylor certificates for the
exact same value lists used by those gates and reports whether
the published "all-nonneg Taylor" claims survive.

Usage: python3 audit_taylor.py <repo_root>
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


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        raise AssertionError(msg)


def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    src = sp.read_text()
    b = src.encode()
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


def comb_to_taylor(nc):
    """Taylor coefficients in w of p(w) = sum_j nc[j] * comb(w, j).

    Correct conversion for the comb-basis Newton forms produced by
    the published newton_from_values: comb(w, j+1) =
    comb(w, j) * (w - j) / (j + 1), built up term by term.
    """
    n = len(nc)
    poly = [Fraction(0)] * n
    term = [Fraction(1)]  # comb(w, 0)
    for j in range(n):
        for i in range(len(term)):
            poly[i] += nc[j] * term[i]
        newt = [Fraction(0)] * (len(term) + 1)
        for i, c in enumerate(term):
            newt[i + 1] += c
            newt[i] -= c * j
        term = [c / (j + 1) for c in newt]
    return poly


def horner(poly, w):
    r = Fraction(0)
    for c in reversed(poly):
        r = r * Fraction(w) + c
    return r


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "."
    V = load_published(repo)

    # P0a: the published conversion does NOT reproduce its own values
    vals = [Fraction(v) for v in [5, 13, 27, 49]]
    nc = V.newton_from_values(vals)
    tc_bug = V.newton_to_taylor(nc)
    require(any(horner(tc_bug, w) != vals[w] for w in range(4)),
            "P0a: published newton_to_taylor unexpectedly CORRECT")
    tc_ok = comb_to_taylor(nc)
    require(all(horner(tc_ok, w) == vals[w] for w in range(4)),
            "P0a: comb_to_taylor self-test failed")
    for w in range(6):
        require(horner(tc_ok, w) == V.newton_eval(nc, 0, w),
                "P0a: comb_to_taylor vs newton_eval mismatch at w=%d" % w)

    rep = {"kit": "caps-m4row-taylor-audit-20270102",
           "p0_provenance": {"blob_sha_t35_script": BLOB_SHA_T35,
                             "published_output_all_pass": True},
           "bug_demonstration": {
               "values": [5, 13, 27, 49],
               "published_taylor": [str(c) for c in tc_bug],
               "published_eval_at_w1": str(horner(tc_bug, 1)),
               "correct_taylor": [str(c) for c in tc_ok],
               "note": "published conversion uses Stirling 2nd kind; signed 1st kind required"}}
    neg = []

    # G3: C35_i certificates at base 37 (35 rows + exception)
    g3 = []
    for i in range(35):
        vals = [Fraction(V.P35_s_coeffs(a, 35, 35)[i])
                for a in range(V.TAY_BASE, 72)]
        nc = V.newton_from_values(vals)
        tc = comb_to_taylor(nc)
        ok = all(c >= 0 for c in tc)
        g3.append({"i": i, "taylor_nonneg": ok, "min": str(min(tc))})
        if not ok:
            neg.append(("G3 row %d" % i, str(min(tc))))
    bc = V.P35_s_coeffs(36, 35, 35)
    vals = [Fraction(V.pval(bc, V.EXC_SMIN + w)) for w in range(35)]
    nc = V.newton_from_values(vals)
    tc = comb_to_taylor(nc)
    exc_ok = all(c > 0 for c in tc)
    if not exc_ok:
        neg.append(("G3 exc", str(min(tc))))
    rep["g3_rows"] = g3
    rep["g3_exc"] = {"taylor_pos": exc_ok, "min": str(min(tc))}

    # G4: S34_i and E123_i at a=123
    apts = list(range(47, 83))
    spts = list(range(47, 82))
    Pv = {a: V.P35_s_coeffs(a, 34, 34) for a in apts}
    Sv = {a: V.R34p_s_coeffs(a) for a in spts}
    famP = [V.newton_from_values([Pv[a][i] for a in apts]) for i in range(35)]
    famS = [V.newton_from_values([Sv[a][i] for a in spts]) for i in range(35)]
    g4s, g4e = [], []
    for i in range(35):
        sv = [V.newton_eval(famS[i], 47, a) for a in range(V.A0, V.A0 + 35)]
        ncS = V.newton_from_values([Fraction(x) for x in sv])
        tcS = comb_to_taylor(ncS)
        ok = all(c >= 0 for c in tcS)
        g4s.append({"i": i, "taylor_nonneg": ok, "min": str(min(tcS))})
        if not ok:
            neg.append(("G4 S34_%d" % i, str(min(tcS))))
        ev = [Fraction(35 ** V.NEXP) * V.newton_eval(famP[i], 47, a)
              - Fraction(35 * 34 ** V.NEXP) * V.newton_eval(famS[i], 47, a)
              for a in range(V.A0, V.A0 + 36)]
        ncE = V.newton_from_values(ev)
        tcE = comb_to_taylor(ncE)
        ok = all(c >= 0 for c in tcE)
        g4e.append({"i": i, "taylor_nonneg": ok, "min": str(min(tcE))})
        if not ok:
            neg.append(("G4 E123_%d" % i, str(min(tcE))))
    rep["g4_S"] = g4s
    rep["g4_E"] = g4e

    # G6: shift certificates a=36..122
    g6 = []
    for a in range(36, V.A0):
        off = V.shift_off(a)
        vals = [Fraction(V.d35(a, off + w)) for w in range(a + 1)]
        nc = V.newton_from_values(vals)
        tc = comb_to_taylor(nc)
        ok = all(c >= 0 for c in tc)
        g6.append({"a": a, "off": off, "taylor_nonneg": ok,
                   "min": str(min(tc))})
        if not ok:
            neg.append(("G6 shift a=%d off=%d" % (a, off), str(min(tc))))
    rep["g6_shift"] = g6

    rep["summary"] = {
        "g3_rows_nonneg": sum(r["taylor_nonneg"] for r in g3),
        "g3_exc_pos": exc_ok,
        "g4_S_nonneg": sum(r["taylor_nonneg"] for r in g4s),
        "g4_E_nonneg": sum(r["taylor_nonneg"] for r in g4e),
        "g6_shift_nonneg": sum(r["taylor_nonneg"] for r in g6),
        "total_certificates": 35 + 1 + 35 + 35 + len(g6),
        "negative_correct_certificates": len(neg),
        "verdict": ("ALL correct Taylor certificates nonneg: published "
                    "claims SURVIVE" if not neg else "REVISION NEEDED")}
    rep["checks"] = CHECKS["n"]
    rep["status"] = "PASS" if not neg else "FAIL"
    print(json.dumps(rep, indent=1))
    print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
          file=sys.stderr)
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
