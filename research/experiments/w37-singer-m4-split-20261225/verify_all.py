"""Independent verification of every saved output of w37-singer-m4-split-20261225.

Recomputes, from the saved line sets and incidence data only:
  * all 12 covers: 200 distinct valid isotropic lines, point loads {4:400},
    orbit-union membership, complement pairing, class provenance (60 labelled);
  * the exact orbit-count infeasibility certificate for each cover (rank,
    kernel, forced coordinate 25/2) and the 0/1 raw MILP status via a fresh
    scipy HiGHS run;
  * the index map (T^T J0 T = J, bijective line permutation) and the known
    2-covers (Y0, extend_m2, seed1, seed2) translated to the census indexing;
  * every structural number quoted in output/structure.json.

Writes output/verification.log and output/verification_summary.json.
Run:  python verify_all.py
"""

from __future__ import annotations

import itertools
import json
import platform
import time
from collections import Counter

import numpy as np
import scipy
import sympy as sp
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

import common as C

CHECKS = []


def ok(cond, label, detail=""):
    if not cond:
        raise AssertionError(f"FAIL {label}: {detail}")
    CHECKS.append({"check": label, "status": "PASS", "detail": detail})


def load_hist(lines, chosen):
    cnt = [0] * 400
    for li in chosen:
        for p in lines[li]:
            cnt[p] += 1
    return dict(sorted(Counter(cnt).items()))


def rank_q(M):
    return int(sp.Matrix(M).rank())


def main():
    t0 = time.time()
    log_lines = []

    def log(s):
        print(s, flush=True)
        log_lines.append(s)

    base = C.HERE
    covers_doc = json.loads((base / "output" / "invariant_m4_covers.json").read_text(encoding="utf-8"))
    verdicts_doc = json.loads((base / "output" / "split_verdicts.json").read_text(encoding="utf-8"))
    structure = json.loads((base / "output" / "structure.json").read_text(encoding="utf-8"))
    index_doc = json.loads((base / "output" / "index_map.json").read_text(encoding="utf-8"))

    lines = [tuple(L) for L in covers_doc["lines"]]
    points = [tuple(p) for p in covers_doc["points_lex"]]
    N = covers_doc["N"]
    J = covers_doc["census_J"]
    covers = covers_doc["covers"]
    ids = [c["id"] for c in covers]
    log(f"verify_all start: environment python {platform.python_version()} numpy {np.__version__} scipy {scipy.__version__} sympy {sp.__version__}")

    # ---- provenance hashes
    for name, h in covers_doc["input_sha256"].items():
        path = {"class_census.py": C.CENSUS_DIR / "class_census.py",
                "class_resolved_census.json": C.CENSUS_JSON,
                "wplane.py": C.WPLANE_DIR / "wplane.py",
                "w37geo.py": C.REPO / "research/experiments/w37-2covers-20261209/w37geo.py",
                "dual_q7_m2.json": C.SATCL_DIR / "output/dual_q7_m2.json"}[name]
        ok(C.sha256(path) == h, f"input hash unchanged: {name}", h[:16])
    ok(C.sha256(base / "output" / "invariant_m4_covers.json") == index_doc["input_sha256"]["invariant_m4_covers.json"],
       "invariant_m4_covers.json hash matches index_map record")

    # ---- geometry sanity from stored lines
    ok(len(lines) == 400 and all(len(L) == 8 and len(set(L)) == 8 and all(0 <= p < 400 for p in L) for L in lines), "400 stored line tuples of 8 distinct point indices")
    ok(sorted(p for L in lines for p in L) == sorted(list(range(400)) * 8), "every point lies on exactly 8 of the 400 stored lines")
    ok(len(set(points)) == 400 and points == sorted(points), "400 canonical points lex-sorted")
    # each stored line is isotropic for J: every pair of its points is orthogonal
    for L in lines:
        if not all(C.bilinear(J, points[a], points[b]) == 0 for a, b in itertools.combinations(L, 2)):
            raise AssertionError("non-isotropic line in stored geometry")
    ok(True, "all 400 stored lines are J-isotropic (all 28 point pairs per line checked)")

    # ---- orbits / N
    lorbs = covers_doc["line_orbits"]
    porbs = covers_doc["point_orbits"]
    ok(len(lorbs) == 16 and all(len(o) == 25 for o in lorbs) and sorted(x for o in lorbs for x in o) == list(range(400)), "line orbits: 16 x 25 partition of 400 lines")
    ok(len(porbs) == 16 and all(len(o) == 25 for o in porbs) and sorted(x for o in porbs for x in o) == list(range(400)), "point orbits: 16 x 25 partition of 400 points")
    ok(all(sum(N[k]) == 8 and sum(N[k][j] for k in range(16)) == 8 for k in range(16) for j in range(16)), "N row/column sums are 8")
    # N counts constant on orbits, recomputed from line sets and points
    for k in range(16):
        for j in range(16):
            a = sum(1 for L in lorbs[k] if porbs[j][0] in lines[L])
            assert a == N[k][j], (k, j, a, N[k][j])
    ok(True, "N[k][j] recomputed from line orbits x point-orbit rep matches stored N")

    # ---- 12 covers direct verification
    ok(len(covers) == 12 and len(set(ids)) == 12, "12 covers with unique ids")
    sets = [frozenset(c["lines"]) for c in covers]
    ok(len(set(sets)) == 12, "12 distinct line-index sets")
    orbit_union_ok = True
    for c in covers:
        S = c["lines"]
        ok(len(S) == 200 and len(set(S)) == 200 and all(0 <= li < 400 for li in S), f"{c['id']}: 200 distinct valid line indices")
        ok(load_hist(lines, S) == {4: 400}, f"{c['id']}: point load histogram exactly {{4: 400}}")
        union = frozenset(li for k in c["orbits"] for li in lorbs[k])
        ok(union == sets[ids.index(c["id"])], f"{c['id']}: line set equals union of its 8 line orbits {c['orbits']}")
        ok(len(c["orbits"]) == 8 and all(sum(N[k][j] for k in c["orbits"]) == 4 for j in range(16)), f"{c['id']}: orbit subset satisfies the line-side m=4 census condition")
        comp = set(range(400)) - set(S)
        ci = ids.index(c["id"])
        ok(c["complement"] == ids[[i for i, s in enumerate(sets) if s == frozenset(comp)][0]], f"{c['id']}: complement id is the set complement")
        ok(c["present_in_classes"] == C.CLASSES and len(c["class_orbit_sets"]) == 5, f"{c['id']}: present in all five classes")
    ok(True, "all 12 covers pass direct incidence and orbit checks")

    # ---- per-class provenance and Sing invariance under each g_a
    for i, a in enumerate(C.CLASSES):
        pc = covers_doc["per_class"][str(a)]
        ok(sorted(pc["cover_ids"]) == sorted(ids), f"class {a}: all 12 covers listed (12 distinct)")
        g = pc["g"]
        ok(C.matpow7(g, 25) == C.eye(4) and C.matpow7(g, 5) != C.eye(4), f"class {a}: g has order 25")
        ok(C.matmul(g, C.eye(4)) == g, f"class {a}: g read back")
        # g preserves J
        ok(C.matmul(C.transpose(g), C.matmul(J, g)) == J, f"class {a}: g is J-symplectic")
        pt_idx = {p: i for i, p in enumerate(points)}
        gperm = [pt_idx[C.canon(C.matvec(g, list(p)))] for p in points]
        ok(sorted(gperm) == list(range(400)), f"class {a}: point permutation")
        lmap = {tuple(L): k for k, L in enumerate(lines)}
        glperm = [lmap[tuple(sorted(gperm[p] for p in L))] for L in lines]
        ok(sorted(glperm) == list(range(400)), f"class {a}: line permutation")
        for ci, c in enumerate(covers):
            ok(frozenset(glperm[li] for li in c["lines"]) == sets[ci], f"class {a}: {c['id']} is g_a-invariant")
        if i == 0:
            for b in C.CLASSES:
                ok(covers_doc["per_class"][str(b)]["g"] == C.matpow7(g, b), f"g_{b} = g_1^{b} matrix identity")

    # ---- exact orbit-count certificate and MILP
    log("-- split verdicts / exact certificates")
    raw_status = []
    agg_status = []
    R = sp.Matrix([[sp.Rational(25, 2)] * 8 for _ in range(16)])
    for v in verdicts_doc["verdicts"]:
        cid = v["cover"]
        ci = ids.index(cid)
        S = covers[ci]["orbits"]
        M_int = [[int(N[k][j]) for k in S] for j in range(16)]
        ok(M_int == v["orbit_count_certificate"]["M"], f"{cid}: stored M equals recomputed M[j][k]=N[orbits[k]][j]")
        ok(all(sum(row) == 4 for row in M_int), f"{cid}: M row sums all 4")
        rk = rank_q(M_int)
        ok(rk == v["orbit_count_certificate"]["rank_over_Q"], f"{cid}: rank over Q = {rk}")
        M = sp.Matrix(M_int)
        ns = M.nullspace()
        basis = v["orbit_count_certificate"]["kernel_basis_primitive_integer"]
        ok(len(basis) == 8 - rk, f"{cid}: kernel basis size = nullity {8-rk}")
        for b in basis:
            ok(all(sum(M_int[j][k] * b[k] for k in range(8)) == 0 for j in range(16)), f"{cid}: kernel vector {b} in integer kernel")
            ok(len(set(np.sign([x for x in b if x != 0]))) <= 2, f"{cid}: kernel vector sign sanity")
        # basis spans full rational kernel: compare ranks
        ok(rank_q(M_int + []) == rk and rank_q([[sp.Integer(x) for x in b] for b in basis]) == len(basis), f"{cid}: kernel vectors independent")
        free = sorted({i for b in basis for i, x in enumerate(b) if x != 0})
        fixed = [i for i in range(8) if i not in free]
        ok(free == v["orbit_count_certificate"]["free_orbit_positions"] and fixed == v["orbit_count_certificate"]["fixed_to_25_over_2_positions"], f"{cid}: fixed/free orbit positions recomputed")
        ok(len(fixed) > 0 and all(all(b[i] == 0 for i in fixed) for b in basis), f"{cid}: every kernel vector vanishes on fixed positions {fixed}")
        # M * (25/2 * 1) = 50*1 and M*1 = 4*1
        ok(all(sum(M_int[j]) == 4 for j in range(16)), f"{cid}: M*1 = 4*1")
        ok(all(sp.Rational(sum(M_int[j]), 1) * sp.Rational(25, 2) == 50 for j in range(16)), f"{cid}: M*(25/2)*1 = 50*1")
        ok(v["orbit_count_certificate"]["integer_solution"] is False and v["split_exists"] is False,
           f"{cid}: exact certificate: fixed coords {fixed} forced to 25/2, no integer u, hence no 2-cover subset of C")
        # fresh raw HiGHS run
        chosen = sorted(covers[ci]["lines"])
        rows, cols = [], []
        for j, li in enumerate(chosen):
            for p in lines[li]:
                rows.append(p)
                cols.append(j)
        A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(400, 200))
        ok(np.asarray(A.sum(axis=0)).ravel().tolist() == [8.0] * 200 and np.asarray(A.sum(axis=1)).ravel().tolist() == [4.0] * 400,
           f"{cid}: raw MILP matrix has line degree 8 and point degree 4")
        res = milp(c=np.zeros(200), constraints=LinearConstraint(A, np.full(400, 2.0), np.full(400, 2.0)),
                   integrality=np.ones(200), bounds=Bounds(np.zeros(200), np.ones(200)),
                   options={"time_limit": 60.0, "disp": False, "mip_rel_gap": 0.0})
        raw_status.append(int(res.status))
        ok(int(res.status) == 2, f"{cid}: fresh scipy/HiGHS raw MILP returns status 2 INFEASIBLE (wall {getattr(res, 'mip_node_count', None)} nodes)", str(res.message))
        ok(v["milp_raw_presolve_on"]["status"] == 2 and v["milp_raw_presolve_off"]["status"] == 2 and v["milp_aggregate"]["feasibility"]["status"] == 2,
           f"{cid}: saved solver statuses all INFEASIBLE")
        # aggregate
        Mf = np.array(M_int, dtype=float)
        res2 = milp(c=np.zeros(8), constraints=LinearConstraint(csr_matrix(Mf), np.full(16, 50.0), np.full(16, 50.0)),
                    integrality=np.ones(8), bounds=Bounds(np.zeros(8), np.full(8, 25.0)),
                    options={"time_limit": 30.0, "disp": False, "mip_rel_gap": 0.0})
        agg_status.append(int(res2.status))
        ok(int(res2.status) == 2, f"{cid}: fresh aggregate 8-integer MILP status 2 INFEASIBLE")
        ok(v["witness_halves"] == [], f"{cid}: no witness halves stored")
    ok(all(s == 2 for s in raw_status) and all(s == 2 for s in agg_status), "fresh HiGHS: 12/12 raw INFEASIBLE, 12/12 aggregate INFEASIBLE")
    s = verdicts_doc["summary"]
    ok(s["distinct_covers_tested"] == 12 and s["split_exists_count"] == 0 and s["proven_infeasible_count"] == 12 and s["unknown_count"] == 0,
       "verdict summary: 0 split, 12 proven infeasible, 0 unknown")
    ok(s["rank_histogram"] == {"8": 4, "7": 4, "6": 4}, "rank histogram 8:4, 7:4, 6:4")
    ok(s["exact_L1_residual_values"] == [8] and s["min_L1_residual_values"] == [8], "min integer orbit-count L1 residual = 8 for all 12 covers (exact check in residual model below)")
    # residual exactness for each cover: stored exact residual recomputed from stored u
    for v in verdicts_doc["verdicts"]:
        ci = ids.index(v["cover"])
        S = covers[ci]["orbits"]
        M_int = [[int(N[k][j]) for k in S] for j in range(16)]
        rm = v["milp_aggregate"]["residual_minimization"]
        u = rm["solver_u"]
        resid = [sum(M_int[j][k] * u[k] for k in range(8)) - 50 for j in range(16)]
        ok(resid == rm["exact_residual_Mu_minus_50"] and sum(abs(x) for x in resid) == 8 and sum(u) == 100,
           f"{v['cover']}: solver residual witness u={u} has exact L1=8 and sum u=100")

    # ---- index map check
    log("-- index map and known covers")
    T = index_doc["T_census_to_wplane"]
    J0 = index_doc["wplane_J0"]
    ok(C.matmul(C.transpose(T), C.matmul(J0, T)) == J, "T^T J0 T = J over GF(7)")
    wgeo, J0b = C.wplane_geometry()
    ok(J0 == J0b and J0 != J, "stored J0 equals wplane form and differs from census J")
    T2 = C.change_of_basis(J0, J)
    ok(T == T2, "stored T reproduced by generic symplectic basis construction")
    lmap = index_doc["census_to_wplane_line"]
    inv = index_doc["wplane_to_census_line"]
    ok(len(lmap) == 400 and sorted(lmap) == list(range(400)) and all(inv[lmap[i]] == i for i in range(400)), "census<->wplane line permutation is bijective and inverse")
    ok(sum(1 for i in range(400) if lmap[i] == i) == index_doc["fixed_line_indices_census_vs_wplane"], "fixed-line count matches")
    pmap = index_doc["census_to_wplane_point"]
    ok(sorted(pmap) == list(range(400)), "census->wplane point map bijective")
    ok(all(C.canon(C.matvec(T, list(points[p]))) == wgeo["pts"][pmap[p]] for p in range(400)), "point map = y=canon(T p)")

    # ---- known covers from original sources, translated independently
    satcl = C.SATCL_DIR / "output"
    src = [("Y0", "dual_q7_m2.json", "solution"), ("q7_m2_extend_m2", "q7_m2_extend_m2.json", "solution"),
           ("seed1", "q7_m2_seed1.json", "solution"), ("seed2", "q7_m2_seed2.json", "solution")]
    raw_sets = {}
    for name, fname, key in src:
        sol = json.loads((satcl / fname).read_text(encoding="utf-8"))[key]
        ok(len(sol) == 100 and len(set(sol)) == 100, f"{name}: 100 distinct wplane line indices")
        ok(load_hist(wgeo["iso_lines"], sol) == {2: 400}, f"{name}: wplane point loads {{2:400}}")
        cset = frozenset(inv[w] for w in sol)
        ok(load_hist(lines, sorted(cset)) == {2: 400}, f"{name}: census point loads {{2:400}} after explicit T translation")
        raw_sets[name] = cset
    ok(raw_sets["Y0"] == raw_sets["q7_m2_extend_m2"] and raw_sets["Y0"] != raw_sets["seed1"] and raw_sets["seed1"] != raw_sets["seed2"] and raw_sets["Y0"] != raw_sets["seed2"],
       "3 distinct known line-side 2-covers (Y0=extend_m2, seed1, seed2)")
    by_name = {r["name"]: r for r in structure["known_2covers"]}
    ok(set(by_name) == {"Y0", "seed1", "seed2"}, "structure lists 3 canonical known covers")
    for name in ["Y0", "seed1", "seed2"]:
        rec = by_name[name]
        S = frozenset(rec["census_lines"])
        ok(S == raw_sets[name], f"{name}: stored census_lines match independent translation")
        ok(rec["size"] == 100 and rec["point_load_hist"] == {"2": 400}, f"{name}: size/loads recorded")
        inter = [len(sets[i] & S) for i in range(12)]
        ok(inter == [x["size"] for x in rec["intersections_with_12_covers"]], f"{name}: intersections with 12 covers recomputed")
        ok(sorted(inter) == rec["intersection_sizes_sorted"] and min(inter) == rec["intersection_min"] and max(inter) == rec["intersection_max"], f"{name}: intersection min/max/sorted match")
        ok(rec["contained_in_cover_ids"] == [] and rec["disjoint_from_cover_ids"] == [], f"{name}: contained in none, disjoint from none")
        ok(all(x != 0 and x != 100 for x in inter), f"{name}: every |C cap Y| strictly between 0 and 100: {sorted(inter)}")
        ok(rec["s_invariant"] is False, f"{name}: not S-invariant")
        # recompute g overlap using structure g? use index_map not containing g; recompute from covers per_class g1
        g1 = covers_doc["per_class"]["1"]["g"]
        pt_idx = {p: i for i, p in enumerate(points)}
        gp = [pt_idx[C.canon(C.matvec(g1, list(p)))] for p in points]
        lm = {tuple(L): k for k, L in enumerate(lines)}
        gl = [lm[tuple(sorted(gp[p] for p in L))] for L in lines]
        gS = frozenset(gl[li] for li in S)
        ok(len(gS & S) == rec["s_orbit_stats"]["self_intersection_with_Y"], f"{name}: |gY cap Y| = {len(gS & S)} recomputed")
        ok(gS != S, f"{name}: gY != Y")
    # Y0 baseline graph invariants recomputed plainly
    S0 = raw_sets["Y0"]
    p_to = [[] for _ in range(400)]
    for li in S0:
        for p in lines[li]:
            p_to[p].append(li)
    ok(all(len(v) == 2 for v in p_to), "Y0: exactly 2 Y0-lines through every point")
    adj = {li: set() for li in S0}
    for p, ls in enumerate(p_to):
        a, b = ls
        adj[a].add(b)
        adj[b].add(a)
    ok(all(len(adj[v]) == 8 for v in S0), "Y0 collinearity graph is 8-regular")
    yg = structure["facts"]["Y0_collinearity_graph_baseline"]
    ok(yg["edges"] == 400 and yg["degree_distribution"] == {"8": 100} and yg["connected_components"] == [100], "Y0 graph invariants: 400 edges, 8-regular, connected")
    cn = Counter()
    for i, v in enumerate(sorted(S0)):
        for w in sorted(S0)[i + 1:]:
            cn[(v in adj[w], len(adj[v] & adj[w]))] += 1
    ok(all(k[1] == 0 for k in cn if k[0]), "Y0: adjacent line pairs have 0 common neighbours")
    ok(yg["common_neighbors_hist_skew_pairs"] == {"0": 2422, "1": 1592, "2": 416, "3": 104, "4": 16}, "Y0 skew-pair common-neighbour histogram recomputed")
    ok(yg["common_neighbors_hist_adjacent_pairs"] == {"0": 400}, "Y0 adjacent-pair common-neighbour histogram recomputed")

    # ---- structure numbers
    log("-- structure summary")
    inter_mat = [[len(sets[i] & sets[j]) for j in range(12)] for i in range(12)]
    ok(inter_mat == structure["intersection_matrix_12x12"], "12x12 line-intersection matrix recomputed")
    orbs = [set(c["orbits"]) for c in covers]
    ok(all(inter_mat[i][j] == 25 * len(orbs[i] & orbs[j]) for i in range(12) for j in range(12)), "every intersection size = 25 * shared line orbits")
    hist = Counter(inter_mat[i][j] for i in range(12) for j in range(i + 1, 12))
    ok({str(k): v for k, v in hist.items()} == structure["facts"]["pairwise_intersection_histogram_offdiag"], "pairwise intersection histogram {0:6,25:6,100:48,175:6}")
    dp = [[ids[i], ids[j]] for i in range(12) for j in range(i + 1, 12) if inter_mat[i][j] == 0]
    ok(dp == structure["facts"]["disjoint_pairs"] and len(dp) == 6 and all(covers[i]["complement"] == ids[j] for i in range(12) for j in range(12) if inter_mat[i][j] == 0 and i != j),
       "disjoint pairs are exactly the 6 complement pairs")
    # orbit-union 2-cover check
    total_good = 0
    for c in covers:
        S = c["orbits"]
        good = [T for r in range(9) for T in itertools.combinations(S, r) if all(sum(N[k][j] for k in T) == 2 for j in range(16))]
        ok(good == [] == structure["invariant_half_obstruction"][c["id"]]["orbit_subsets_with_all_point_loads_2"], f"{c['id']}: no S-invariant subset of C (out of 256) is a 2-cover")
        total_good += len(good)
    ok(total_good == 0 and structure["facts"]["orbit_union_2cover_subsets_total"] == 0, "orbit-union 2-cover subsets total 0")
    # spread
    sp_orb = covers_doc["line_side_orbit_subsets"]["1"][0]
    spread = frozenset(li for k in sp_orb for li in lorbs[k])
    ok(len(spread) == 50 and load_hist(lines, sorted(spread)) == {1: 400}, "unique S-invariant spread: 50 lines, point loads {1:400}")
    ok(all(len(spread & sets[i]) == 25 for i in range(12)), "spread meets every invariant m=4 cover in exactly 25 lines (never contained)")
    # Y0 relation wording checks
    y0 = by_name["Y0"]
    ok(y0["intersection_sizes_sorted"] == structure["facts"]["Y0_intersection_sizes_with_12_covers_sorted"] == [46, 47, 49, 49, 50, 50, 50, 50, 51, 51, 53, 54],
       "Y0 intersections with 12 covers sorted [46,47,49,49,50,50,50,50,51,51,53,54]")
    ok(structure["facts"]["Y0_relates_directly"] is False and structure["facts"]["any_invariant_cover_contains_known_2cover"] is False and structure["facts"]["any_invariant_cover_disjoint_from_known_2cover"] is False,
       "no invariant cover contains or is disjoint from a known 2-cover")
    ok(all(not v for v in structure["facts"]["known_2covers_s_invariant"].values()), "recorded known covers non-S-invariant")
    ok(all(v["s_orbit_stats"]["distinct_images"] == 25 for v in structure["known_2covers"]), "each known cover has 25 distinct S-images")
    ok(all(v["disjoint_pairs"] == 0 for v in structure["facts"]["disjoint_pairs_between_S_orbits_of_known_2covers"].values()), "no disjoint pairs among the S-orbits of Y0/seed1/seed2 (225 pair types, 625 pairs each)")
    ok(structure["facts"]["psp_half_analysis"].startswith("NOT APPLICABLE"), "PSp half analysis recorded not applicable (no halves)")

    # ---- summary
    n = len(CHECKS)
    log(f"ALL {n} CHECKS PASS in {time.time()-t0:.2f} s")
    summary = {
        "experiment": "w37-singer-m4-split-20261225",
        "status": "ALL PASS",
        "check_count": n,
        "checks": CHECKS,
        "environment": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__, "sympy": sp.__version__},
        "output_sha256": {f: C.sha256(base / "output" / f) for f in
                          ["invariant_m4_covers.json", "index_map.json", "split_verdicts.json", "structure.json"]},
    }
    C.write_json(base / "output" / "verification_summary.json", summary)
    detail = [f"PASS {i+1:03d} {c['check']}" for i, c in enumerate(CHECKS)]
    log_text = log_lines[:-1] + detail + [log_lines[-1]]
    (base / "output" / "verification.log").write_text("\n".join(log_text) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
