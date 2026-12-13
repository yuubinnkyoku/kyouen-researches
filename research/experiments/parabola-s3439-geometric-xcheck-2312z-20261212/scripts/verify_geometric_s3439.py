#!/usr/bin/env python3
# verify_geometric_s3439.py — independent GEOMETRIC verification of the
# published 10-point saturated witnesses for s(34)..s(39) <= 10
# (kit parabola-s34-39-witness-chain-2254z-20261212).
#
# Independence axis: the published kit verifies via the sum-zero reduction
# (concyclic on the parabola y=x^2  <=>  t1+t2+t3+t4 = 0). This checker does
# NOT use that equivalence. It works directly on the integer plane points
# P_t = (t, t^2) and the standard forbidden predicate of the game:
#   4 distinct points are forbidden iff det[[x^2+y^2, x, y, 1]] == 0
# (rows = the 4 points), i.e. they are concyclic or collinear.
#
# Checks per witness (t-list, claimed maxSat N):
#   G1 safety: all C(10,4)=210 4-subsets of the witness have det != 0.
#   G2 saturation at every level n = 1..45 (geometric): for every board point
#      t in [-n, n] \ W there is a witness triple whose circle/line contains
#      P_t (det == 0). The geometric maxSat is the largest n with full cover.
#   G3 agreement: geometric maxSat == claimed maxSat.
#   G4 coverage claim: for each n in 34..39 at least one witness has
#      geometric maxSat >= n  (=> s(n) <= 10 constructively).
#   G5 board sanity: witness elements are distinct integers inside [-n, n].
#
# Exact integer arithmetic only (Python ints). No floating point.
import json
import sys
from itertools import combinations

def det4(rows):
    # exact integer 4x4 determinant, cofactor expansion on the last column
    def det3(a, b, c):
        return (a[0] * (b[1] * c[2] - b[2] * c[1])
                - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0]))
    s = 0
    for r in range(4):
        minor = [[rows[i][c] for c in range(3)] for i in range(4) if i != r]
        s += ((-1) ** (r + 3)) * rows[r][3] * det3(minor[0], minor[1], minor[2])
    return s

def prow(t):
    x, y = t, t * t
    return [x * x + y * y, x, y, 1]

def main():
    kit = json.load(open(sys.argv[1]))
    witnesses = []  # (t_list, claimed_maxSat, source)
    witnesses.append((kit["seed_n33"], 33, "seed_n33 (published s(33)<=10 witness)"))
    for step in kit["chain"]:
        for w in step["witnesses"]:
            witnesses.append((w["t"], w["maxSat"], f"chain step {step['step']} (target_n={step['target_n']})"))

    results = []
    all_ok = True
    for t_list, claimed, src in witnesses:
        t_list = sorted(t_list)
        W = [prow(t) for t in t_list]
        # G5 sanity
        distinct = len(set(t_list)) == len(t_list)
        in_board = all(-claimed <= t <= claimed for t in t_list)
        # G1 safety: no forbidden 4-subset
        safe = True
        for quad in combinations(range(len(W)), 4):
            if det4([W[i] for i in quad]) == 0:
                safe = False
                break
        # G2 geometric saturation scan n = 1..45
        triples = list(combinations(range(len(W)), 3))
        triple_rows = [[W[i] for i in tri] for tri in triples]
        max_sat_geo = 0
        uncovered_by_n = {}
        for n in range(1, 46):
            uncovered = []
            for t in range(-n, n + 1):
                if t in set(t_list):
                    continue
                p = prow(t)
                blocked = any(det4([p, tr[0], tr[1], tr[2]]) == 0 for tr in triple_rows)
                if not blocked:
                    uncovered.append(t)
            if uncovered:
                uncovered_by_n[n] = uncovered
            else:
                max_sat_geo = n
        # G3 agreement with claimed maxSat
        agree = (max_sat_geo == claimed)
        ok = distinct and in_board and safe and agree
        all_ok = all_ok and ok
        results.append({
            "t": t_list, "source": src, "claimed_maxSat": claimed,
            "distinct": distinct, "in_board": in_board,
            "G1_safe_geometric": safe,
            "G2_geometric_maxSat": max_sat_geo,
            "G3_agree": agree,
            "first_uncovered_at": {n: uncovered_by_n[n] for n in sorted(uncovered_by_n) if n <= max(max_sat_geo + 1, claimed + 1)},
            "verdict": "GEOMETRIC-PASS" if ok else "GEOMETRIC-FAIL",
        })

    # G4: each n=34..39 covered by some witness with geometric maxSat >= n
    coverage = {}
    for n in range(34, 40):
        cover = [r["t"] for r in results if r["G2_geometric_maxSat"] >= n]
        coverage[n] = len(cover)
        if not cover:
            all_ok = False

    out = {
        "checker": "verify_geometric_s3439.py — independent geometric axis (integer determinant on P_t=(t,t^2)); no sum-zero reduction used",
        "results": results,
        "G4_coverage_counts_s34_39": coverage,
        "overall": "ALL GEOMETRIC CHECKS PASS" if all_ok else "FAILURE PRESENT",
    }
    print(json.dumps(out, indent=1))
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
