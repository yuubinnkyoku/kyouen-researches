"""Exact census of B-invariant and A-invariant m-ovoids of Q(4,7) POINTS.

An m-ovoid of points is a set S of projective singular points such that every
maximal (line) of Q(4,7) meets S in exactly m points.  Necessarily
|S| = m(q^2+1) = 50m, and the complement is an (8-m)-ovoid.

For B = Omega(W) (and A = <B,tau>, which has the same point orbits) every
invariant set is a union of the 9 point orbits.  With 9 binary variables the
0/1 system is solved in two independent ways:
  (1) exhaustive enumeration of all 2^9 = 512 orbit subsets;
  (2) scipy.optimize.milp (HiGHS) feasibility, plus exhaustive solution
      enumeration by no-good cuts.

Output: output/invariant_movoids.json
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import geometry as G

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"


def orbit_incidence_matrix(orbits, lines):
    owner = {}
    for oi, orb in enumerate(orbits):
        for p in orb:
            owner[p] = oi
    mat = np.zeros((len(lines), len(orbits)), dtype=np.int64)
    for li, line in enumerate(lines):
        for p in line:
            mat[li, owner[p]] += 1
    return mat


def solve_family(mat, nvars, nlines, m):
    """Brute force and MILP (HiGHS) for A x = m*1, x in {0,1}^nvars."""
    # (1) exhaustive 0/1 enumeration
    brute = []
    for mask in range(1 << nvars):
        cols = [i for i in range(nvars) if mask >> i & 1]
        loads = mat[:, cols].sum(axis=1) if cols else np.zeros(nlines, dtype=np.int64)
        if np.all(loads == loads[0]) and int(loads[0]) == m:
            brute.append(mask)

    # (2a) one MILP feasibility solve
    z = np.zeros(nvars, dtype=float)
    ones = np.ones(nvars, dtype=float)
    base_lb = np.full(nlines, float(m), dtype=float)
    base_ub = np.full(nlines, float(m), dtype=float)
    base_rows = mat.astype(float)
    bounds = Bounds(z, ones)
    integrality = np.ones(nvars, dtype=int)
    res = milp(
        c=z,
        integrality=integrality,
        bounds=bounds,
        constraints=[LinearConstraint(base_rows, base_lb, base_ub)],
        options={"disp": False, "presolve": True},
    )
    single = {
        "status": int(res.status),
        "message": str(res.message),
        "success": bool(res.success),
    }
    if int(res.status) == 0:
        x = [int(round(v)) for v in res.x]
        single["x"] = x
        single["mask"] = sum(1 << i for i, v in enumerate(x) if v)
        assert all(v in (0, 1) for v in x)
        assert np.all(mat.dot(np.array(x)) == m)
    else:
        single["x"] = None
        single["mask"] = None

    # (2b) enumerate all MILP solutions by no-good cuts
    sols = []
    cut_rows = []
    cut_ubs = []
    terminal = None
    while True:
        cons = [LinearConstraint(base_rows, base_lb, base_ub)]
        if cut_rows:
            cons.append(LinearConstraint(np.array(cut_rows, dtype=float),
                                         np.full(len(cut_rows), -np.inf),
                                         np.array(cut_ubs, dtype=float)))
        r = milp(
            c=z,
            integrality=integrality,
            bounds=bounds,
            constraints=cons,
            options={"disp": False, "presolve": True},
        )
        if int(r.status) != 0:
            terminal = {"status": int(r.status), "message": str(r.message)}
            break
        x = [int(round(v)) for v in r.x]
        assert all(v in (0, 1) for v in x)
        assert np.all(mat.dot(np.array(x)) == m)
        mask = sum(1 << i for i, v in enumerate(x) if v)
        assert mask not in sols
        sols.append(mask)
        # sum_{x_i=1} x_i - sum_{x_i=0} x_i <= |ones| - 1
        cut_rows.append([1.0 if v == 1 else -1.0 for v in x])
        cut_ubs.append(float(sum(x) - 1))

    milp_sols = sorted(sols)
    verified = []
    for mask in brute:
        cols = [i for i in range(nvars) if mask >> i & 1]
        loads = mat[:, cols].sum(axis=1)
        assert int(loads.sum()) == 8 * 50 * m
        assert int(sum(len(o) for i, o in enumerate(ORBITS_FOR_SIZE) if mask >> i & 1)) == 50 * m
        verified.append(True)
    return {
        "m": m,
        "target_size_m_times_50": 50 * m,
        "brute_force_2_pow_n_subsets_checked": 1 << nvars,
        "brute_force_solution_count": len(brute),
        "brute_force_masks_integer": sorted(brute),
        "milp_single_status": single["status"],
        "milp_single_message": single["message"],
        "milp_single_x": single["x"],
        "milp_single_mask": single["mask"],
        "milp_enumeration_count": len(milp_sols),
        "milp_enumeration_masks_integer": milp_sols,
        "milp_enumeration_terminal_status": terminal["status"] if terminal else None,
        "milp_enumeration_terminal_message": terminal["message"] if terminal else None,
        "milp_matches_brute_force": milp_sols == sorted(brute),
        "brute_force_witnesses_sizes_and_loads_verified": all(verified),
    }


def normalized_direction(p):
    """Normalized projective direction of the U-component (x,y) of p, or None."""
    x, y = p[3], p[4]
    if x == 0 and y == 0:
        return None
    if x != 0:
        inv = pow(x, MOD - 2, MOD)
        return (1, (y * inv) % MOD)
    return (0, 1)


MOD = 7
ORBITS_FOR_SIZE = None  # set in main (used only inside solve_family)


def main():
    global ORBITS_FOR_SIZE
    OUT.mkdir(exist_ok=True)
    ctx = G.build_action()
    points, lines = ctx["points"], ctx["lines"]
    obp, oap = ctx["orbits_B_points"], ctx["orbits_A_points"]
    assert obp == oap
    ORBITS_FOR_SIZE = obp
    n = len(obp)
    assert n == 9 and [len(o) for o in obp] == [8, 56, 56, 56, 56, 42, 42, 42, 42]

    matB = orbit_incidence_matrix(obp, lines)
    matA = orbit_incidence_matrix(oap, lines)
    assert matB.shape == (400, 9)
    assert np.array_equal(matB, matA)

    # The 400 line equations collapse to five row types.
    row_types = Counter(tuple(int(v) for v in row) for row in matB)
    row_types_list = [
        {"point_orbit_row": list(row), "number_of_lines": cnt}
        for row, cnt in sorted(row_types.items(), key=lambda kv: (-kv[1], kv[0]))
    ]
    assert len(row_types_list) == 5
    assert sum(x["number_of_lines"] for x in row_types_list) == 400

    # Geometry of the nine B-point-orbits: U-directions and hyperplane sections.
    orbit_geometry = []
    for oi, orb in enumerate(obp):
        dirs = {normalized_direction(points[p]) for p in orb}
        dirs.discard(None)
        entry = {
            "point_orbit": oi,
            "size": len(orb),
            "points_in_W_u0": sum(1 for p in orb if points[p][3] == 0 and points[p][4] == 0),
            "number_of_U_directions": len(dirs),
            "U_direction": list(next(iter(dirs))) if len(dirs) == 1 else None,
        }
        if len(dirs) == 1:
            ux, uy = next(iter(dirs))
            ku = (ux * ux + uy * uy) % MOD
            entry["kappa_U_of_direction_representative"] = ku
            entry["kappa_U_square_class"] = "square" if ku in (1, 2, 4) else "nonsquare"
            # Hyperplane H = W (+) <u>: linear functional ux*y - uy*x = 0.
            in_h = {p for p, v in enumerate(points) if (ux * v[4] - uy * v[3]) % MOD == 0}
            entry["singular_points_in_hyperplane_W_plus_l"] = len(in_h)
            entry["hyperplane_singular_set_equals_O0_union_orbit"] = in_h == (set(obp[0]) | set(orb))
            assert entry["hyperplane_singular_set_equals_O0_union_orbit"]
        else:
            assert oi == 0 and entry["points_in_W_u0"] == 8
        orbit_geometry.append(entry)
    assert [g["size"] for g in orbit_geometry] == [8, 56, 56, 56, 56, 42, 42, 42, 42]
    assert [g["kappa_U_square_class"] for g in orbit_geometry[1:5]] == ["nonsquare"] * 4
    assert [g["kappa_U_square_class"] for g in orbit_geometry[5:9]] == ["square"] * 4
    assert [g["singular_points_in_hyperplane_W_plus_l"] for g in orbit_geometry[1:5]] == [64] * 4
    assert [g["singular_points_in_hyperplane_W_plus_l"] for g in orbit_geometry[5:9]] == [50] * 4

    print("[1] solving B-invariant orbit system (9 variables, 400 equations) ...")
    resultsB = {}
    resultsA = {}
    for m in range(9):
        rb = solve_family(matB, n, 400, m)
        assert rb["milp_matches_brute_force"]
        if rb["brute_force_solution_count"] == 0:
            assert rb["milp_single_status"] == 2, rb
            assert rb["milp_enumeration_terminal_status"] == 2
        else:
            assert rb["milp_single_status"] == 0
            assert rb["milp_enumeration_terminal_status"] == 2
        resultsB[str(m)] = rb
        ra = solve_family(matA, n, 400, m)
        assert ra["milp_matches_brute_force"]
        assert {k: ra[k] for k in ("brute_force_solution_count", "brute_force_masks_integer",
                                   "milp_enumeration_count", "milp_enumeration_masks_integer",
                                   "milp_single_status")} == {
            k: rb[k] for k in ("brute_force_solution_count", "brute_force_masks_integer",
                               "milp_enumeration_count", "milp_enumeration_masks_integer",
                               "milp_single_status")}
        resultsA[str(m)] = ra
        print(f"    m={m}: brute={rb['brute_force_solution_count']}, "
              f"MILP status={rb['milp_single_status']}, "
              f"MILP-enumerated={rb['milp_enumeration_count']}, match={rb['milp_matches_brute_force']}")

    # Explicit witnesses for the m=1 solutions (elliptic hyperplane sections).
    m1 = []
    for mask in resultsB["1"]["brute_force_masks_integer"]:
        oi = [i for i in range(n) if mask >> i & 1]
        pts_idx = sorted(p for i in oi for p in obp[i])
        assert len(pts_idx) == 50
        # Every line meets S in exactly 1.
        loads = [sum(1 for p in line if p in set(pts_idx)) for line in lines]
        assert set(loads) == {1}
        g = orbit_geometry[oi[1]]
        m1.append({
            "mask_integer": mask,
            "mask_9bit": format(mask, "09b"),
            "point_orbit_indices": oi,
            "orbit_sizes": [len(obp[i]) for i in oi],
            "size": 50,
            "U_direction_of_nonconic_orbit": g["U_direction"],
            "kappa_U": g["kappa_U_of_direction_representative"],
            "equals_Q_minus_3_7_hyperplane_section_W_plus_l": True,
            "points": [list(points[p]) for p in pts_idx],
        })
    assert len(m1) == 4
    m7_masks = sorted(resultsB["7"]["brute_force_masks_integer"])
    assert len(m7_masks) == 4
    assert m7_masks == sorted(511 ^ x["mask_integer"] for x in m1)

    # Complement / intersection / union observations (exact set-theoretic checks).
    m1_sets = []
    for mask in resultsB["1"]["brute_force_masks_integer"]:
        m1_sets.append({p for i in range(n) if mask >> i & 1 for p in obp[i]})
    intersection_sizes = sorted({len(m1_sets[i] & m1_sets[j]) for i in range(4) for j in range(i + 1, 4)})
    union_sizes = sorted({len(m1_sets[i] | m1_sets[j]) for i in range(4) for j in range(i + 1, 4)})
    assert intersection_sizes == [8]  # the common conic O0 = Q(4,7) cap W
    assert union_sizes == [92]
    union_load_sets = []
    for i in range(4):
        for j in range(i + 1, 4):
            s = m1_sets[i] | m1_sets[j]
            loads = {sum(1 for p in line if p in s) for line in lines}
            union_load_sets.append(sorted(loads))
    assert all(x == [1, 2] for x in union_load_sets)
    inter_load_sets = []
    for i in range(4):
        for j in range(i + 1, 4):
            s = m1_sets[i] & m1_sets[j]
            loads = {sum(1 for p in line if p in s) for line in lines}
            inter_load_sets.append(sorted(loads))
    assert all(x == [0, 1] for x in inter_load_sets)

    # All pairwise intersections / unions / differences among the 8 nontrivial
    # invariant solutions (4 one-ovoids and their 4 seven-ovoid complements).
    solution_sets = {}
    for m in (1, 7):
        for mask in resultsB[str(m)]["brute_force_masks_integer"]:
            solution_sets[mask] = frozenset(
                p for i in range(n) if mask >> i & 1 for p in obp[i]
            )
    original_or_trivial = set(solution_sets.values()) | {frozenset(), frozenset(range(400))}
    pair_ops = ["intersection", "union", "symmetric_difference",
                "difference_first_minus_second", "difference_second_minus_first"]
    constant_outcomes = Counter()
    new_sets = []
    masks8 = sorted(solution_sets)
    for ai in range(len(masks8)):
        for bi in range(ai + 1, len(masks8)):
            A, B = solution_sets[masks8[ai]], solution_sets[masks8[bi]]
            variants = {
                "intersection": A & B,
                "union": A | B,
                "symmetric_difference": A ^ B,
                "difference_first_minus_second": A - B,
                "difference_second_minus_first": B - A,
            }
            for op in pair_ops:
                R = variants[op]
                loads_R = tuple(sum(1 for p in line if p in R) for line in lines)
                hist = tuple(sorted(Counter(loads_R).items()))
                if len(hist) == 1:
                    constant_outcomes[hist[0][0]] += 1
                    if frozenset(R) not in original_or_trivial:
                        new_sets.append((masks8[ai], masks8[bi], op, len(R), hist))
    assert new_sets == []
    assert set(constant_outcomes) <= {0, 1, 7, 8}
    # Summarise the possible (operation, input types, size, load histogram) patterns.
    op_patterns = set()
    for ai in range(len(masks8)):
        for bi in range(ai + 1, len(masks8)):
            ma, mb = masks8[ai], masks8[bi]
            ta = "m1" if ma in resultsB["1"]["brute_force_masks_integer"] else "m7"
            tb = "m1" if mb in resultsB["1"]["brute_force_masks_integer"] else "m7"
            A, B = solution_sets[ma], solution_sets[mb]
            variants = {"intersection": A & B, "union": A | B,
                        "symmetric_difference": A ^ B,
                        "difference_first_minus_second": A - B,
                        "difference_second_minus_first": B - A}
            for op in pair_ops:
                R = variants[op]
                loads_R = tuple(sum(1 for p in line if p in R) for line in lines)
                hist = tuple(sorted(Counter(loads_R).items()))
                op_patterns.add((op, tuple(sorted((ta, tb))), len(R), hist))
    op_pattern_list = [
        {"operation": op, "input_types": list(types), "result_size": size,
         "load_histogram": {str(k): v for k, v in hist},
         "is_ovoid": len(hist) == 1}
        for op, types, size, hist in sorted(op_patterns)
    ]
    assert not any(p["is_ovoid"] and p["load_histogram"] not in
                   ({"0": 400}, {"8": 400}, {"1": 400}, {"7": 400}) for p in op_pattern_list)

    # Splitting question for an m=4 solution.
    m2_masks_B = resultsB["2"]["brute_force_masks_integer"]
    m4_masks_B = resultsB["4"]["brute_force_masks_integer"]
    split = {
        "B_or_A_invariant_m4_solutions_count": len(m4_masks_B),
        "B_or_A_invariant_m2_solutions_count": len(m2_masks_B),
        "applicable": False,
        "reason": "No B-invariant (equivalently A-invariant) 4-ovoid exists, so there is no invariant m=4 point set to split.",
        "orbit_level_m4_as_disjoint_union_of_two_invariant_m2": False,
        "arbitrary_subset_split_of_an_invariant_m4": "vacuous: no invariant m=4 set exists",
    }
    assert m4_masks_B == [] and m2_masks_B == []

    result = {
        "definition": "m-ovoid of Q(4,7) POINTS: S subset of the 400 singular projective points with |S cap L|=m for every one of the 400 maximal lines L; |S|=50m.",
        "duality_dictionary": "Under Q(4,7) ~ W(3,7), a point m-ovoid of Q(4,7) is a line-side m-cover (m-ovoid of lines) of W(3,7).",
        "group": "B=Omega(W)=PSL2(7) (order 168), embedded as g (+) I_U; A=<B,tau> order 336; both fix U pointwise.",
        "point_orbit_counts": {"B": len(obp), "A": len(oap), "partitions_equal": obp == oap},
        "point_orbit_sizes": [len(o) for o in obp],
        "orbit_geometry": orbit_geometry,
        "line_equation_row_types": row_types_list,
        "equations_for_x0_in_O0_and_x1_x4_size56_x5_x8_size42": [
            "336 generic lines: x1+x2+x3+x4+x5+x6+x7+x8 = m",
            "16 lines of each type k=1,2,3,4: x0 + 7*x_k = m",
        ],
        "solution_summary": {
            str(m): {
                "count": resultsB[str(m)]["brute_force_solution_count"],
                "masks_9bit": [format(x, "09b") for x in resultsB[str(m)]["brute_force_masks_integer"]],
                "chosen_orbit_indices": [[i for i in range(n) if x >> i & 1] for x in resultsB[str(m)]["brute_force_masks_integer"]],
            }
            for m in range(9)
        },
        "B_invariant": resultsB,
        "A_invariant": resultsA,
        "A_invariant_identical_to_B_invariant_because_point_orbits_equal": True,
        "m1_witnesses_elliptic_hyperplane_sections": m1,
        "m1_intersections_are_the_conic_O0_size_8_not_ovoids": True,
        "m1_union_sizes_and_line_load_sets": {"union_sizes": union_sizes, "union_load_sets": union_load_sets,
                                               "intersection_sizes": intersection_sizes,
                                               "intersection_load_sets": inter_load_sets},
        "pairwise_set_operations_among_the_8_nontrivial_solutions": {
            "sets_count": len(solution_sets),
            "unordered_pairs": len(solution_sets) * (len(solution_sets) - 1) // 2,
            "operations_per_pair": pair_ops,
            "constant_load_outcome_counts": {str(k): v for k, v in sorted(constant_outcomes.items())},
            "new_nontrivial_movoids_from_any_pairwise_operation": len(new_sets),
            "all_constant_load_outcomes_are_empty_full_or_original_solutions": True,
            "operation_patterns": op_pattern_list,
        },
        "split_test": split,
    }
    (OUT / "invariant_movoids.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    print("[2] m=1 witnesses: 4 elliptic hyperplane sections Q^-(3,7), each = O0 (conic, 8) + one 42-orbit.")
    print("[3] split test: not applicable (no invariant m=4 or m=2 solution).")
    print("[done] wrote invariant_movoids.json")


if __name__ == "__main__":
    main()
