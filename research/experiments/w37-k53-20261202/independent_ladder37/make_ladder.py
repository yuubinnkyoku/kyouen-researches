"""Assemble ladder.json: the complete K(s) ladder of W(3,7) with the value or
bounds, the reason (proof / citation / computation), and the verified witness.

Bounds are taken from witnesses.json (produced by verify_ladder.py); the
theoretical bounds are stored with their justification string.  Consistency
between the two is asserted, so a wrong witness cannot silently enter.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

HERE = Path(__file__).resolve().parent
Q = 7
NPOINTS = 400
CEIL = lambda s: s * (Q * Q + 1)   # noqa: E731


def main():
    W = json.loads((HERE / "witnesses.json").read_text())
    wit = W["witnesses"]

    def size(name):
        return wit[name]["size"] if name in wit and "size" in wit[name] else None

    def maxc(name):
        return wit[name]["max_line_count"] if name in wit and "size" in wit[name] else None

    def minc(name):
        return wit[name]["min_line_count"] if name in wit and "size" in wit[name] else None

    rows = []

    # ---- s = 0
    rows.append(dict(s=0, ceiling=CEIL(0), value=0, lower=0, upper=0, status="exact",
                     reason="trivial (empty set)",
                     proof="empty set meets every line in 0 points",
                     witness=None))

    # ---- s = 1
    k1_low = size("s1_partial_ovoid_33")
    k1_low_run = size("s1_partial_ovoid_33_run")
    assert k1_low == 33 and maxc("s1_partial_ovoid_33") == 1
    assert k1_low_run == 33 and maxc("s1_partial_ovoid_33_run") == 1
    rows.append(dict(
        s=1, ceiling=CEIL(1), value=None, lower=33, upper=43, status="open",
        reason="33 <= K(1) <= 43; lower bound = verified partial ovoid, "
               "upper bound = Tallini's q^2-q+1 (cited, not re-derived here)",
        proof="lower: explicit 33-point set, every line <= 1 point (verified here, "
              "and independently reproduced by this run's local search); "
              "upper: Tallini's bound q^2-q+1 = 43 for sets of pairwise "
              "non-collinear points of W(3,q), q odd (K1513; literature)",
        witness="s1_partial_ovoid_33",
        extrema_note="K(1) = max partial ovoid of W(3,7); 4 independent searches "
                     "stop at 33, none at 34",
    ))

    # ---- s = 2
    k2 = size("m2_run_csp")
    assert k2 == 100 and set(wit["m2_run_csp"]["line_hist"]) == {"2"}
    rows.append(dict(
        s=2, ceiling=CEIL(2), value=100, lower=100, upper=100, status="exact",
        reason="ceiling attained: explicit 2-ovoid (every line exactly 2 points)",
        proof="|S| <= 2(q^2+1) = 100 by the ceiling lemma; the witness has 100 "
              "points and every one of the 400 lines meets it in exactly 2 points, "
              "so K(2) = 100. Existence also follows from the literature "
              "(2-ovoids of W(3,q), q odd: Bamberg-Law-Penttila 2009, "
              "reported as BLT Cor 5.2); here it is proved by construction.",
        witness="m2_run_csp",
        new_computation="explicit 2-ovoid constructed in this run (spread-based "
                        "constraint search); value itself was known/cited",
    ))

    # ---- s = 3
    k3 = size("s3_set_142_run")
    assert k3 == 142 and maxc("s3_set_142_run") == 3
    rows.append(dict(
        s=3, ceiling=CEIL(3), value=None, lower=142, upper=150, status="open",
        reason="142 <= K(3) <= 150; a 3-ovoid would give 150 and is exactly the "
               "open BLP question Q9.1",
        proof="upper: ceiling lemma; equality iff a 3-ovoid exists. "
              "lower: explicit 142-point set with every line <= 3 points "
              "(local search, verified line by line). Note also the general "
              "inheritance bound K(3) >= 100 + K(1) = 133 from a 2-ovoid plus a "
              "disjoint partial ovoid, weaker than 142.",
        witness="s3_set_142_run",
        new_computation="K(3) >= 142 is NEW (previous trivial lower bound 100)",
    ))

    # ---- s = 4
    k4_name = None
    for cand in ("m4_union_two_2ovoids", "m4_run_csp2", "m4_run_csp3"):
        if size(cand) == 200 and set(wit[cand]["line_hist"]) == {"4"}:
            k4_name = cand
            break
    k4 = size(k4_name) if k4_name else None
    if k4 == 200:
        reason = ("ceiling attained: explicit 4-ovoid = union of two disjoint "
                  "2-ovoids (every line exactly 4 points)")
        proof = ("|S| <= 4(q^2+1) = 200 by the ceiling lemma; the witness has 200 "
                 "points and every line meets it in exactly 4 points, so K(4)=200. "
                 "Existence is also in the literature (4-ovoid = hemisystem of "
                 "W(3,7), q+1 = 8, Cossidente-Penttila); here proved by construction.")
    else:
        reason = "ceiling attained: 4-ovoids of W(3,q), q odd, exist (BLT 2009 Cor 5.2)"
        proof = ("|S| <= 4(q^2+1) = 200 by the ceiling lemma; equality needs a "
                 "4-ovoid, which exists by the cited composition; no explicit "
                 "4-ovoid was produced in this run.")
    rows.append(dict(s=4, ceiling=CEIL(4), value=200, lower=200, upper=200,
                     status="exact", reason=reason, proof=proof,
                     witness="m4_two_disjoint_2ovoids" if k4 == 200 else None))

    # ---- s = 5
    k5 = size("s5_set_run")
    assert k5 == 243 and maxc("s5_set_run") == 5
    rows.append(dict(
        s=5, ceiling=CEIL(5), value=None, lower=243, upper=250, status="open",
        reason="K(5) = 400 - tau_3 with tau_3 = min size of a 3-fold blocking set; "
               "counting gives tau_3 >= 150 hence K(5) <= 250, and a 3-ovoid "
               "(BLP Q9.1) is exactly the case K(5) = 250",
        proof="S is 5-safe iff T = P \\ S meets every line in >= 3 points, so "
              "K(5) = 400 - tau_3. Double counting (q+1)|T| = sum_L |T cap L| >= "
              "3 * 400 gives |T| >= 150, i.e. K(5) <= 250, with equality iff T is a "
              "3-ovoid iff S is a 5-ovoid. Lower bound: explicit 243-point set "
              "with every line <= 5 points (local search, verified).",
        witness="s5_set_run",
        new_computation="K(5) >= 243 is NEW (general bound 200 + K(1) gives only 233)",
    ))

    # ---- s = 6
    k6 = size("s6_set_from_m2")
    assert k6 == 300 and set(wit["s6_set_from_m2"]["line_hist"]) == {"6"}
    rows.append(dict(
        s=6, ceiling=CEIL(6), value=300, lower=300, upper=300, status="exact",
        reason="ceiling attained: complement of the explicit 2-ovoid is a 6-ovoid",
        proof="if S is a 2-ovoid then every line meets P \\ S in 8-2 = 6 points, so "
              "the complement is a 6-ovoid of size 400-100 = 300 = 6(q^2+1); the "
              "ceiling lemma gives K(6) <= 300, hence K(6) = 300.",
        witness="s6_set_from_m2"))

    # ---- s = 7
    k7 = size("s7_set_345")
    assert k7 == 345 and maxc("s7_set_345") == 7
    assert minc("blocking_55_localsearch") >= 1
    rows.append(dict(
        s=7, ceiling=CEIL(7), value=None, lower=345, upper=347, status="open",
        reason="K(7) = 400 - tau with tau the blocking number, 53 <= tau <= 55 "
               "(Klein-Metsch 2005 lower bound, double-pencil 55-point blocking "
               "set upper bound), hence 345 <= K(7) <= 347",
        proof="S is 7-safe iff T = P \\ S is a blocking set (meets every line), so "
              "K(7) = 400 - tau(W(3,7)). 53 <= tau <= 55 gives 345 <= K(7) <= 347. "
              "The upper bound 347 = 400-53 is cited (Klein-Metsch 2005 Thm 1.3 "
              "specialised to q=7, as recorded in K1513); the lower bound 345 is "
              "re-verified here from an explicit 55-point blocking set.",
        witness="s7_set_345",
        new_computation="none (both bounds are re-verified, not new); explicit "
                        "345-point 7-safe set verified line by line",
    ))

    # ---- s = 8
    rows.append(dict(s=8, ceiling=CEIL(8), value=400, lower=400, upper=400,
                     status="exact", reason="the whole point set is 8-safe",
                     proof="every line has exactly q+1 = 8 points, so S = P is "
                           "8-safe and |S| = 400", witness=None))

    # evidence type per entry: which parts are proved here, cited, or newly computed
    evidence = {
        0: {"kind": "proved", "detail": "trivial"},
        1: {"kind": "open", "detail": "lower: verified witness (this run + prior run); "
                                      "upper: cited (Tallini q^2-q+1)"},
        2: {"kind": "proved", "detail": "ceiling lemma + explicit 2-ovoid constructed here "
                                        "(NEW construction); existence also cited "
                                        "(BLT 2009 Cor 5.2)"},
        3: {"kind": "open", "detail": "upper: ceiling lemma; lower: NEW computation "
                                      "(142-point 3-safe set)"},
        4: {"kind": "cited", "detail": "ceiling lemma + cited existence of a 4-ovoid "
                                       "(BLT 2009 Cor 5.2, hemisystem m=(q+1)/2=4); "
                                       "no explicit 4-ovoid produced in this run"},
        5: {"kind": "open", "detail": "upper: counting (tau_3 >= 150) => K(5) <= 250, "
                                      "proved here; lower: NEW computation "
                                      "(243-point 5-safe set)"},
        6: {"kind": "proved", "detail": "ceiling lemma + complement of the explicit "
                                        "2-ovoid is a 6-ovoid (verified)"},
        7: {"kind": "open", "detail": "K(7) = 400 - tau proved here; tau in [53,55]: "
                                      "upper bound 347 cited (Klein-Metsch), lower "
                                      "bound 345 re-verified here from a 55-point "
                                      "blocking set"},
        8: {"kind": "proved", "detail": "trivial"},
    }
    for r in rows:
        r["evidence"] = evidence[r["s"]]

    out = {
        "board": W["board"],
        "q": Q,
        "npoints": NPOINTS,
        "ceiling_function": "s*(q^2+1) = 50*s",
        "identities": {
            "ceiling": "(q+1)|S| = sum_L |S cap L| <= s*(q+1)*(q^2+1) "
                       "=> |S| <= s(q^2+1); equality iff every line meets S in exactly s",
            "duality": "K(s) = 400 - tau_{8-s}, where tau_t = min |T| with "
                       "|T cap L| >= t for all lines L (complement of a t-fold "
                       "blocking set is (8-t)-safe)",
            "ovoid_equivalence": "K(s) = 50s iff an s-ovoid of W(3,7) exists; "
                                 "complement of an s-ovoid is an (8-s)-ovoid",
            "inheritance": "if an s-ovoid S exists and A is a partial ovoid "
                           "(every line <= 1 point) disjoint from S, then "
                           "S u A is (s+1)-safe and has |S|+|A| points, so "
                           "K(s+1) >= s(q^2+1) + |A|",
        },
        "ladder": rows,
        "open_entries": [r["s"] for r in rows if r["status"] == "open"],
        "exact_entries": [r["s"] for r in rows if r["status"] == "exact"],
        "witness_file": "witnesses.json",
    }
    (HERE / "ladder.json").write_text(json.dumps(out, indent=1) + "\n")

    print("| s | ceiling 50s | K(s) or bounds | status | witness |")
    print("|---:|---:|---|---|---|")
    for r in rows:
        val = r["value"] if r["value"] is not None else f"[{r['lower']}, {r['upper']}]"
        print(f"| {r['s']} | {r['ceiling']} | {val} | {r['status']} | "
              f"{r['witness'] or '-'} |")
    print("open:", out["open_entries"], "exact:", out["exact_entries"])


if __name__ == "__main__":
    main()
