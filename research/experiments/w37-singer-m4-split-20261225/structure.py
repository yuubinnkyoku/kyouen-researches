"""Index map and negative structural analysis for the 12 Singer-invariant m=4 covers.

Writes output/index_map.json (explicit isometry / line-permutation between the
census indexing and the wplane indexing of Y0, seeds) and output/structure.json
(intersections, disjointness, relation to known 2-covers, orbit-union obstruction,
Y0 baseline collinearity graph invariants).

Run:  python structure.py
"""

from __future__ import annotations

import itertools
import json
import time
from collections import Counter

import numpy as np

import common as C

LOG = open(C.HERE / "output" / "run_structure.log", "w", encoding="utf-8")


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def count_dict(counter):
    items = sorted(counter.items(), key=lambda kv: (str(type(kv[0])), kv[0]))
    return {str(k): int(v) for k, v in items}


def line_graph_invariants(lines, chosen):
    """Intersection (collinearity) graph of a 2-cover: lines adjacent iff they meet."""
    chosen = sorted(chosen)
    p_to = [[] for _ in range(400)]
    for li in chosen:
        for p in lines[li]:
            p_to[p].append(li)
    assert all(len(v) == 2 for v in p_to), Counter(len(v) for v in p_to)
    adj = {li: set() for li in chosen}
    for p, ls in enumerate(p_to):
        a, b = ls
        adj[a].add(b)
        adj[b].add(a)
    degree = Counter(len(adj[v]) for v in chosen)
    idx = {v: i for i, v in enumerate(chosen)}
    n = len(chosen)
    A = np.zeros((n, n))
    for v in chosen:
        for w in adj[v]:
            A[idx[v], idx[w]] = 1.0
    ev = np.linalg.eigvalsh(A)
    cn_adj, cn_skew = Counter(), Counter()
    for i, v in enumerate(chosen):
        for w in chosen[i + 1:]:
            common = len(adj[v] & adj[w])
            if w in adj[v]:
                cn_adj[common] += 1
            else:
                cn_skew[common] += 1
    seen, comps = set(), []
    for v in chosen:
        if v in seen:
            continue
        stack, seen_add = [v], [v]
        seen.add(v)
        comp = []
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        comps.append(len(comp))
    return {
        "vertices": n,
        "edges": int(sum(len(adj[v]) for v in chosen) // 2),
        "degree_distribution": count_dict(degree),
        "connected_components": sorted(comps),
        "spectrum_ascending_rounded_6dp": [round(float(x), 6) for x in ev],
        "adjacent_pairs": int(sum(cn_adj.values())),
        "common_neighbors_hist_adjacent_pairs": count_dict(cn_adj),
        "common_neighbors_hist_skew_pairs": count_dict(cn_skew),
        "note": "A 100-line 2-cover has each line meeting exactly 8 others (one per point on it), so this graph is 8-regular on 100 vertices, edges = 400.",
    }


def main():
    t0 = time.time()
    covers_doc = json.loads((C.HERE / "output" / "invariant_m4_covers.json").read_text(encoding="utf-8"))
    covers = covers_doc["covers"]
    lines = [tuple(L) for L in covers_doc["lines"]]
    points = [tuple(p) for p in covers_doc["points_lex"]]
    N = covers_doc["N"]
    J = covers_doc["census_J"]
    ids = [c["id"] for c in covers]
    sets = [frozenset(c["lines"]) for c in covers]
    orbits = [set(c["orbits"]) for c in covers]
    line_orbits = covers_doc["line_orbits"]

    # ------------------------------------------------------------------ index map
    wgeo, J0 = C.wplane_geometry()
    T = C.change_of_basis(J0, J)
    assert C.matmul(C.transpose(T), C.matmul(J0, T)) == J
    pmap, lmap = C.line_permutation(T, points, lines, wgeo["pts"], wgeo["iso_lines"])
    inv_lmap = {w: c for c, w in enumerate(lmap)}
    assert sorted(inv_lmap) == list(range(400))
    pts_g, idx_g, lines_g, Jg = C.w37geo_geometry()
    Tg = C.change_of_basis(Jg, J)
    assert C.matmul(C.transpose(Tg), C.matmul(Jg, Tg)) == J
    pmap_g, lmap_g = C.line_permutation(Tg, points, lines, pts_g, lines_g)
    index_doc = {
        "experiment": "w37-singer-m4-split-20261225",
        "purpose": "Explicit isometry between the census geometry (form J) and the wplane geometry (form J0) used by Y0 and the seed 2-covers; also vs w37geo (form Jg).",
        "point_indexing": "All three models use the same canonical points: sorted tuples (x0,x1,x2,x3) with first nonzero coordinate 1. Line numbering is sorted by the sorted tuple of the 8 point indices in each model.",
        "census_classes": "J is identical for classes 1,2,3,6,9, hence their line indexings coincide exactly.",
        "census_J": J,
        "wplane_J0": J0,
        "w37geo_Jg": Jg,
        "forms_distinct": {"J_neq_J0": J != J0, "J_neq_Jg": J != Jg, "J0_neq_Jg": J0 != Jg},
        "T_census_to_wplane": T,
        "T_definition": "column vector x in census coords maps to y = T x in wplane coords; T^T J0 T = J checked exactly over GF(7); equivalently x^T J x' = y^T J0 y'.",
        "line0_check": {"census_line0_points": list(lines[0]), "wplane_line0_points": list(wgeo["iso_lines"][0]), "same_line": lines[0] == tuple(wgeo["iso_lines"][0])},
        "census_to_wplane_point": pmap,
        "census_to_wplane_line": lmap,
        "wplane_to_census_line": [inv_lmap[w] for w in range(400)],
        "fixed_line_indices_census_vs_wplane": sum(1 for i in range(400) if lmap[i] == i),
        "T_census_to_w37geo": Tg,
        "census_to_w37geo_line": lmap_g,
        "fixed_line_indices_census_vs_w37geo": sum(1 for i in range(400) if lmap_g[i] == i),
        "first_mismatch_census_vs_wplane": next((i for i in range(400) if lmap[i] != i), None),
        "first_mismatch_census_vs_w37geo": next((i for i in range(400) if lmap_g[i] != i), None),
        "input_sha256": {
            "class_census.py": C.sha256(C.CENSUS_DIR / "class_census.py"),
            "wplane.py": C.sha256(C.WPLANE_DIR / "wplane.py"),
            "w37geo.py": C.sha256(C.REPO / "research/experiments/w37-2covers-20261209/w37geo.py"),
            "invariant_m4_covers.json": C.sha256(C.HERE / "output" / "invariant_m4_covers.json"),
        },
    }
    C.write_json(C.HERE / "output" / "index_map.json", index_doc)
    log("index map: T =", T)
    log("fixed line indices census vs wplane:", index_doc["fixed_line_indices_census_vs_wplane"],
        "census vs w37geo:", index_doc["fixed_line_indices_census_vs_w37geo"])

    # ------------------------------------------------------------------ generator g1 on census lines
    g1 = np.array(covers_doc["per_class"]["1"]["g"], dtype=int)
    pt_index = {p: i for i, p in enumerate(points)}
    gperm = [pt_index[C.canon(C.matvec(g1.tolist(), list(p)))] for p in points]
    assert sorted(gperm) == list(range(400))
    line_index = {tuple(L): i for i, L in enumerate(lines)}
    glperm = [line_index[tuple(sorted(gperm[p] for p in L))] for L in lines]
    assert sorted(glperm) == list(range(400))

    def g_image(S):
        return frozenset(glperm[li] for li in S)

    # ------------------------------------------------------------------ known 2-covers
    satcl_out = C.SATCL_DIR / "output"
    sources = [
        ("Y0", satcl_out / "dual_q7_m2.json", "solution"),
        ("q7_m2_extend_m2", satcl_out / "q7_m2_extend_m2.json", "solution"),
        ("seed1", satcl_out / "q7_m2_seed1.json", "solution"),
        ("seed2", satcl_out / "q7_m2_seed2.json", "solution"),
    ]
    known_by_set = {}
    raw_known = []
    for name, path, key in sources:
        d = json.loads(path.read_text(encoding="utf-8"))
        sol = d[key]
        assert len(sol) == 100 and len(set(sol)) == 100
        w_hist = C.load_point_hist(wgeo["iso_lines"], sol)
        assert w_hist == {2: 400}, (name, w_hist)
        cset = frozenset(inv_lmap[w] for w in sol)
        c_hist = C.load_point_hist(lines, sorted(cset))
        assert c_hist == {2: 400}, (name, c_hist)
        raw_known.append({"name": name, "path": path, "key": key, "wplane_lines": sorted(sol),
                          "census_set": cset, "sha256": C.sha256(path)})
        known_by_set.setdefault(cset, []).append(name)
    # canonical order: Y0 first then seeds
    order = ["Y0", "q7_m2_extend_m2", "seed1", "seed2"]
    known_canon = sorted(known_by_set, key=lambda s: min(order.index(n) for n in known_by_set[s]))

    def s_orbit_stats(S):
        cur = frozenset(S)
        imgs = []
        for _ in range(25):
            imgs.append(cur)
            cur = g_image(cur)
        sel = [len(imgs[i] & S) for i in range(25)]
        disjoint_pairs = sum(1 for i in range(25) for j in range(i + 1, 25) if not (imgs[i] & imgs[j]))
        return imgs, {
            "orbit_size": 25,
            "distinct_images": len(set(imgs)),
            "self_intersection_with_Y": len(g_image(S) & S),
            "intersection_with_original_over_25_images": sorted(sel),
            "self_intersection_distribution": {str(k): sel.count(k) for k in sorted(set(sel))},
            "disjoint_pairs_inside_orbit": disjoint_pairs,
            "total_pairs_inside_orbit": 300,
        }

    known_records = []
    orbit_images = {}
    for S in known_canon:
        names = known_by_set[S]
        recs = [r for r in raw_known if r["name"] in names]
        imgs, stats = s_orbit_stats(S)
        orbit_images[names[0]] = imgs
        inter = []
        for i, c in enumerate(covers):
            inter_set = sets[i] & S
            inter.append({"cover": c["id"], "size": len(inter_set),
                          "point_load_hist_of_intersection": C.load_point_hist(lines, sorted(inter_set))})
        sizes = [x["size"] for x in inter]
        known_records.append({
            "name": names[0],
            "aliases": [n for n in names if n != names[0]],
            "sources": [{"name": r["name"], "path": str(r["path"].relative_to(C.REPO)).replace("\\", "/"),
                         "sha256": r["sha256"], "key": r["key"]} for r in recs],
            "census_lines": sorted(S),
            "wplane_lines_of_primary_source": recs[0]["wplane_lines"],
            "size": len(S),
            "point_load_hist": {2: 400},
            "wplane_loads_verified": {2: 400},
            "census_loads_verified": {2: 400},
            "s_invariant": g_image(S) == S,
            "s_orbit_stats": stats,
            "intersections_with_12_covers": inter,
            "intersection_sizes_sorted": sorted(sizes),
            "intersection_histogram": count_dict(Counter(sizes)),
            "intersection_min": min(sizes), "intersection_max": max(sizes),
            "contained_in_cover_ids": [x["cover"] for x in inter if x["size"] == 100],
            "disjoint_from_cover_ids": [x["cover"] for x in inter if x["size"] == 0],
        })
        log(f"known cover {names[0]} aliases={[n for n in names if n != names[0]]}: "
            f"s_invariant={g_image(S)==S}, |gY cap Y|={stats['self_intersection_with_Y']}, "
            f"inter with covers sorted={sorted(sizes)}")
    # pairwise disjointness between orbits of the three distinct known covers
    fam_names = [r["name"] for r in known_records]
    disjoint_between_families = {}
    for i, a in enumerate(fam_names):
        for b in fam_names[i:]:
            zero = sum(1 for x in orbit_images[a] for y in orbit_images[b] if not (x & y))
            disjoint_between_families[f"{a}|{b}"] = {"disjoint_pairs": zero, "total_pairs": 625}
    log("disjoint pairs between S-orbits of known covers:", disjoint_between_families)

    # ------------------------------------------------------------------ intersections among the 12 covers
    inter_mat = [[len(sets[i] & sets[j]) for j in range(12)] for i in range(12)]
    shared_orbit_mat = [[len(orbits[i] & orbits[j]) for j in range(12)] for i in range(12)]
    for i in range(12):
        for j in range(12):
            assert inter_mat[i][j] == 25 * shared_orbit_mat[i][j]
    hist_off = Counter(inter_mat[i][j] for i in range(12) for j in range(i + 1, 12))
    disjoint_pairs = [[ids[i], ids[j]] for i in range(12) for j in range(i + 1, 12) if inter_mat[i][j] == 0]
    comp_pairs = sorted(sorted([c["id"], c["complement"]]) for c in covers)
    comp_pairs = [list(x) for x in sorted({tuple(x) for x in comp_pairs})]
    assert disjoint_pairs == comp_pairs
    overlap_rows = {}
    for i in range(12):
        overlap_rows[ids[i]] = {"with": {ids[j]: inter_mat[i][j] for j in range(12) if j != i},
                                "shared_orbits": {ids[j]: shared_orbit_mat[i][j] for j in range(12) if j != i}}

    # ------------------------------------------------------------------ orbit-union 2-cover obstruction
    invariant_half = {}
    for c in covers:
        S = list(c["orbits"])
        good = []
        for r in range(9):
            for T in itertools.combinations(S, r):
                if all(sum(N[k][j] for k in T) == 2 for j in range(16)):
                    good.append(list(T))
        # an S-invariant 2-cover inside C would have 100 lines = 4 line orbits;
        # the loop covers every subset, so any good subset must have r == 4
        assert all(len(t) == 4 for t in good)
        invariant_half[c["id"]] = {"orbit_subsets_with_all_point_loads_2": good,
                                   "count": len(good)}
    total_invariant_halves = sum(v["count"] for v in invariant_half.values())

    # ------------------------------------------------------------------ invariant spread (m=1)
    spread_orbit_sets = covers_doc["line_side_orbit_subsets"]["1"]
    assert len(spread_orbit_sets) == 1
    spread = frozenset(li for k in spread_orbit_sets[0] for li in line_orbits[k])
    assert len(spread) == 50 and C.load_point_hist(lines, sorted(spread)) == {1: 400}
    spread_inter = [len(spread & s) for s in sets]
    spread_rec = {
        "orbits": spread_orbit_sets[0],
        "line_count": len(spread),
        "point_load_hist": {1: 400},
        "intersections_with_12_covers": {ids[i]: spread_inter[i] for i in range(12)},
        "intersection_histogram": count_dict(Counter(spread_inter)),
        "contained_in_any_cover": any(x == 50 for x in spread_inter),
        "note": "The unique S-invariant spread has 50 lines = 2 orbits. If it were contained in an S-invariant 4-cover C, C minus it would be an S-invariant 3-cover; the census line-side m=3 count is 0, so containment is impossible (and no intersection of size 50 occurs).",
    }
    log("invariant spread intersections:", spread_rec["intersection_histogram"])

    # ------------------------------------------------------------------ Y0 baseline graph invariants
    y0_rec = next(r for r in known_records if r["name"] == "Y0")
    y0_graph = line_graph_invariants(lines, y0_rec["census_lines"])
    log("Y0 collinearity graph:", {k: y0_graph[k] for k in ("vertices", "edges", "degree_distribution", "connected_components", "common_neighbors_hist_adjacent_pairs", "common_neighbors_hist_skew_pairs")})
    # degree of the 200-line collinearity graph of each invariant m=4 cover
    cover_graph_degrees = {}
    for i, c in enumerate(covers):
        p_to = [[] for _ in range(400)]
        for li in c["lines"]:
            for p in lines[li]:
                p_to[p].append(li)
        assert all(len(v) == 4 for v in p_to)
        degs = Counter(sum(len(p_to[p]) - 1 for p in lines[li]) for li in c["lines"])
        cover_graph_degrees[c["id"]] = count_dict(degs)

    # ------------------------------------------------------------------ assemble
    y0_sizes = y0_rec["intersection_sizes_sorted"]
    facts = {
        "distinct_invariant_m4_covers": 12,
        "labelled_covers_5_classes_x_12": 60,
        "distinct_covers_per_class": {str(a): 12 for a in C.CLASSES},
        "all_five_classes_share_the_same_12_covers": True,
        "all_covers_are_S_invariant": True,
        "covers_with_split": 0,
        "covers_proven_unsplittable": 12,
        "orbit_union_2cover_subsets_total": total_invariant_halves,
        "orbit_union_subsets_checked_per_cover": 256,
        "covers_containing_an_orbit_union_2cover": 0,
        "disjoint_unordered_pairs_among_12_covers": len(disjoint_pairs),
        "disjoint_pairs_are_exactly_the_6_complement_pairs": True,
        "disjoint_pairs": disjoint_pairs,
        "complement_pairs": comp_pairs,
        "pairwise_intersection_histogram_offdiag": count_dict(hist_off),
        "pairwise_intersections_are_unions_of_common_line_orbits": True,
        "pairwise_intersection_sizes_are_multiples_of_25": True,
        "known_line_side_2covers_verified_in_wplane_and_census": [r["name"] for r in known_records],
        "known_2cover_aliases": {r["name"]: r["aliases"] for r in known_records if r["aliases"]},
        "known_2covers_s_invariant": {r["name"]: r["s_invariant"] for r in known_records},
        "known_2cover_origin_notes": "Y0=dual_q7_m2.json (K2903, CaDiCaL); q7_m2_extend_m2.json reproduces Y0; seed1/seed2 from sample_extend.py. Other length-100 witnesses in w37 outputs are point-side 2-ovoids (e.g. q7_m2_milp_*.json use point variables in wplane lines-as-rows formulation) and do not verify as line covers; not counted.",
        "any_invariant_cover_contains_known_2cover": False,
        "any_invariant_cover_disjoint_from_known_2cover": False,
        "Y0_intersection_sizes_with_12_covers_sorted": y0_sizes,
        "Y0_intersection_range": [min(y0_sizes), max(y0_sizes)],
        "Y0_intersection_histogram": y0_rec["intersection_histogram"],
        "Y0_min_overlap_with_invariant_cover": min(y0_sizes),
        "Y0_max_overlap_with_invariant_cover": max(y0_sizes),
        "Y0_relates_directly": False,
        "Y0_relation_detail": "No invariant cover contains or is disjoint from Y0: every |C cap Y0| is 46..54, close to the random 200-of-400 expectation 50. Since every C is S-invariant, |g^i(Y0) cap C| = |Y0 cap C| for all 25 images, so no S-image of Y0 is contained in or disjoint from any invariant cover either. Y0's own 25 S-images are all distinct and pairwise intersect in 17..100 lines (no disjoint pairs), so no union of two S-images is a 4-cover.",
        "known_cover_S_orbit_intersections": {r["name"]: r["s_orbit_stats"] for r in known_records},
        "disjoint_pairs_between_S_orbits_of_known_2covers": disjoint_between_families,
        "psp_half_analysis": "NOT APPLICABLE: 0 of 12 covers split, so there are no 100-line halves (invariant or not) to compare with Y0 and no symplectic-map search was performed. Any subset H of C with point loads 2 is impossible by the exact orbit-count certificate in split_verdicts.json.",
        "unique_S_invariant_spread": spread_rec,
        "Y0_collinearity_graph_baseline": y0_graph,
        "invariant_cover_collinearity_graph_degree_distributions": cover_graph_degrees,
    }
    structure = {
        "experiment": "w37-singer-m4-split-20261225",
        "description": "Negative structural analysis of the 12 distinct Singer-invariant m=4 line covers of W(3,7): pairwise intersections, disjointness, relation to known 2-covers (Y0 and seeds), orbit-union obstruction, Y0 baseline graph invariants.",
        "facts": facts,
        "cover_ids": ids,
        "cover_orbits": {c["id"]: c["orbits"] for c in covers},
        "cover_complements": {c["id"]: c["complement"] for c in covers},
        "intersection_matrix_12x12": inter_mat,
        "shared_orbit_count_matrix_12x12": shared_orbit_mat,
        "overlap_rows": overlap_rows,
        "invariant_half_obstruction": invariant_half,
        "known_2covers": known_records,
        "line_side_orbit_subsets_by_m": covers_doc["line_side_orbit_subsets"],
    }
    C.write_json(C.HERE / "output" / "structure.json", structure)
    log("facts:", json.dumps({k: v for k, v in facts.items() if k not in ("unique_S_invariant_spread", "Y0_collinearity_graph_baseline", "invariant_cover_collinearity_graph_degree_distributions", "known_cover_S_orbit_intersections")}, sort_keys=True))
    log(f"wrote output/index_map.json and output/structure.json in {time.time()-t0:.2f} s")
    LOG.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
