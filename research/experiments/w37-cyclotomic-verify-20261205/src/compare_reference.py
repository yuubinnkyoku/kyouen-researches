"""End-stage numerical comparison with the reference experiment
research/experiments/w37-cyclotomic-incidence-20261205.

Only that experiment's *output JSONs* are read here (as permitted); no code is imported
from it.  The reference files have to be read in their own conventions, so the
comparison is done twice:

 (a) label-invariant invariants of the 16x16 matrix N and of the incidence matrix
     (rank over Q, kernel dimension, row/column sums, Smith normal form, number of
     2-ovoids, m-solvability for m = 0..8) -- these must agree whatever the orbit
     numbering is;

 (b) an exact reproduction: the reference stores its Singer matrix and the pairing of
     its symplectic form, so the *same* geometry and the *same* group element can be
     rebuilt here.  Under that convention the reference's explicit two-ovoid orbit
     sets and all of its integer witnesses for m = 0..8 are re-verified exactly
     against an N computed by this experiment's own code.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import gf7 as g
import w37geom as G

REF = os.path.abspath(os.path.join(HERE, "..", "..",
                                   "w37-cyclotomic-incidence-20261205", "output"))
OUTDIR = os.path.abspath(os.path.join(HERE, "..", "output"))

# The reference's normalisation: B'(x,y) = x0y2 - x2y0 + x1y3 - x3y1,
# i.e. the alternating form with index pairing (0,2) and (1,3).
PAIRS = ((0, 2), (1, 3))


def bform_ref(x, y):
    s = 0
    for i, j in PAIRS:
        s += x[i] * y[j] - x[j] * y[i]
    return s % 7


def build_geometry_ref():
    pts = G.all_points()
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            if bform_ref(pts[i], pts[j]) == 0:
                lines.add(frozenset(idx[x] for x in G.span2(pts[i], pts[j])))
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    return pts, idx, lines


def orbits_of(perm, n):
    seen = [False] * n
    out = []
    for i in range(n):
        if seen[i]:
            continue
        o = []
        j = i
        while not seen[j]:
            seen[j] = True
            o.append(j)
            j = perm[j]
        out.append(o)
    return out


def snf(A):
    """Smith normal form diagonal (nonzero invariant factors) over Z."""
    A = [[int(x) for x in row] for row in A]
    m, n = len(A), len(A[0])
    res = []
    t = 0
    while t < min(m, n):
        piv = None
        for i in range(t, m):
            for j in range(t, n):
                if A[i][j]:
                    piv = (i, j)
                    break
            if piv:
                break
        if not piv:
            break
        i0, j0 = piv
        A[t], A[i0] = A[i0], A[t]
        for r in range(m):
            A[r][t], A[r][j0] = A[r][j0], A[r][t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                if A[i][t]:
                    q = A[i][t] // A[t][t]
                    for j in range(t, n):
                        A[i][j] -= q * A[t][j]
                    if A[i][t]:
                        A[t], A[i] = A[i], A[t]
                        done = False
            for j in range(t + 1, n):
                if A[t][j]:
                    q = A[t][j] // A[t][t]
                    for i in range(t, m):
                        A[i][j] -= q * A[i][t]
                    if A[t][j]:
                        for i in range(m):
                            A[i][t], A[i][j] = A[i][j], A[i][t]
                        done = False
        res.append(abs(A[t][t]))
        t += 1
    return [d for d in res if d]


def main():
    mine = json.load(open(os.path.join(OUTDIR, "verify.json")))
    ref_rank = json.load(open(os.path.join(REF, "cyclotomic_rank.json")))
    ref_orbit = json.load(open(os.path.join(REF, "orbit_counts.json")))
    ref_rank_fmx = json.load(open(os.path.join(REF, "cyclotomic_rank_fmx.json")))
    ref_orbit_fmx = json.load(open(os.path.join(REF, "orbit_counts_fmx.json")))
    ref_val = json.load(open(os.path.join(REF, "validate_three_cover_fmx.json")))

    N = np.array(mine["claim3"]["N"], dtype=np.int64)
    comp = mine["claim3"]["component_ranks"]
    ref_comp = {k: v["rank_over_Q_component"] for k, v in ref_rank["components"].items()}
    comp_by_char_order = {"1": comp["order_1"], "5": comp["order_5"], "25": comp["order_25"]}

    out = {
        "reference_experiment": "research/experiments/w37-cyclotomic-incidence-20261205",
        "reference_files_read": ["cyclotomic_rank.json", "cyclotomic_rank_fmx.json",
                                 "orbit_counts.json", "orbit_counts_fmx.json",
                                 "validate_three_cover_fmx.json"],
        "label_invariant_comparison": {
            "rank_M": {"mine_exact_over_Q": mine["claim2"]["rank"],
                       "reference_mod_p": ref_rank["rank_M"],
                       "agree": mine["claim2"]["rank"] == ref_rank["rank_M"] == 225},
            "component_ranks": {"mine_exact_over_Q": comp, "reference_mod_p": ref_comp,
                                "agree": bool(comp_by_char_order == ref_comp)},
            "component_dims": {"mine": mine["claim3"]["component_dims"],
                               "reference": {k: v["dim_component"]
                                             for k, v in ref_rank["components"].items()}},
            "sum_component_ranks": {"mine": mine["claim3"]["component_ranks_sum"],
                                    "reference": ref_rank["sum_component_ranks"]},
            "point_orbit_sizes": {"mine": mine["claim3"]["point_orbits"]["sizes_multiset"],
                                  "reference": ref_rank["point_orbit_sizes"][:3] + ["..."]},
            "line_orbit_sizes": {"mine": mine["claim3"]["line_orbits"]["sizes_multiset"],
                                 "reference": ref_rank["line_orbit_sizes"][:3] + ["..."]},
            "rank_N": {"mine": mine["claim3"]["rank_N"]["rank"],
                       "reference": ref_orbit["rank_N"],
                       "agree": mine["claim3"]["rank_N"]["rank"] == ref_orbit["rank_N"]},
            "kernel_dim_N": {"mine": 16 - mine["claim3"]["rank_N"]["rank"],
                             "reference": ref_orbit["kernel_dim"]},
            "row_sums_N": {"mine": mine["claim3"]["N_row_sums"],
                           "reference": "8 (row_sums_all_8: %s)" % ref_orbit["checks"]["row_sums_all_8"]},
            "col_sums_N": {"mine": mine["claim3"]["N_col_sums"],
                           "reference": "8 (col_sums_all_8: %s)" % ref_orbit["checks"]["col_sums_all_8"]},
            "smith_normal_form_N": {"mine": snf(N.tolist()),
                                    "reference_invariant_factors_nonzero":
                                        ref_orbit["invariant_factors_nonzero"]},
            "num_two_ovoids": {"mine": mine["claim4"]["num_two_ovoids"],
                               "reference": ref_orbit["checks"]["num_two_ovoids"]},
            "two_ovoids_partition": {"mine": mine["claim4"]["partition"]["union_size"] == 16
                                     and mine["claim4"]["partition"]["pairwise_disjoint"],
                                     "reference":
                                         ref_orbit["checks"]["two_ovoids_partition_16_orbits"]},
            "integer_solvable_m0_to_m8": {
                "mine": [mine["claim5"]["m_values"][str(m)]["feasible"] for m in range(9)],
                "reference": [ref_orbit["integer_solvability"][str(m)]["integer_solution_exists"]
                              for m in range(9)],
            },
            "m1_feasible": {"mine": mine["claim5"]["m1_feasible"],
                            "reference": ref_orbit["integer_solvability"]["1"]
                                          ["integer_solution_exists"]},
        },
    }

    # ---------------------------------------------------------------- (b) exact replay
    pts, idx, lines = build_geometry_ref()
    Xref = ref_rank["singer_matrix"]
    Jref = [[0] * 4 for _ in range(4)]
    for i, j in PAIRS:
        Jref[i][j] = 1
        Jref[j][i] = 6
    preserves = g.matmul(g.matmul(g.transpose(Xref), Jref), Xref) == Jref
    perm = [idx[G.normalise(g.matvec(Xref, p))] for p in pts]
    po = orbits_of(perm, len(pts))
    lidx = {l: i for i, l in enumerate(lines)}
    lperm = [lidx[frozenset(perm[p] for p in l)] for l in lines]
    lo = orbits_of(lperm, len(lines))
    p2l = [[] for _ in range(len(pts))]
    for li, l in enumerate(lines):
        for p in l:
            p2l[p].append(li)
    l2o = [0] * len(lines)
    for k, o in enumerate(lo):
        for L in o:
            l2o[L] = k
    N2 = np.zeros((16, 16), dtype=np.int64)
    for k in range(16):
        for j in range(16):
            N2[k, j] = {sum(1 for L in p2l[P] if l2o[L] == k) for P in po[j]}.pop()
    two2 = sorted(tuple(S) for S in __import__("itertools").combinations(range(16), 4)
                  if all(int(sum(N2[k][j] for j in S)) == 2 for k in range(16)))
    ref_two = sorted(tuple(s) for s in ref_orbit["two_ovoid_orbit_sets"])
    witnesses = {}
    for m in range(9):
        w = ref_orbit["bounded_witnesses"][str(m)]["witness"]
        ok = bool(np.array_equal(N2 @ np.array(w, dtype=np.int64),
                                 25 * m * np.ones(16, dtype=np.int64))
                  and min(w) >= 0 and max(w) <= 25)
        witnesses[str(m)] = {"c": w, "sum_c": int(sum(w)), "verified_exactly": ok}
    out["exact_replay_in_reference_convention"] = {
        "reference_form": "B'(x,y) = x0y2 - x2y0 + x1y3 - x3y1 (pairing (0,2),(1,3))",
        "reference_singer_matrix": Xref,
        "reference_singer_matrix_is_symplectic_for_that_form": bool(preserves),
        "reference_singer_matrix_order": g.order(Xref),
        "point_orbits": [len(o) for o in po],
        "line_orbits": [len(o) for o in lo],
        "my_two_ovoid_sets_in_reference_convention": [list(s) for s in two2],
        "reference_two_ovoid_sets": [list(s) for s in ref_two],
        "two_ovoid_sets_identical": two2 == ref_two,
        "reference_witnesses_reverified": witnesses,
        "all_reference_witnesses_valid": all(v["verified_exactly"] for v in witnesses.values()),
        "my_rank_N_in_reference_convention": int(__import__("exactrank").bareiss_rank(N2)),
    }
    out["exact_replay_in_reference_convention"]["N_in_reference_convention"] = N2.tolist()

    out["notes"] = [
        "The reference stores only a mod-p rank (p = 2147483647) for M and for the three "
        "components, and argues that the three modular ranks sum to rank(M) = 225, which "
        "forces each to equal the rational rank.  This experiment determines all four "
        "ranks exactly over Q (Bareiss elimination plus modular lower bound plus verified "
        "integer null vectors); the values coincide.",
        "The reference's Singer matrix is symplectic for the form with index pairing "
        "(0,2),(1,3), not for the pairing (0,1),(2,3) used here, so the orbit numbering "
        "differs.  Rebuilding the geometry with the reference's normalisation and its "
        "Singer matrix reproduces its two-ovoid orbit sets and all of its integer "
        "witnesses exactly (see exact_replay_in_reference_convention).",
        "orbit_counts.json also stores 'diagonal_of_N', which is not the diagonal of the "
        "raw 16x16 orbit-incidence matrix (that diagonal is non-negative, and my raw "
        "diagonal in the reference's own convention is [1,1,1,0,0,1,0,1,0,0,0,0,0,1,1,1]);"
        " it does not affect any of the five claims.",
        "validate_three_cover_fmx.json records an aggregate vector (75,...,75) for m = 3 "
        "coming from a different (line-side) search; it is consistent with the m = 3 "
        "feasibility found here, but it is not used as evidence for any claim.",
    ]
    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, "comparison.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out["exact_replay_in_reference_convention"], indent=1)[:2500])
    print("wrote", os.path.join(OUTDIR, "comparison.json"))


if __name__ == "__main__":
    main()
