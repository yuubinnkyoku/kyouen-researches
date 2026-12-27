#!/usr/bin/env python3
"""Round32 scratch: classify the tracked 1176 spreads around the fixed a42 trade.

Reads tracked inputs read-only:
  research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json
  research/experiments/w37-a42-restricted-trade-round31-20261227/{witness_lines,analytic_family}.json
  tracked wplane / round31 common.verify / round31 direct-model arithmetic
Writes only under scratch/a42-classify-round32/results/.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import hashlib
import itertools
import json
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent
ROOT = SCRATCH.parents[1]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
T31 = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227"
sys.path.insert(0, str(T31))
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import certificate as C  # noqa: E402
import common as r31common  # noqa: E402  round31 verifier
import wplane  # noqa: E402

P = 7
ZERO, ONE, W = (0, 0), (1, 0), (0, 1)
F, FN, MU8, VALID = C.F, C.FN, C.MU8, C.VALID


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256_lines(S):
    return hashlib.sha256(",".join(map(str, sorted(S))).encode()).hexdigest()


def Tmap(x, y):
    return ((2 * x[0]) % P, (6 * x[1]) % P, y[0] % P, y[1] % P)


def canon(v):
    v = [c % P for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, P)
            return tuple((a * inv) % P for a in v)
    raise ValueError("zero vector")


def projectify(gens):
    return frozenset(canon([(s * gens[0][k] + t * gens[1][k]) % P for k in range(4)])
                     for s, t in itertools.product(range(P), repeat=2) if s or t)


def phi(a, s, x):
    return C.add(C.mul(a, x), C.mul((s, 0), C.pw(x, 7)))


def main():
    t_start = time.time()
    pack = json.loads(PACK.read_text())
    wl = json.loads((T31 / "witness_lines.json").read_text())
    an = json.loads((T31 / "analytic_family.json").read_text())
    cert = json.loads((SCRATCH / "results/cpsat_enumeration.json").read_text())
    spreads = [tuple(sorted(s)) for s in pack["spreads"]]
    ssets = [frozenset(s) for s in spreads]
    masks = [sum(1 << i for i in s) for s in spreads]
    n = len(spreads)
    assert n == 1176 == pack["n_spreads_found"]
    assert pack["all_verified_spreads"] is True and pack["all_sizes_50"] is True
    assert pack["enumeration_complete"] is True
    assert all(len(s) == 50 for s in ssets) and len(set(ssets)) == n
    flat_sorted = [l for s in sorted(spreads) for l in s]
    assert sha256_lines(flat_sorted) == pack["sha256_sorted_spreads"]
    S0idx = 8
    S0 = ssets[S0idx]
    assert len(S0) == 50

    # ---------- independent F49 -> tracked geometry reconstruction ----------
    lam = lambda a: (a[0] + a[1]) % P
    T = [tuple(t) for t in wl["T"]]
    Tset = set(T)
    assert len(Tset) == 42 and Tset == {t for t in FN if lam(t) != 0}
    assert Tset == {tuple(t) for t in an["T"]}
    R = sorted(wl["R"])
    Rset = frozenset(R)
    assert R == sorted(an["family"][0]["R_line_indices"])
    geo = wplane.build(7)
    pts = geo["pts"]
    idx_pt = {p: i for i, p in enumerate(pts)}
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    by_idx = {tuple(sorted(L)): i for i, L in enumerate(geo["iso_lines"])}
    _, clines, cthrough, _ = r31common.get_geom()
    assert lines == clines and len(lines) == 400

    def li_from_gens(gens):
        return by_idx[tuple(sorted(idx_pt[p] for p in projectify(gens)))]

    def a_line(a, s):
        return li_from_gens([Tmap(ONE, phi(a, s, ONE)), Tmap(W, phi(a, s, W))])

    def s0_line(t):
        return li_from_gens([Tmap(ONE, C.mul(t, ONE)), Tmap(W, C.mul(t, W))])

    t_param = {t: s0_line(t) for t in F}
    L_inf = li_from_gens([(0, 0, 1, 0), (0, 0, 0, 1)])
    L0 = t_param[ZERO]
    S0rec = frozenset(t_param.values()) | {L_inf}
    assert len(t_param) == 49 and len(S0rec) == 50
    assert S0rec == S0, "reconstructed S0 from T != tracked spread index 8"
    assert L_inf == 0 and L0 == 57
    assert L0 not in Rset and L_inf not in Rset
    assert sorted(t_param[t] for t in T) == R, "reconstructed R(T) != witness R"
    assert Rset <= S0
    D = sorted(S0 - Rset)
    Dset = frozenset(D)
    assert len(D) == 8 and Dset == S0 - Rset
    assert L_inf in Dset and L0 in Dset

    # Map every nonsingular (s,a) cell to its tracked graph line.
    cell_line = {}
    for s in range(1, 7):
        for a in VALID[s]:
            cell_line[(s, a)] = a_line(a, s)
    assert len(cell_line) == 246 and len(set(cell_line.values())) == 246
    assert not (set(cell_line.values()) & S0)

    # ---------- analytic c=0,2,5 witnesses: reconstruct and check ----------
    # Reconstruct independently from analytic A_s parameter sets; compare with
    # (a) stored analytic line list, (b) witness_lines canonical CP-SAT/HiGHS,
    # (c) tracked spread index A_c U D.
    analytic_A = {}
    analytic_checks = {}
    for rec in an["family"]:
        c = int(rec["c"])
        pairs = frozenset((int(s), tuple(a)) for s in range(1, 7) for a in rec["A_s"][str(s)])
        assert len(pairs) == 42
        counts = Counter(s for s, _ in pairs)
        assert counts == Counter({s: 7 for s in range(1, 7)})
        assert all(a in VALID[s] and lam(a) == (c * s) % P for s, a in pairs)
        A_lines = sorted(cell_line[(s, a)] for s, a in pairs)
        assert len(set(A_lines)) == 42 and A_lines == sorted(rec["A_line_indices"])
        # exact multiset identity for all 8 u in the F49 trace model
        mv = C.validate_multiset({s: 1 for s in range(1, 7)},
                                 [[s, [a[0], a[1]]] for s, a in sorted(pairs)],
                                 [list(t) for t in T], MU8)
        assert mv["ok"] is True
        analytic_A[c] = A_lines
        V = frozenset(A_lines) | Dset
        assert len(V) == 50
        hits = [i for i, s in enumerate(ssets) if s == V]
        assert len(hits) == 1, (c, hits)
        vidx = hits[0]
        cv = r31common.verify(A_lines, R, clines, cthrough)
        assert cv["ok"] and cv["equal_incidence"] and cv["partial_spread"] and cv["disjoint"] and cv["distinct_each"]
        assert cv["incidence_hist"] == {"0": 64, "1": 336} and cv["indecomposable"] is True
        assert cv["component_sizes"] == [[42, 42]] and cv["gamma_A_matching"] and cv["gamma_R_matching"]
        # Also check V itself is a genuine 50-line spread from geometry.
        assert len(V) == 50
        pts_union = set()
        for l in V:
            pts_union.update(lines[l])
        assert len(pts_union) == 400
        assert all(not (set(lines[x]) & set(lines[y])) for x, y in itertools.combinations(sorted(V), 2))
        analytic_checks[str(c)] = {
            "c": c,
            "A_pairs_count": len(pairs),
            "A_line_indices_reconstructed": A_lines,
            "A_lines_equal_analytic_json": True,
            "A_equals_canonical_CP_witness_A": A_lines == sorted(wl["A"]),
            "A_equals_HiGHS_witness_highs_A": A_lines == sorted(wl["highs_A"]),
            "A_size": len(A_lines),
            "A_intersection_S0": len(set(A_lines) & S0),
            "D_size": len(D),
            "A_union_D_size": len(V),
            "A_union_D_tracked_spread_index": vidx,
            "A_union_D_equals_tracked_spread_exactly": ssets[vidx] == V,
            "V_intersection_with_S0": sorted(ssets[vidx] & S0),
            "V_minus_S0_equals_A": frozenset(ssets[vidx] - S0) == frozenset(A_lines),
            "V_is_genuine_50_line_spread_direct_geometry": True,
            "trade_multiset_validation_all8u_ok": True,
            "common_verify": cv,
        }
    assert set(analytic_A) == {0, 2, 5}
    assert len({tuple(v) for v in analytic_A.values()}) == 3
    assert sorted(wl["A"]) == analytic_A[2] and sorted(wl["highs_A"]) == analytic_A[5]
    # wl A_pairs c=2 and analytic T/r references
    assert sorted((int(s), tuple(a)) for s, a in wl["A_pairs"]) == sorted(
        (int(s), tuple(a)) for s in range(1, 7) for a in an["family"][1]["A_s"][str(s)])

    # ---------- tracked spreads containing D / intersecting S0 in D ----------
    containing_D = [i for i, s in enumerate(ssets) if Dset <= s]
    intersection_exact_D = [i for i, s in enumerate(ssets) if (s & S0) == Dset]
    assert containing_D == [2, 4, 8, 13], containing_D
    assert intersection_exact_D == [2, 4, 13], intersection_exact_D
    tracked_rows = []
    side_by_index = {}
    for i in containing_D:
        A = sorted(ssets[i] - S0)
        inter = sorted(ssets[i] & S0)
        matches_c = [c for c in (0, 2, 5) if A == analytic_A[c]]
        if len(A) == 42:
            cv = r31common.verify(A, R, clines, cthrough)
            assert cv["ok"] and cv["equal_incidence"] and cv["partial_spread"] and cv["disjoint"]
            assert cv["incidence_hist"] == {"0": 64, "1": 336}
            side_by_index[i] = A
        else:
            cv = None
        tracked_rows.append({
            "tracked_index": i,
            "is_S0_index8": i == S0idx,
            "V_intersection_S0": inter,
            "V_intersection_S0_size": len(inter),
            "V_contains_D": Dset <= ssets[i],
            "V_minus_S0_A": A,
            "A_size": len(A),
            "A_is_analytic_c": matches_c,
            "A_union_D_equals_V": frozenset(A) | Dset == ssets[i],
            "common_verify_A_against_R": cv,
        })
    assert len(side_by_index) == 3 and sorted(side_by_index) == [2, 4, 13]
    # Also all tracked spreads intersect S0 in 8: exactly the same A sides?
    all_int8 = [i for i in range(n) if len(ssets[i] & S0) == 8]
    # (checked by grouping below)

    # ---------- all 1175 other tracked spreads grouped by S0 intersection ----------
    groups_all = defaultdict(list)
    groups_int8 = defaultdict(list)
    groups_int1 = defaultdict(list)
    for i in range(n):
        if i == S0idx:
            continue
        inter = frozenset(ssets[i] & S0)
        groups_all[inter].append(i)
        if len(inter) == 8:
            groups_int8[inter].append(i)
        elif len(inter) == 1:
            groups_int1[inter].append(i)
        else:
            raise AssertionError(("unexpected intersection size", i, len(inter)))
    assert len(groups_all) == len(groups_int8) + len(groups_int1)
    assert sum(len(v) for v in groups_int8.values()) == 875
    assert sum(len(v) for v in groups_int1.values()) == 300
    assert len(groups_all) == 400 and len(groups_int8) == 350 and len(groups_int1) == 50
    assert set(groups_int8[Dset]) == {2, 4, 13}
    assert sorted(groups_all[Dset]) == [2, 4, 13]
    assert groups_int1[frozenset([0])] == [33, 57, 82, 85, 110, 136]  # known example check
    mult_int8 = Counter(len(v) for v in groups_int8.values())
    mult_int1 = Counter(len(v) for v in groups_int1.values())
    mult_all = Counter(len(v) for v in groups_all.values())
    assert dict(sorted(mult_int8.items())) == {2: 175, 3: 175}
    assert dict(sorted(mult_int1.items())) == {6: 50}
    assert dict(sorted(mult_all.items())) == {2: 175, 3: 175, 6: 50}
    class_rows_int8 = [{"D": sorted(k), "members": sorted(v)} for k, v in
                       sorted(groups_int8.items(), key=lambda kv: (-len(kv[1]), sorted(kv[0])))]
    class_rows_int1 = [{"singleton_line": sorted(k)[0], "members": sorted(v)} for k, v in
                       sorted(groups_int1.items(), key=lambda kv: sorted(kv[0]))]

    # ---------- global pairwise counts / distinct trade sides ----------
    pair_hist = Counter()
    for i in range(n):
        mi = masks[i]
        for j in range(i + 1, n):
            pair_hist[(mi & masks[j]).bit_count()] += 1
    assert dict(sorted(pair_hist.items())) == {1: 176400, 8: 514500}
    assert dict(sorted(pair_hist.items())) == {int(k): v for k, v in pack["pairwise_intersection_size_histogram"].items()}
    ordered_int8 = 0
    per_spread_int8 = Counter()
    distinct_sides = set()
    for i, mi in enumerate(masks):
        for j, mj in enumerate(masks):
            if i == j:
                continue
            inter = mi & mj
            if inter.bit_count() == 8:
                ordered_int8 += 1
                per_spread_int8[i] += 1
                distinct_sides.add(mi ^ inter)  # 42-line side of U after removing shared D
    assert ordered_int8 == 1029000 == 2 * 514500
    assert len(distinct_sides) == 411600
    assert set(per_spread_int8.values()) == {875} and len(per_spread_int8) == 1176
    # Distinct unordered side-pairs (one per unordered intersection-8 spread pair).
    unordered_side_pairs = set()
    for i in range(n):
        mi = masks[i]
        for j in range(i + 1, n):
            inter = mi & masks[j]
            if inter.bit_count() == 8:
                unordered_side_pairs.add(tuple(sorted((mi ^ inter, masks[j] ^ inter))))
    assert len(unordered_side_pairs) == 514500

    # ---------- map CP-SAT fixed-y=T solutions to tracked lines/sides ----------
    assert cert["counts"]["total_solutions"] == 3
    assert cert["status"] == "OPTIMAL" and cert["timeout_or_cap_hit"] is False
    cpsat_rows = []
    for rec in cert["solutions"]:
        pairs = frozenset((int(s), tuple(a)) for s, a in rec["x"])
        assert len(pairs) == 42
        A_lines = sorted(cell_line[(s, a)] for s, a in pairs)
        assert len(A_lines) == 42
        c_from_solver = rec["matches_analytic_c"]
        assert c_from_solver in (0, 2, 5)
        assert A_lines == analytic_A[c_from_solver]
        tracked_idx = [i for i in (2, 4, 13) if side_by_index[i] == A_lines]
        assert len(tracked_idx) == 1
        cv = r31common.verify(A_lines, R, clines, cthrough)
        assert cv["ok"] and cv["partial_spread"] and cv["equal_incidence"]
        cpsat_rows.append({
            "solver_solution_idx": rec["idx"],
            "x_pairs": rec["x"],
            "validation_ok": rec["validation_ok"],
            "matches_analytic_c": c_from_solver,
            "A_line_indices": A_lines,
            "A_equals_analytic_c_A": True,
            "tracked_spread_index_V_eq_A_union_D": tracked_idx[0],
            "A_equals_tracked_V_minus_S0": side_by_index[tracked_idx[0]] == A_lines,
            "A_union_D_equals_tracked_spread_exactly": (frozenset(A_lines) | Dset) == ssets[tracked_idx[0]],
            "common_verify_ok": cv["ok"] and cv["equal_incidence"] and cv["partial_spread"]
                                  and cv["disjoint"] and cv["incidence_hist"] == {"0": 64, "1": 336},
        })
    cpsat_A_sets = {tuple(r["A_line_indices"]) for r in cpsat_rows}
    tracked_A_sets = {tuple(side_by_index[i]) for i in (2, 4, 13)}
    assert len(cpsat_A_sets) == 3 and cpsat_A_sets == tracked_A_sets

    result = {
        "schema": "a42-round32-tracked-classification-v1",
        "scope": "Fixed canonical restricted a42 trade R42=T42 subset S0=tracked spread index8, D=S0\\R eight lines; classify tracked spreads containing D and CP-SAT all fixed-y=T solutions. Read-only tracked inputs; scratch outputs only.",
        "inputs": {
            "exactcover_all_json": {"path": str(PACK.relative_to(ROOT)), "sha256": sha256_file(PACK)},
            "witness_lines_json": {"path": str((T31 / 'witness_lines.json').relative_to(ROOT)), "sha256": sha256_file(T31 / 'witness_lines.json')},
            "analytic_family_json": {"path": str((T31 / 'analytic_family.json').relative_to(ROOT)), "sha256": sha256_file(T31 / 'analytic_family.json')},
            "cpsat_enumeration_json": {"path": str((SCRATCH / 'results/cpsat_enumeration.json').relative_to(ROOT)), "sha256": sha256_file(SCRATCH / 'results/cpsat_enumeration.json')},
        },
        "tracked_pack_checks": {
            "n_spreads": n,
            "all_verified_spreads": True,
            "all_sizes_50": True,
            "enumeration_complete": True,
            "sha256_sorted_spreads_recomputed": sha256_lines(flat_sorted),
            "sha256_sorted_spreads_matches_pack": True,
            "S0_index": S0idx,
            "S0_line_indices": sorted(S0),
        },
        "geometry_reconstruction": {
            "field": "F49=F7[w]/(w^2-3), theta=3",
            "wplane_lines": len(lines),
            "T_size": len(T),
            "R_reconstructed_from_T_equals_witness_R": sorted(t_param[t] for t in T) == R,
            "S0_reconstructed_from_T_equals_tracked_index8": S0rec == S0,
            "L_inf": L_inf, "L0": L0,
            "L_inf_in_R": L_inf in Rset, "L0_in_R": L0 in Rset,
            "valid_cells_246_all_map_injectively_to_nonsingular_nonS0_lines": True,
        },
        "fixed": {
            "R_line_indices": R,
            "R_size": len(R),
            "T_size": len(T),
            "D_line_indices": D,
            "D_size": len(D),
            "D_equals_S0_minus_R": True,
            "D_contains_L_inf_and_L0": True,
        },
        "tracked_spreads_containing_D": {
            "all_tracked_indices_with_D_subset_V": containing_D,
            "count_including_S0_index8": len(containing_D),
            "non_S0_partner_indices_intersection_exactly_D": intersection_exact_D,
            "count_non_S0": len(intersection_exact_D),
            "S0_itself_contains_D_yes": Dset <= S0,
            "S0_minus_S0_is_empty_not_size42": True,
            "rows": tracked_rows,
        },
        "analytic_family_classification": analytic_checks,
        "all_other_tracked_spreads_grouped_by_intersection_with_S0": {
            "n_other_spreads": 1175,
            "intersection_size_histogram": {"1": 300, "8": 875},
            "n_distinct_intersection_sets": len(groups_all),
            "class_multiplicity_histogram_all_1175": {str(k): v for k, v in sorted(mult_all.items())},
            "note": "400 distinct intersections and multiplicity {2:175,3:175,6:50} refer to ALL 1175 other tracked spreads. The 875 eight-line partners alone have 350 distinct D and multiplicity {2:175,3:175}; the 300 singleton partners form 50 classes of size 6, one per S0 line, and do not contain D.",
        },
        "partners_intersection_size_8_only": {
            "n_partners": 875,
            "n_distinct_D_subsets_of_S0": len(groups_int8),
            "class_size_histogram": {str(k): v for k, v in sorted(mult_int8.items())},
            "fixed_D_class_members": sorted(groups_int8[Dset]),
            "fixed_D_class_size": len(groups_int8[Dset]),
            "classes": class_rows_int8,
        },
        "partners_intersection_size_1_only": {
            "n_partners": 300,
            "n_distinct_singleton_intersections": len(groups_int1),
            "class_size_histogram": {str(k): v for k, v in sorted(mult_int1.items())},
            "classes": class_rows_int1,
        },
        "global_pair_and_trade_side_counts": {
            "all_unordered_pairs_checked": 690900,
            "pairwise_line_intersection_histogram": {str(k): v for k, v in sorted(pair_hist.items())},
            "ordered_intersection8_spread_pairs_trades": ordered_int8,
            "unordered_intersection8_spread_pairs_trades": 514500,
            "distinct_42_line_trade_sides": len(distinct_sides),
            "distinct_unordered_side_pairs": len(unordered_side_pairs),
            "int8_partners_per_spread_min": min(per_spread_int8.values()),
            "int8_partners_per_spread_max": max(per_spread_int8.values()),
            "int8_partners_per_spread_all_1176_are_875": set(per_spread_int8.values()) == {875},
        },
        "cpsat_fixed_y_T_enumeration_mapped": {
            "status": cert["status"],
            "complete": cert["timeout_or_cap_hit"] is False,
            "total_x_solutions": cert["counts"]["total_solutions"],
            "solutions": cpsat_rows,
            "solver_A_line_sets_equal_tracked_V_minus_S0_sets": cpsat_A_sets == tracked_A_sets,
            "n_solver_A_sets": len(cpsat_A_sets),
            "n_tracked_partner_A_sets_for_D": len(tracked_A_sets),
            "extras_beyond_tracked_spreads_containing_D": 0,
            "verdict": "CP-SAT SearchForAllSolutions reports OPTIMAL/completed with exactly 3 x solutions; their tracked A line sets are exactly {V\\S0 : tracked V with V intersect S0 = D} = {A_c5(V2), A_c2(V4), A_c0(V13)}; no extras.",
        },
        "elapsed_seconds": time.time() - t_start,
    }
    outpath = SCRATCH / "results/tracked_classification.json"
    outpath.write_text(json.dumps(result, indent=1))
    print("tracked spreads:", n, "S0 idx8 size50; R(T) reconstructed ok; D =", D)
    print("all tracked V containing D:", containing_D, "| non-S0 class:", intersection_exact_D)
    for r in tracked_rows:
        print("  V", r["tracked_index"], "interS0 size", r["V_intersection_S0_size"], "|A|",
              r["A_size"], "analytic c", r["A_is_analytic_c"])
    for c, r in analytic_checks.items():
        print("  c", c, "A lines match stored", r["A_lines_equal_analytic_json"], "A U D -> tracked",
              r["A_union_D_tracked_spread_index"], "common.verify ok", r["common_verify"]["ok"],
              "partial", r["common_verify"]["partial_spread"], "hist", r["common_verify"]["incidence_hist"])
    print("all other 1175 by intersection with S0: sizes", dict(Counter(len(k) for k in groups_all)),
          "distinct", len(groups_all), "multiplicity", dict(sorted(mult_all.items())))
    print("875 int8 partners: distinct D", len(groups_int8), "class size hist", dict(sorted(mult_int8.items())))
    print("300 int1 partners: distinct singleton D", len(groups_int1), "class size hist", dict(sorted(mult_int1.items())))
    print("global pair hist", dict(sorted(pair_hist.items())), "ordered int8", ordered_int8,
          "distinct 42-sides", len(distinct_sides), "distinct unordered side pairs", len(unordered_side_pairs))
    for r in cpsat_rows:
        print("  CP-SAT solution", r["solver_solution_idx"], "c", r["matches_analytic_c"],
              "-> tracked V", r["tracked_spread_index_V_eq_A_union_D"], "A==V\\S0", r["A_equals_tracked_V_minus_S0"],
              "common.verify ok", r["common_verify_ok"])
    print("solver A sets == tracked V\\S0 sets:", cpsat_A_sets == tracked_A_sets, "extras 0")
    print("elapsed seconds:", round(time.time() - t_start, 3))
    print("wrote", outpath)


if __name__ == "__main__":
    main()
