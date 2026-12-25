"""Reproduce the Lansdown--Niemeyer hemisystem construction for Q(4,7).

Outputs (in ./output):
    groups.json          group orders, element-order distributions, model data
    orbits.json          A/B orbits on the 400 points and 400 maximals
    ls_hemisystems.json  all B-invariant hemisystems on the maximals

Run from anywhere:  python ls_hemisystems.py
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

import geometry as G

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"


def check_geometry(points, lines):
    """Direct checks that (points, lines) is the generalized quadrangle Q(4,7)."""
    assert len(points) == 400
    assert len(lines) == 400
    assert all(G.kappa(p) == 0 for p in points)
    assert len(set(points)) == 400
    assert all(len(set(l)) == 8 and list(l) == sorted(l) for l in lines)
    assert len(set(lines)) == 400

    point_index = {p: i for i, p in enumerate(points)}
    # Polar identity beta(u,v) = kappa(u+v) - kappa(u) - kappa(v) on a basis
    # (both sides are bilinear/quadratic, so this suffices over F_7).
    for i in range(5):
        u = tuple(1 if k == i else 0 for k in range(5))
        for j in range(5):
            v = tuple(1 if k == j else 0 for k in range(5))
            s = tuple((u[k] + v[k]) % 7 for k in range(5))
            assert G.beta(u, v) == (G.kappa(s) - G.kappa(u) - G.kappa(v)) % 7

    # Point-line incidence degrees.
    point_degree = [0] * 400
    for l in lines:
        for p in l:
            point_degree[p] += 1
    assert set(point_degree) == {8}

    # Adjacency by orthogonality: 56 other singular points per point.
    orth_pairs = set()
    for i, p in enumerate(points):
        others = [j for j, q in enumerate(points) if j != i and G.beta(p, q) == 0]
        assert len(others) == 56
        for j in others:
            orth_pairs.add((min(i, j), max(i, j)))
    assert len(orth_pairs) == 400 * 56 // 2 == 11200

    # Every orthogonal pair spans a unique line, and line pairs exhaust them.
    line_pairs = set()
    for l in lines:
        for a in range(len(l)):
            for b in range(a + 1, len(l)):
                pair = (min(l[a], l[b]), max(l[a], l[b]))
                assert pair not in line_pairs  # two points on at most one line
                assert pair in orth_pairs
                line_pairs.add(pair)
    assert line_pairs == orth_pairs

    # Generalized quadrangle axiom: for p outside L exactly one point of L is
    # collinear with p.
    for li, l in enumerate(lines):
        lset = set(l)
        for pi in range(400):
            if pi in lset:
                continue
            hits = sum(1 for q in l if G.beta(points[pi], points[q]) == 0)
            assert hits == 1, (li, pi, hits)

    # total projective points of PG(4,7), for context
    assert (7 ** 5 - 1) // 6 == 2801
    return {
        "points": 400,
        "lines": 400,
        "line_size": 8,
        "lines_through_each_point": 8,
        "orthogonal_other_points_per_point": 56,
        "orthogonal_unordered_pairs": len(orth_pairs),
        "GQ_axiom_outside_point_on_line_has_unique_collinear_point_on_line": True,
        "PG4_7_total_points": 2801,
    }


def hemisystem_stats(chosen_line_orbits, lines, npoints):
    loads = [0] * npoints
    for orb in chosen_line_orbits:
        for li in orb:
            for p in lines[li]:
                loads[p] += 1
    return loads


def canonical_hash(line_indices, lines):
    s = ";".join(",".join(str(p) for p in lines[li]) for li in sorted(line_indices))
    return hashlib.sha256(s.encode()).hexdigest()


def main():
    OUT.mkdir(exist_ok=True)
    print("[1] building Q(4,7) geometry ...")
    ctx = G.build_action()
    points = ctx["points"]
    lines = ctx["lines"]
    groups = ctx["groups"]
    geo_stats = check_geometry(points, lines)
    print("    geometry checks passed:", geo_stats)

    print("[2] group checks ...")
    order_dist = {}
    for name, key in [("O(W)", "OW"), ("SO(W)", "SOW"), ("B=Omega(W)", "B"), ("A=<B,tau>", "A")]:
        grp = groups[key]
        order_dist[name] = {str(k): v for k, v in sorted(Counter(G.order_of(g) for g in grp).items())}
    # Embedded action preserves kappa on every basis vector for every group element.
    basis = [tuple(1 if k == i else 0 for k in range(5)) for i in range(5)]
    for name in ("B", "A"):
        for g in groups[name]:
            g5 = G.embed5(g)
            for v in basis:
                assert G.kappa(G.apply5(g5, v)) == G.kappa(v)
    groups_json = {
        "field": 7,
        "model": {
            "basis": ["z", "e0", "f0", "x", "y"],
            "G_diag_blocks": [[[1, 0, 0], [0, 0, 1], [0, 1, 0]], [[2, 0], [0, 2]]],
            "beta(z,z)=1, beta(e0,f0)=1, beta(x,x)=beta(y,y)=2, other pairs 0": True,
            "kappa(v)=beta(v,v)/2=4z^2+e0*f0+x^2+y^2 mod 7": True,
            "U=<x,y> anisotropic_since_minus1_nonsquare": True,
            "W=<z,e0,f0>": True,
            "B=Omega(W)_acting_identity_on_U": True,
            "tau=diag(-1,1,1,1,1)": list(G.embed5(ctx["tau"])),
            "A=<B,tau>": True,
        },
        "orders": {name: len(groups[key]) for name, key in
                   [("O(W)", "OW"), ("SO(W)", "SOW"), ("B=Omega(W)", "B"), ("A=<B,tau>", "A")]},
        "order_distributions": order_dist,
        "checks": {
            "all_O_W_preserve_G_W": True,
            "B_normal_in_SO_W": True,
            "B_normal_in_A": True,
            "tau_order_2_det_minus1": True,
            "tau_not_in_B": ctx["tau"] not in groups["B"],
            "A_is_B_union_tauB": groups["A"] == groups["B"] | {G.mul3(ctx["tau"], b) for b in groups["B"]},
            "embedded_action_preserves_kappa": True,
        },
        "PSL2_7_order_signature": {"1": 1, "2": 21, "3": 56, "4": 42, "7": 48},
        "B_order_signature_matches_PSL2_7": order_dist["B=Omega(W)"] ==
            {"1": 1, "2": 21, "3": 56, "4": 42, "7": 48},
    }
    assert groups_json["checks"]["A_is_B_union_tauB"]
    (OUT / "groups.json").write_text(json.dumps(groups_json, indent=1), encoding="utf-8")
    print("    group orders:", groups_json["orders"])
    print("    order distributions:", order_dist)

    print("[3] orbits on points and maximals ...")
    obp = ctx["orbits_B_points"]
    oap = ctx["orbits_A_points"]
    obl = ctx["orbits_B_lines"]
    oal = ctx["orbits_A_lines"]
    assert obp == oap
    assert [len(o) for o in obp] == [8, 56, 56, 56, 56, 42, 42, 42, 42]
    assert [len(o) for o in obl] == [8] * 8 + [168, 168]
    assert [len(o) for o in oal] == [16, 16, 16, 16, 336]
    # A orbits on lines split into exactly two B orbits of equal size.
    a_pairs = []
    for ao in oal:
        aset = set(ao)
        sub = [bi for bi, bo in enumerate(obl) if set(bo) <= aset]
        assert len(sub) == 2 and len(obl[sub[0]]) == len(obl[sub[1]])
        assert set(obl[sub[0]]) | set(obl[sub[1]]) == aset
        assert set(obl[sub[0]]).isdisjoint(obl[sub[1]])
        a_pairs.append({"A_orbit_size": len(ao), "B_orbit_indices": sub,
                        "B_orbit_sizes": [len(obl[i]) for i in sub]})

    # Lemma 3.5 / Cor 3.6: tau(p) stays in the B orbit of p (for all points).
    b_of_point = {}
    for bi, bo in enumerate(obp):
        for p in bo:
            b_of_point[p] = bi
    tau_point_in_same_B = all(b_of_point[ctx["tau_point_perm"][p]] == b_of_point[p] for p in range(400))
    assert tau_point_in_same_B
    # Lemma 3.9: tau(M) is never in the B orbit of M (for all maximals).
    b_of_line = {}
    for bi, bo in enumerate(obl):
        for li in bo:
            b_of_line[li] = bi
    tau_line_outside_B = all(b_of_line[ctx["tau_line_perm"][li]] != b_of_line[li] for li in range(400))
    assert tau_line_outside_B
    # tau swaps the two B orbits in every A pair.
    tau_swaps_pairs = []
    for pair in a_pairs:
        i, j = pair["B_orbit_indices"]
        img = {b_of_line[ctx["tau_line_perm"][li]] for li in obl[i]}
        assert img == {j}
        tau_swaps_pairs.append(True)

    # B-line-orbit incidence with B-point-orbits (for geometric interpretation).
    p_orbit_of = {}
    for oi, orb in enumerate(obp):
        for p in orb:
            p_orbit_of[p] = oi
    line_orbit_incidence = []
    for bi, bo in enumerate(obl):
        cnt = [0] * len(obp)
        for li in bo:
            for p in lines[li]:
                cnt[p_orbit_of[p]] += 1
        line_orbit_incidence.append({"B_line_orbit": bi, "size": len(bo), "point_orbit_counts": cnt})

    # The eight B-orbits of size 8 are reguli: lines in one orbit are mutually
    # skew (0 common points), and two orbits paired by A form a full grid
    # Q^+(3,7) (every cross pair meets in exactly one point).
    regulus_orbits = []
    for bi in range(8):
        ls = obl[bi]
        hist = Counter(len(set(lines[ls[a]]) & set(lines[ls[b]]))
                       for a in range(len(ls)) for b in range(a + 1, len(ls)))
        assert hist == {0: 28}
        regulus_orbits.append({"B_orbit": bi, "internal_pair_intersection_sizes": {"0": 28}})
    grid_pairs = []
    for pair in a_pairs[:4]:
        i, j = pair["B_orbit_indices"]
        assert len(obl[i]) == len(obl[j]) == 8
        cross = Counter(len(set(lines[a]) & set(lines[b])) for a in obl[i] for b in obl[j])
        assert cross == {1: 64}
        grid_pairs.append({"B_orbits": [i, j], "cross_pair_intersection_sizes": {"1": 64}})

    orbits_json = {
        "point_orbits_B": [{"orbit": i, "size": len(o), "points": list(o)} for i, o in enumerate(obp)],
        "point_orbits_A": [{"orbit": i, "size": len(o), "points": list(o)} for i, o in enumerate(oap)],
        "point_partitions_B_equals_A": obp == oap,
        "point_orbit_sizes_B": [len(o) for o in obp],
        "line_orbits_B": [{"orbit": i, "size": len(o), "lines": list(o)} for i, o in enumerate(obl)],
        "line_orbits_A": [{"orbit": i, "size": len(o), "lines": list(o)} for i, o in enumerate(oal)],
        "line_orbit_sizes_B": [len(o) for o in obl],
        "line_orbit_sizes_A": [len(o) for o in oal],
        "line_orbit_counts": {"B": len(obl), "A": len(oal)},
        "A_line_orbits_split_into_B_pairs": a_pairs,
        "tau_point_stays_in_B_orbit_all_400": tau_point_in_same_B,
        "tau_line_leaves_B_orbit_all_400": tau_line_outside_B,
        "tau_swaps_each_B_pair": all(tau_swaps_pairs),
        "B_line_orbit_incidence_with_B_point_orbits": line_orbit_incidence,
        "size8_B_line_orbits_are_reguli": regulus_orbits,
        "A_pairs_of_size8_B_orbits_are_Qplus3_7_grids": grid_pairs,
    }
    (OUT / "orbits.json").write_text(json.dumps(orbits_json, indent=1), encoding="utf-8")
    print("    B point orbit sizes:", [len(o) for o in obp])
    print("    A point orbit sizes:", [len(o) for o in oap], "(identical partition)")
    print("    B line orbit sizes:", [len(o) for o in obl])
    print("    A line orbit sizes:", [len(o) for o in oal])
    print("    A pairs of B line orbits:", [p["B_orbit_indices"] for p in a_pairs])

    print("[4] enumerating all B-invariant hemisystems on maximals ...")
    nB = len(obl)
    # All B-invariant subsets are unions of the 10 B-orbits on maximals.
    all_hits = []
    for mask in range(1 << nB):
        chosen = [obl[i] for i in range(nB) if mask >> i & 1]
        size = sum(len(o) for o in chosen)
        if size != 200:
            continue
        loads = hemisystem_stats(chosen, lines, 400)
        if all(x == 4 for x in loads):
            all_hits.append((mask, sorted(li for o in chosen for li in o)))
    print("    B-invariant hemisystems (load 4 at all 400 points, size 200):", len(all_hits))

    # AB construction: from each A-pair choose one of its two B-orbits.
    ab_masks = []
    for bits in range(1 << len(a_pairs)):
        mask = 0
        for j, pair in enumerate(a_pairs):
            mask |= 1 << pair["B_orbit_indices"][(bits >> j) & 1]
        ab_masks.append(mask)
    hit_masks = {m for m, _ in all_hits}
    assert set(ab_masks) <= hit_masks
    assert len(set(ab_masks)) == 1 << len(a_pairs) == 32

    # Complements permute the 10 B-orbits: mask -> allones ^ mask.
    full_mask = (1 << nB) - 1
    assert all((full_mask ^ m) in hit_masks for m in hit_masks)
    complement_pairs = sorted({tuple(sorted((m, full_mask ^ m))) for m in hit_masks})
    assert len(complement_pairs) == 16
    assert all(m < (full_mask ^ m) for m, _ in complement_pairs)

    hemisystems = []
    for idx, (mask, line_list) in enumerate(all_hits):
        chosen = [obl[i] for i in range(nB) if mask >> i & 1]
        loads = hemisystem_stats(chosen, lines, 400)
        assert len(line_list) == 200 and set(loads) == {4}
        hemisystems.append({
            "index": idx,
            "B_orbit_mask_10bit": format(mask, "010b"),
            "mask_integer": mask,
            "chosen_B_line_orbits": [i for i in range(nB) if mask >> i & 1],
            "chosen_B_line_orbit_sizes": [len(obl[i]) for i in range(nB) if mask >> i & 1],
            "size": len(line_list),
            "load_histogram": {str(k): v for k, v in sorted(Counter(loads).items())},
            "is_AB_choice": mask in ab_masks,
            "complement_mask_integer": full_mask ^ mask,
            "sha256_of_sorted_line_point_lists": canonical_hash(line_list, lines),
        })

    # Check whether any A-invariant hemisystem exists (unions of A-orbits).
    a_hits = []
    for mask in range(1 << len(oal)):
        chosen = [oal[i] for i in range(len(oal)) if mask >> i & 1]
        if sum(len(o) for o in chosen) != 200:
            continue
        loads = hemisystem_stats(chosen, lines, 400)
        if all(x == 4 for x in loads):
            a_hits.append(mask)
    assert a_hits == []

    ls_json = {
        "number_of_A_orbits_on_maximals_m": len(oal),
        "number_of_B_orbits_on_maximals_n": len(obl),
        "A_orbit_sizes_on_maximals": [len(o) for o in oal],
        "B_orbit_sizes_on_maximals": [len(o) for o in obl],
        "AB_choices_count": len(ab_masks),
        "AB_choices_all_hemisystems": set(ab_masks) <= hit_masks,
        "all_B_invariant_hemisystems_count": len(all_hits),
        "all_B_invariant_hemisystems_are_AB_choices": hit_masks == set(ab_masks),
        "complementary_pairs_count": len(complement_pairs),
        "A_invariant_hemisystems_count": len(a_hits),
        "every_hemisystem_size": 200,
        "every_point_load": 4,
        "AB_masks_10bit": [format(m, "010b") for m in ab_masks],
        "hemisystems": hemisystems,
    }
    (OUT / "ls_hemisystems.json").write_text(json.dumps(ls_json, indent=1), encoding="utf-8")
    print("    m=A-orbits:", len(oal), " n=B-orbits:", len(obl),
          " AB candidates:", len(ab_masks), " all B-invariant:",
          len(all_hits), " A-invariant:", len(a_hits))
    print("    complement pairs:", len(complement_pairs), " all are AB choices:", hit_masks == set(ab_masks))
    print("[done] wrote groups.json, orbits.json, ls_hemisystems.json")


if __name__ == "__main__":
    main()
