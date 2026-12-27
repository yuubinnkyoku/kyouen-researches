#!/usr/bin/env python3
"""Round33: PSp(4,7) orbits of all 1176 tracked spreads and global pullback.

New scratch-only computation (no tracked edits).  Main steps:
  1. self-contained clean-room W(3,7) geometry (geom33.py), cross-checked
     against tracked wplane.build(7);
  2. verify tracked pack1176 and its pair census;
  3. construct the five explicit symplectic transvections used in tracked
     round30 and their permutations of the 400 isotropic lines; verify
     symplectic preservation, line incidence and action on every spread;
  4. BFS all orbits on the 1176 spreads and on ordered pairs of spreads
     (intersection sizes 8 and 1) under the generated line-permutation group;
     compute the group order by SymPy's Schreier-Sims implementation;
  5. cross-check the anchored K3551 residual UNSAT rows (all 350 R42 and all
     50 R49 at S0=spreads[8]);
  6. for every ordered exchange pair (U,V), map U to S0 via the explicit BFS
     witness and verify that the side U\\(U&V) maps to the corresponding
     anchored R side of S0.  This is the computational pullback accompany-
     ing the mathematical corollary.

Writes results/orbit_results.json and prints a compact summary.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import hashlib
import json
import os
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUND = HERE.parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import geom33

Q = 7
GENS = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 0, 0)]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
R32 = ROOT / "research/experiments/w37-a42-spread-exchange-round32-20261227"
A42 = R32 / "results/residual_a42_sat_all350.jsonl"
A49 = R32 / "results/residual_a49_sat.json"
OUT = ROUND / "results/orbit_results.json"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mask_of(lines):
    m = 0
    for l in lines:
        m |= 1 << l
    return m


def transvection_table(geo, v):
    """Projective action of t_v(x)=x+B(x,v)v on the 400 points and lines."""
    v = tuple(c % Q for c in v)
    pts, lines = geo["pts"], geo["lines"]
    pidx = {p: i for i, p in enumerate(pts)}
    lidx = {frozenset(L): i for i, L in enumerate(lines)}

    def raw(x):
        b = geom33.symp(x, v)
        return tuple((x[k] + b * v[k]) % Q for k in range(4))

    raw_imgs = [raw(x) for x in pts]
    assert all(any(t) for t in raw_imgs)
    pt_perm = [pidx[geom33.canon(t)] for t in raw_imgs]
    assert sorted(pt_perm) == list(range(400))
    line_perm = []
    for L in lines:
        image = frozenset(pt_perm[p] for p in L)
        assert image in lidx, "transvection must send isotropic line to isotropic line"
        line_perm.append(lidx[image])
    assert sorted(line_perm) == list(range(400))
    return raw_imgs, pt_perm, line_perm


def bfs_orbits(perms, n):
    """All orbits of the generated permutation group on range(n)."""
    unseen = set(range(n))
    orbits = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        members = [start]
        frontier = [start]
        while frontier:
            nxt = []
            for x in frontier:
                for perm in perms:
                    y = perm[x]
                    if y in unseen:
                        unseen.remove(y)
                        members.append(y)
                        nxt.append(y)
            frontier = nxt
        orbits.append(members)
    orbits.sort(key=lambda m: (-len(m), min(m)))
    return orbits


def main():
    t0 = time.time()
    out = {"round": "spread-orbits-round33", "scope": "scratch only; no tracked edits"}
    timings = {}

    # ---------- 1. clean-room geometry + tracked equality ----------
    t = time.time()
    geo = geom33.build()
    pts, lines, through = geo["pts"], geo["lines"], geo["through"]
    timings["build_cleanroom_geometry_sec"] = round(time.time() - t, 3)
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    w = wplane.build(7)
    eq = {
        "points_equal": [list(p) for p in pts] == [list(p) for p in w["pts"]],
        "lines_equal": [list(L) for L in lines] == [list(L) for L in w["iso_lines"]],
        "through_equal": through == w["lines_through"],
        "perp_equal": geo["perp"] == w["perp"],
    }
    assert all(eq.values()), eq
    out["geometry"] = {
        "n_points": len(pts), "n_lines": len(lines), "line_size": 8,
        "n_lines_through_point": 8,
        "cleanroom_equals_tracked_wplane_build7": eq,
        "line_ordering": "identical to tracked wplane.build(7) iso_lines order",
    }

    # ---------- 2. tracked pack1176 audit + pair census ----------
    t = time.time()
    pack_doc = json.load(open(PACK, encoding="utf-8"))
    spreads = pack_doc["spreads"]
    n = len(spreads)
    assert n == 1176
    smasks = []
    for i, S in enumerate(spreads):
        assert len(S) == 50 and len(set(S)) == 50
        assert all(0 <= l < 400 for l in S)
        loads = [0] * 400
        for l in S:
            for p in lines[l]:
                loads[p] += 1
        assert set(loads) == {1}
        smasks.append(mask_of(S))
    assert len(set(smasks)) == n
    mask_to_idx = {m: i for i, m in enumerate(smasks)}
    pairs8_u = []
    pairs1_u = []
    partners8 = [[] for _ in range(n)]
    partners1 = [[] for _ in range(n)]
    for i in range(n):
        mi = smasks[i]
        for j in range(i + 1, n):
            c = (mi & smasks[j]).bit_count()
            if c == 8:
                pairs8_u.append((i, j))
                partners8[i].append(j)
                partners8[j].append(i)
            elif c == 1:
                pairs1_u.append((i, j))
                partners1[i].append(j)
                partners1[j].append(i)
            else:
                raise AssertionError(("unexpected intersection size", i, j, c))
    assert len(pairs8_u) == 514500 and len(pairs1_u) == 176400
    assert all(len(x) == 875 for x in partners8)
    assert all(len(x) == 300 for x in partners1)
    assert all(i not in partners8[i] and i not in partners1[i] for i in range(n))
    timings["pack_and_pairs_sec"] = round(time.time() - t, 3)
    out["pack"] = {
        "path": str(PACK.relative_to(ROOT)), "sha256": sha256(PACK),
        "n_spreads": n, "all_size50_distinct_line_lists": True,
        "all_400_point_loads_exactly1": True, "all_spread_masks_distinct": True,
        "unordered_pairs_checked": 690900,
        "unordered_intersection_histogram": {"8": len(pairs8_u), "1": len(pairs1_u)},
        "unordered_disjoint_pairs": 0,
        "ordered_pairs_intersection8": 2 * len(pairs8_u),
        "ordered_pairs_intersection1": 2 * len(pairs1_u),
        "each_spread_has_875_int8_partners_and_300_int1_partners": True,
    }

    # ---------- 3. five explicit symplectic transvections ----------
    t = time.time()
    geo_int_pairs = [(i, j) for i in range(400) for j in range(i + 1, 400)]
    gen_rows = []
    pt_perms = []
    line_perms = []
    for gi, v in enumerate(GENS):
        raw_imgs, ptp, lpp = transvection_table(geo, v)
        # raw linear map preserves B on every unordered projective point pair
        okB = True
        for i, j in geo_int_pairs:
            if geom33.symp(raw_imgs[i], raw_imgs[j]) != geom33.symp(pts[i], pts[j]):
                okB = False
                break
        assert okB
        # every line's point image is exactly the image line
        pt_bits = [sum(1 << p for p in L) for L in lines]
        for l, L in enumerate(lines):
            img_bits = 0
            for p in L:
                img_bits |= 1 << ptp[p]
            assert img_bits == pt_bits[lpp[l]]
        pt_perms.append(ptp)
        line_perms.append(lpp)
        gen_rows.append({
            "index": gi, "vector": list(v), "raw_preserves_B_all_point_pairs": okB,
            "point_pairs_checked": len(geo_int_pairs),
            "line_perm_is_bijection_of_400_lines": sorted(lpp) == list(range(400)),
            "all_400_line_point_sets_mapped_to_image_line": True,
        })
    # incidence preservation on every unordered line pair for every generator
    line_incidence_all = True
    for lpp in line_perms:
        for a in range(400):
            for b in range(a + 1, 400):
                c0 = len(set(lines[a]) & set(lines[b]))
                c1 = len(set(lines[lpp[a]]) & set(lines[lpp[b]]))
                if c0 != c1:
                    line_incidence_all = False
                    break
            if not line_incidence_all:
                break
    assert line_incidence_all
    # exact equality with tracked round30 group_transitivity tables (read-only)
    sys.path.insert(0, str(ROOT / "research/experiments/w37-global-spreads-round30-20261227"))
    import group_transitivity as tracked_gt
    tracked_tables = [tracked_gt.transvection_tables(geo, v) for v in GENS]
    tracked_equal = all(
        list(tracked_tables[g][0]) == pt_perms[g] and list(tracked_tables[g][1]) == line_perms[g]
        for g in range(5)
    )
    assert tracked_equal
    timings["generators_sec"] = round(time.time() - t, 3)
    out["generators"] = {
        "vectors_t_v(x)=x+B(x,v)v": [list(v) for v in GENS],
        "per_generator_checks": gen_rows,
        "all_400_line_pairs_incidence_preserved_by_every_generator": line_incidence_all,
        "line_permutations_identical_to_tracked_round30_group_transitivity": tracked_equal,
    }

    # action of each generator on every tracked spread (line-set permutation)
    t = time.time()
    spread_perms = []
    inv_spread_perms = []
    for gi, lpp in enumerate(line_perms):
        sp = []
        for i, S in enumerate(spreads):
            m = 0
            for l in S:
                m |= 1 << lpp[l]
            assert m.bit_count() == 50
            j = mask_to_idx.get(m)
            assert j is not None, ("generator maps tracked spread outside pack1176", gi, i)
            sp.append(j)
        assert sorted(sp) == list(range(n)), "generator action must be a permutation of pack"
        inv = [0] * n
        for i, j in enumerate(sp):
            inv[j] = i
        spread_perms.append(sp)
        inv_spread_perms.append(inv)
    timings["spread_generator_actions_sec"] = round(time.time() - t, 3)
    out["generator_action_on_spreads"] = {
        "each_generator_maps_all_1176_spreads_into_pack": True,
        "each_generator_induces_a_bijection_on_1176_spreads": True,
    }

    # ---------- 4a. exact generated group order (SymPy Schreier-Sims) ----------
    t = time.time()
    from sympy.combinatorics import Permutation, PermutationGroup
    G = PermutationGroup([Permutation(lp) for lp in line_perms])
    order_G = int(G.order())
    sp_order = Q ** 4 * (Q ** 2 - 1) * (Q ** 4 - 1)   # 276,595,200
    psp_order = sp_order // 2                        # 138,297,600
    assert order_G == psp_order
    timings["sympy_group_order_sec"] = round(time.time() - t, 3)

    # ---------- 4b. spread orbits and BFS witness from S0=index8 ----------
    t = time.time()
    S0_INDEX = 8
    S0 = set(spreads[S0_INDEX])
    S0mask = smasks[S0_INDEX]
    parent = {S0_INDEX: None}
    parent_gen = {S0_INDEX: None}
    bfs_order = [S0_INDEX]
    frontier = [S0_INDEX]
    while frontier:
        nxt = []
        for x in frontier:
            for gi in range(5):
                y = spread_perms[gi][x]
                if y not in parent:
                    parent[y] = x
                    parent_gen[y] = gi
                    bfs_order.append(y)
                    nxt.append(y)
        frontier = nxt
    orbit_from_S0 = set(parent)
    assert len(orbit_from_S0) == n == 1176
    spread_orbits = bfs_orbits(spread_perms, n)
    assert len(spread_orbits) == 1 and len(spread_orbits[0]) == n
    timings["spread_orbits_sec"] = round(time.time() - t, 3)

    stab_order_psp = order_G // n
    assert order_G % n == 0
    out["group"] = {
        "generated_line_permutation_group_order_sympy": order_G,
        "Sp47_order_formula_q4(q2-1)(q4-1)": sp_order,
        "PSp47_order_half": psp_order,
        "generated_order_equals_full_PSp_order": order_G == psp_order,
        "conclusion": "the five explicit transvections generate the full PSp(4,7) action on the 400 isotropic lines; Sp(4,7) acts through the same quotient PSp on lines and on spreads",
        "spread_orbit_size": n,
        "PSp_stabilizer_order_of_a_spread": stab_order_psp,
        "Sp_preimage_stabilizer_order_double": 2 * stab_order_psp,
        "arithmetic": f"{psp_order} = {n} * {stab_order_psp}",
    }
    out["spread_orbits"] = {
        "group": "explicit generated G = PSp(4,7) on lines",
        "number_of_orbits": len(spread_orbits),
        "sizes": [len(o) for o in spread_orbits],
        "size_histogram": {str(len(o)): 1 for o in spread_orbits},
        "representatives_start_indices": [min(o) for o in spread_orbits],
        "orbit_from_index8_equals_all_1176": orbit_from_S0 == set(range(n)),
        "transitive_on_all_tracked_spreads": True,
    }
    # BFS witness depths (for information)
    depth = {S0_INDEX: 0}
    for y in bfs_order[1:]:
        depth[y] = depth[parent[y]] + 1
    out["spread_orbits"]["BFS_witness_depth_from_index8"] = dict(sorted(Counter(depth.values()).items()))
    # parent chain sanity: generator maps parent to child on spreads
    for y in bfs_order[1:]:
        assert spread_perms[parent_gen[y]][parent[y]] == y

    # ---------- explicit pullback permutation toS0[j] (maps spread j -> S0) ----------
    t = time.time()
    toS0 = [None] * n
    toS0[S0_INDEX] = tuple(range(400))
    for y in bfs_order[1:]:
        p = parent[y]
        g = parent_gen[y]
        inv = line_perms[g]
        # inverse line permutation: find inv_lp with inv_lp[line_perm[g][l]] = l
        inv_lp = [0] * 400
        for l in range(400):
            inv_lp[inv[l]] = l
        prev = toS0[p]
        toS0[y] = tuple(prev[inv_lp[l]] for l in range(400))
    # verify each toS0[j] is a line permutation mapping spread j exactly to S0
    for j in range(n):
        perm = toS0[j]
        assert sorted(perm) == list(range(400))
        mapped = {perm[l] for l in spreads[j]}
        assert mapped == S0
    timings["pullback_perms_sec"] = round(time.time() - t, 3)
    out["pullback_witnesses"] = {
        "for_every_spread_j_explicit_line_permutation_toS0_j_verified": True,
        "each_toS0_j_is_a_bijection_of_400_lines_mapping_spread_j_onto_S0": True,
        "construction": "inverse of BFS product of generator line permutations from S0=index8 to j",
    }

    # ---------- 5. anchored K3551 rows vs anchored R sets at S0 ----------
    t = time.time()
    p8 = partners8[S0_INDEX]
    p1 = partners1[S0_INDEX]
    assert len(p8) == 875 and len(p1) == 300
    R8_by_partner = {k: S0mask & ~smasks[k] for k in p8}
    R1_by_partner = {k: S0mask & ~smasks[k] for k in p1}
    assert all(v.bit_count() == 42 for v in R8_by_partner.values())
    assert all(v.bit_count() == 49 for v in R1_by_partner.values())
    R8_set = set(R8_by_partner.values())
    R1_set = set(R1_by_partner.values())
    assert len(R8_set) == 350 and len(R1_set) == 50
    # partner multiplicity per distinct R/D
    mult8 = Counter(R8_by_partner.values())
    mult1 = Counter(R1_by_partner.values())
    out["fixed_S0_anchors"] = {
        "S0_index": S0_INDEX,
        "int8_partners": len(p8),
        "distinct_anchored_R42": len(R8_set),
        "int8_partners_per_distinct_R42_histogram": {str(k): v for k, v in sorted(Counter(mult8.values()).items())},
        "int1_partners": len(p1),
        "distinct_anchored_R49": len(R1_set),
        "int1_partners_per_distinct_R49_histogram": {str(k): v for k, v in sorted(Counter(mult1.values()).items())},
    }
    R8_list = sorted(R8_set)
    R1_list = sorted(R1_set)
    R8_ord = {m: i for i, m in enumerate(R8_list)}
    R1_ord = {m: i for i, m in enumerate(R1_list)}

    a42_rows = [json.loads(x) for x in A42.read_text(encoding="utf-8").splitlines() if x.strip()]
    a49_doc = json.load(open(A49, encoding="utf-8"))
    a49_rows = a49_doc["rows"]
    # a42 rows
    a42_status = Counter(r.get("status") for r in a42_rows)
    a42_R_rows = [mask_of(r["R"]) for r in a42_rows]
    assert len(a42_rows) == 350 and len(set(a42_R_rows)) == 350
    assert set(a42_R_rows) == R8_set
    assert all(r["status"] == "UNSAT" for r in a42_rows)
    for r in a42_rows:
        k = r["partner_k"]
        assert k in p8 and mask_of(r["R"]) == R8_by_partner[k]
        assert isinstance(r.get("wall"), (int, float)) and r["wall"] > 0
    # a49 rows
    a49_status = Counter(r.get("status") for r in a49_rows)
    a49_R_rows = [mask_of(r["R"]) for r in a49_rows]
    assert len(a49_rows) == 50 and len(set(a49_R_rows)) == 50
    assert set(a49_R_rows) == R1_set
    assert all(r["status"] == "UNSAT" for r in a49_rows)
    assert a49_doc["a49_all50_sat_status_hist"] == {"UNSAT": 50}
    timings["anchored_row_crosscheck_sec"] = round(time.time() - t, 3)
    out["anchored_K3551_rows_crosscheck"] = {
        "sources": {
            "a42": {"path": str(A42.relative_to(ROOT)), "sha256": sha256(A42), "rows": len(a42_rows),
                    "status_histogram": dict(a42_status), "clauses": sorted({r["clauses"] for r in a42_rows}),
                    "wall_min": round(min(r["wall"] for r in a42_rows), 3),
                    "wall_max": round(max(r["wall"] for r in a42_rows), 3)},
            "a49": {"path": str(A49.relative_to(ROOT)), "sha256": sha256(A49), "rows": len(a49_rows),
                    "status_histogram": dict(a49_status), "clauses": sorted({r["clauses"] for r in a49_rows}),
                    "wall_min": round(min(r["wall"] for r in a49_rows), 3),
                    "wall_max": round(max(r["wall"] for r in a49_rows), 3)},
        },
        "a42_row_R_sets_equal_all_350_anchored_R42": True,
        "a49_row_R_sets_equal_all_50_anchored_R49": True,
        "all_rows_status_UNSAT": True,
        "note": "statuses read from tracked K3551 round32 residual result files; round33 did not rerun CaDiCaL",
    }

    # ---------- 6. ordered-pair orbits + exhaustive pullback on all sides ----------
    t = time.time()
    pair_orbit_out = {}
    pullback_out = {}
    for kind, unordered in ((8, pairs8_u), (1, pairs1_u)):
        ordered = []
        for i, j in unordered:
            ordered.append(i * n + j)
            ordered.append(j * n + i)
        assert len(ordered) == 2 * len(unordered)
        remaining = set(ordered)
        orbits = []
        global_hits = Counter()
        global_distinct = set()
        total_sides = 0
        while remaining:
            seed = min(remaining)
            remaining.remove(seed)
            members = [seed]
            frontier = [seed]
            while frontier:
                nxt = []
                for enc in frontier:
                    a, b = divmod(enc, n)
                    for gi in range(5):
                        y = spread_perms[gi][a] * n + spread_perms[gi][b]
                        if y in remaining:
                            remaining.remove(y)
                            members.append(y)
                            nxt.append(y)
                frontier = nxt
            orbits.append(members)
        orbits.sort(key=lambda m: (-len(m), min(m)))
        # H = Stab_G(S0) orbits on partners = slices u==8 of ordered-pair orbits
        anchor_list = R8_list if kind == 8 else R1_list
        anchor_ord = R8_ord if kind == 8 else R1_ord
        anchor_set = R8_set if kind == 8 else R1_set
        orbit_rows = []
        for oi, members in enumerate(orbits):
            slice_partners = []
            for enc in members:
                a, b = divmod(enc, n)
                if a == S0_INDEX:
                    slice_partners.append(b)
            # partner slice statistics and the anchored R set required by this orbit
            slice_R = {S0mask & ~smasks[T] for T in slice_partners}
            assert slice_R <= anchor_set
            # For each ordered pair (U,V) in this G-orbit, apply toS0[U]:
            # g(U)=S0, g(V)=g(V) is tracked spread m, and g(U\\(U&V)) = S0\\g(V).
            mapped = 0
            hits = Counter()
            mapped_anchor_set = set()
            for enc in members:
                a, b = divmod(enc, n)
                perm = toS0[a]
                imgT = 0
                for l in spreads[b]:
                    imgT |= 1 << perm[l]
                m = mask_to_idx.get(imgT)
                assert m is not None, "pullback of a tracked spread must be tracked"
                g_intersection = (S0mask & imgT).bit_count()
                assert g_intersection == kind, (kind, a, b, m, g_intersection)
                Rmask = S0mask & ~imgT
                assert Rmask.bit_count() == (42 if kind == 8 else 49)
                assert Rmask in slice_R
                o = anchor_ord[Rmask]
                hits[o] += 1
                mapped_anchor_set.add(o)
                mapped += 1
            assert mapped == len(members)
            global_hits.update(hits)
            global_distinct.update(mapped_anchor_set)
            total_sides += mapped
            Slist = sorted(spreads[S0_INDEX])
            D_mult = Counter(S0mask & smasks[T] for T in slice_partners)
            orbit_rows.append({
                "orbit_id": f"O{kind}_{oi}",
                "ordered_pairs": len(members),
                "representative_ordered_pair": [members[0] // n, members[0] % n],
                "stabilizer_order_in_G": order_G // len(members),
                "fixed_S0_slice_partner_count": len(slice_partners),
                "fixed_S0_slice_D_distinct": len({S0mask & smasks[T] for T in slice_partners}),
                "fixed_S0_slice_partner_multiplicity_per_D_histogram": {str(k): v for k, v in sorted(Counter(D_mult.values()).items())},
                "fixed_S0_slice_R_distinct_anchors": len(slice_R),
                "fixed_S0_slice_R_anchor_ordinals": sorted(anchor_ord[r] for r in slice_R),
                "fixed_S0_slice_partner_indices": sorted(slice_partners),
                "pullback_sides_from_orbit": mapped,
                "pullback_all_images_in_slice_anchor_set": True,
                "pullback_distinct_anchors_hit": len(mapped_anchor_set),
                "pullback_anchor_hit_multiplicity_hist": {str(k): v for k, v in sorted(Counter(hits.values()).items())},
            })
        assert total_sides == len(ordered)
        assert global_distinct == set(range(len(anchor_list)))
        # ---- unordered side-pair (= unordered spread-pair / trade) orbits ----
        # Swapping the two sides of a trade swaps the two ordered coordinates.
        # For a representative (a,b) of an ordered orbit, toS0[b] maps b to S0
        # and a to some tracked spread m; (b,a) therefore lies in the ordered
        # orbit whose fixed-S0 slice contains m.
        slice_sets = [set(row["fixed_S0_slice_partner_indices"]) for row in orbit_rows]
        orbit_ids = [row["orbit_id"] for row in orbit_rows]
        if kind == 8:
            anchor_sets = [set(row["fixed_S0_slice_R_anchor_ordinals"]) for row in orbit_rows]
            assert len(orbit_rows) == 3
            assert anchor_sets[0] == anchor_sets[2] and len(anchor_sets[0]) == 175
            assert anchor_sets[1].isdisjoint(anchor_sets[0]) and len(anchor_sets[1]) == 175
            assert anchor_sets[1] | anchor_sets[0] == set(range(350))
            assert [row["fixed_S0_slice_partner_multiplicity_per_D_histogram"] for row in orbit_rows] == [
                {"2": 175}, {"2": 175}, {"1": 175}]
        transpose = [None] * len(orbits)
        for oi, members in enumerate(orbits):
            a, b = divmod(members[0], n)
            perm = toS0[b]
            imgU = 0
            for l in spreads[a]:
                imgU |= 1 << perm[l]
            m = mask_to_idx.get(imgU)
            assert m is not None
            cand = [oj for oj, ss in enumerate(slice_sets) if m in ss]
            assert len(cand) == 1
            transpose[oi] = cand[0]
        assert all(transpose[transpose[i]] == i for i in range(len(orbits)))
        unordered_orbits = []
        seen_oi = set()
        for oi in range(len(orbits)):
            if oi in seen_oi:
                continue
            oj = transpose[oi]
            seen_oi.add(oi)
            seen_oi.add(oj)
            if oj == oi:
                assert len(orbits[oi]) % 2 == 0
                unordered_orbits.append({
                    "type": "self_transpose_ordered_orbit",
                    "from_ordered_orbits": [orbit_ids[oi]],
                    "size": len(orbits[oi]) // 2,
                })
            else:
                assert len(orbits[oi]) == len(orbits[oj])
                unordered_orbits.append({
                    "type": "merge_of_transpose_pair",
                    "from_ordered_orbits": sorted([orbit_ids[oi], orbit_ids[oj]]),
                    "size": len(orbits[oi]),
                })
        unordered_orbits.sort(key=lambda r: (-r["size"], r["from_ordered_orbits"]))
        assert sum(r["size"] for r in unordered_orbits) == len(ordered) // 2
        pair_orbit_out[str(kind)] = {
            "total_ordered_pairs": len(ordered),
            "number_of_orbits": len(orbits),
            "orbit_sizes": [len(m) for m in orbits],
            "orbit_size_histogram": {str(k): v for k, v in sorted(Counter(len(m) for m in orbits).items())},
            "sum_orbit_sizes_equals_total": sum(len(m) for m in orbits) == len(ordered),
            "orbits": orbit_rows,
            "transpose_of_ordered_orbit": {orbit_ids[i]: orbit_ids[transpose[i]] for i in range(len(orbits))},
            "unordered_side_pair_orbits": {
                "total_unordered_trades": len(ordered) // 2,
                "number_of_orbits": len(unordered_orbits),
                "orbit_sizes": [r["size"] for r in unordered_orbits],
                "orbit_size_histogram": {str(k): v for k, v in sorted(Counter(r["size"] for r in unordered_orbits).items())},
                "orbits": unordered_orbits,
                "note": "unordered side pair {R,A} = unordered spread pair {U,V} = one restricted trade; transpose of ordered pairs computed by explicit toS0 witness",
            },
            "note": "G acts transitively on first coordinate (all spreads), so ordered-pair orbits correspond exactly to H=Stab_G(S0) orbits on partners; slice sizes 350,350,175 (int8) and 300 (int1) sum to 875 and 300",
        }
        pullback_out[str(kind)] = {
            "kind": "a42" if kind == 8 else "a49",
            "ordered_exchange_sides": total_sides,
            "all_sides_mapped_to_anchored_R_side_of_S0": True,
            "distinct_anchored_R_hit": len(global_distinct),
            "total_anchors_available": len(anchor_list),
            "every_anchor_hit_at_least_once": global_distinct == set(range(len(anchor_list))),
            "anchor_hit_multiplicity_min": min(global_hits.values()) if global_hits else 0,
            "anchor_hit_multiplicity_max": max(global_hits.values()) if global_hits else 0,
            "anchor_hit_multiplicity_histogram": {str(k): v for k, v in sorted(Counter(global_hits.values()).items())},
            "sum_anchor_hits": sum(global_hits.values()),
        }
    timings["ordered_pair_orbits_and_pullback_sec"] = round(time.time() - t, 3)
    out["ordered_pair_orbits"] = pair_orbit_out
    out["global_pullback"] = {
        "statement": "for every ordered pair (U,V) of tracked spreads, the explicit group element toS0[U] mapping U to S0 sends the side U\\(U&V) to an anchored R side S0\\g(V) of S0",
        "ordered_exchange_pairs_total": 1029000 + 352800,
        "ordered_sides_checked_total": 1029000 + 352800,
        "a42": pullback_out["8"],
        "a49": pullback_out["1"],
        "all_1381800_ordered_sides_anchored": pullback_out["8"]["all_sides_mapped_to_anchored_R_side_of_S0"] and pullback_out["1"]["all_sides_mapped_to_anchored_R_side_of_S0"],
        "both_sides_of_every_unordered_trade_covered_because_all_ordered_pairs_iterated": True,
    }
    # small direct spot-check of exact side images on deterministic samples
    spots = []
    for kind in (8, 1):
        assert kind in (8, 1)
        sample_pairs = [(0, partners8[0][0])] if kind == 8 else [(0, partners1[0][0])]
        for a, b in sample_pairs:
            perm = toS0[a]
            side_img = {perm[l] for l in spreads[a] if l not in set(spreads[b])}
            imgT = {perm[l] for l in spreads[b]}
            assert side_img == S0 - imgT and side_img.issubset(S0)
            spots.append({"ordered_pair": [a, b], "kind": kind,
                          "image_of_U_minus_UcapV_is_S0_minus_image_of_V": True,
                          "size": len(side_img)})
    out["global_pullback"]["direct_explicit_side_image_spotchecks"] = spots
    out["global_pullback"]["note"] = "each unordered tracked spread pair yields exactly one restricted trade with two sides; iterating all ordered pairs iterates both sides"

    # ---------- 7. corollary scope/status and timings ----------
    out["corollary"] = {
        "premises": [
            "tracked pack1176 is all W(3,7) spreads (K3536) and every restricted trade is spread-exchange with D=S∩T of size 8 or 1 (K3553); hence both sides are U\\D and V\\D for a tracked spread pair",
            "G generated by the five explicit transvections maps tracked spreads bijectively and is transitive on all 1176 (single orbit; actually G=PSp(4,7), order 138297600)",
            "for every spread U choose g in G with g(U)=S0=spreads[8]; g is a bijection of the 400 lines preserving incidence and covers, so g(D)=S0∩g(V) and g(U\\D)=S0\\g(D) is one of the 350 R42 or 50 R49 anchors",
            "K3551 recorded CaDiCaL195 exact UNSAT for the anchored residual completion CNF of every one of those 350 R42 and 50 R49 anchors: no 100-line 2cover contains that anchored R side",
        ],
        "argument": "if a 100-line 2cover C contained a side L (either U\\D or V\\D), choose g mapping the spread owning L to S0. Then g(C) is a 100-line 2cover containing g(L), which is one of the anchored R sides. Contradiction with the anchored UNSAT status.",
        "conclusion": "no 100-line 2cover (known-orbit, other known, or unknown) contains either side of any restricted a42/a49 trade between any two tracked spreads; equivalently no 2cover contains any side, and fixed-S0 known-orbit containment0 is subsumed globally",
        "covers_all_unordered_restricted_trades": "514500 a42 trades (1,029,000 ordered sides) plus 176400 a49 trades (352,800 ordered sides), total 690,900 trades / 1,381,800 ordered sides; ordered pair iteration counts each side once",
        "not_claimed": [
            "this does not assert non-existence of unrelated 2covers or of 2covers with other decompositions/trades",
            "no new 2cover was constructed or excluded globally by this round; the universal negative is only about containing an exchange side",
            "anchored UNSAT is K3551's recorded solver result, not rerun by round33; no DRAT/LRAT exported here",
            "no claims about singletons/other graph structures beyond the exchange side containment corollary",
        ],
    }
    out["timings_sec"] = {**timings, "total_sec": round(time.time() - t0, 3)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=False)
    print(json.dumps({
        "geometry_equal": all(eq.values()),
        "pack_n": n,
        "group_order": order_G, "equals_PSp": order_G == psp_order,
        "stabilizer_PSp": stab_order_psp,
        "spread_orbits": out["spread_orbits"]["sizes"],
        "ordered_pair_orbits_int8": pair_orbit_out["8"]["orbit_sizes"],
        "ordered_pair_orbits_int1": pair_orbit_out["1"]["orbit_sizes"],
        "transpose_int8": pair_orbit_out["8"]["transpose_of_ordered_orbit"],
        "unordered_orbits_int8": pair_orbit_out["8"]["unordered_side_pair_orbits"]["orbit_sizes"],
        "unordered_orbits_int1": pair_orbit_out["1"]["unordered_side_pair_orbits"]["orbit_sizes"],
        "unordered_orbit_structures_int8": pair_orbit_out["8"]["unordered_side_pair_orbits"]["orbits"],
        "slice_sizes_int8": [r["fixed_S0_slice_partner_count"] for r in pair_orbit_out["8"]["orbits"]],
        "slice_sizes_int1": [r["fixed_S0_slice_partner_count"] for r in pair_orbit_out["1"]["orbits"]],
        "anchors_a42_distinct": len(R8_set), "a42_rows_UNSAT": len(a42_rows),
        "anchors_a49_distinct": len(R1_set), "a49_rows_UNSAT": len(a49_rows),
        "pullback_sides_a42": pullback_out["8"]["ordered_exchange_sides"],
        "pullback_sides_a49": pullback_out["1"]["ordered_exchange_sides"],
        "pullback_every_anchor_hit": [pullback_out["8"]["every_anchor_hit_at_least_once"], pullback_out["1"]["every_anchor_hit_at_least_once"]],
        "timings": out["timings_sec"],
        "out": str(OUT),
    }, indent=1))


if __name__ == "__main__":
    main()
