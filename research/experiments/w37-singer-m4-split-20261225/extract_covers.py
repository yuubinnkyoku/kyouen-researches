"""Extract all Singer-invariant line-side m-ovoids (m=4) of W(3,7).

For each of the five order-25 classes a in {1,2,3,6,9} of class_census.py:
  * rebuild the census geometry from the tracked code, verify J, orbits and N
    against output/class_resolved_census.json;
  * enumerate all subsets of 8 of the 16 line orbits whose union has load 4 at
    every point orbit (the line-side census condition);
  * verify every resulting 200-line set directly on the 400 points;
  * deduplicate globally by the line-index set (line indexing is identical in
    all five classes because J is identical).

Writes output/invariant_m4_covers.json.  Run:  python extract_covers.py
"""

from __future__ import annotations

import itertools
import json
import time

import common as C

LOG = open(C.HERE / "output" / "run_extract.log", "w", encoding="utf-8")


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def orbit_subsets(N, m):
    r = 2 * m
    return [list(comb) for comb in itertools.combinations(range(16), r)
            if all(sum(N[k][j] for k in comb) == m for j in range(16))]


def main():
    t0 = time.time()
    inputs = {
        "class_census.py": C.sha256(C.CENSUS_DIR / "class_census.py"),
        "class_resolved_census.json": C.sha256(C.CENSUS_JSON),
        "wplane.py": C.sha256(C.WPLANE_DIR / "wplane.py"),
        "w37geo.py": C.sha256(C.REPO / "research/experiments/w37-2covers-20261209/w37geo.py"),
        "dual_q7_m2.json": C.sha256(C.SATCL_DIR / "output/dual_q7_m2.json"),
    }
    log("input sha256:")
    for k, v in inputs.items():
        log(f"  {k}: {v}")

    cen = C.rebuild_census()
    log(f"rebuilt census geometry for classes {C.CLASSES} in {time.time()-t0:.2f} s")
    log(f"J = {cen['J']}  (identical for all five classes)")
    log(f"census line_side counts m=0..8: {[cen['classes'][1]['line_side'][str(m)] for m in range(9)]}")
    log(f"census point_side counts m=0..8: {[cen['classes'][1]['point_side'][str(m)] for m in range(9)]}")
    lines = cen["lines"]
    N = cen["classes"][1]["N"]

    subsets_by_m = {str(m): orbit_subsets(N, m) for m in range(9)}
    for m in range(9):
        assert len(subsets_by_m[str(m)]) == C.LINE_SIDE_COUNTS[str(m)] == cen["classes"][1]["line_side"][str(m)]

    # ---- collect covers per class, verify directly, and compare across classes
    per_class = {}
    cover_records = {}
    for a in C.CLASSES:
        c = cen["classes"][a]
        combs = orbit_subsets(c["N"], 4)
        ids = []
        for comb in combs:
            lset = frozenset(li for k in comb for li in c["lorbs"][k])
            ok, info = C.verify_cover(lines, sorted(lset), 4)
            assert ok, (a, comb, info)
            assert info == {"size": 200, "point_load_hist": {4: 400}}, info
            # S-invariance under this class generator
            assert frozenset(c["lperm"][li] for li in lset) == lset
            rec = cover_records.setdefault(lset, {"orbit_sets": {}, "verified": info})
            rec["orbit_sets"][a] = comb
            ids.append(lset)
        assert len(ids) == 12 and len(set(ids)) == 12
        per_class[a] = ids

    # global deduplication
    distinct = sorted(cover_records, key=lambda s: tuple(cover_records[s]["orbit_sets"][C.CLASSES[0]]))
    log(f"labelled covers: {sum(len(v) for v in per_class.values())} (= 5 classes x 12)")
    log(f"distinct covers by line-index set: {len(distinct)}")
    # all five classes produce the same 12 sets, and the same orbit-set indices
    ref = set(per_class[C.CLASSES[0]])
    for a in C.CLASSES:
        assert set(per_class[a]) == ref
        assert all(sorted(cover_records[s]["orbit_sets"][a]) == sorted(cover_records[s]["orbit_sets"][C.CLASSES[0]])
                   for s in distinct)
    assert len(distinct) == 12
    log("all five classes produce the SAME 12 covers with the SAME 8-orbit subsets")

    id_of = {s: f"c{i:02d}" for i, s in enumerate(distinct)}
    covers = []
    for s in distinct:
        cid = id_of[s]
        comb = cover_records[s]["orbit_sets"][C.CLASSES[0]]
        comp = frozenset(range(400)) - s
        assert comp in cover_records, cid
        covers.append({
            "id": cid,
            "orbits": comb,
            "line_count": len(s),
            "lines": sorted(s),
            "present_in_classes": list(C.CLASSES),
            "class_orbit_sets": {str(a): cover_records[s]["orbit_sets"][a] for a in C.CLASSES},
            "point_load_hist": cover_records[s]["verified"]["point_load_hist"],
            "complement": id_of[comp],
            "s_invariant": True,
        })
    # validate complement pairing and orbit data
    for c in covers:
        i = int(c["id"][1:])
        assert c["complement"] == id_of[frozenset(range(400)) - distinct[i]]

    out = {
        "experiment": "w37-singer-m4-split-20261225",
        "description": "All Singer-invariant line-side m=4 covers of W(3,7), five classes x 12 labelled covers, deduplicated globally.",
        "q": 7, "m": 4, "num_points": 400, "num_lines": 400,
        "line_indexing": "census line index = position in lines sorted by sorted 8-tuple of point indices (same rule as wplane/w37geo, but the census symplectic form J is different from theirs; see output/index_map.json)",
        "input_sha256": inputs,
        "census_J": cen["J"],
        "census_quartic": list(cen["quartic"]), "census_zeta": list(cen["zeta"]),
        "per_class": {
            str(a): {
                "charpoly_low_to_high": cen["classes"][a]["charpoly"],
                "g": cen["classes"][a]["g"],
                "line_side_counts_m0_to_m8": [cen["classes"][a]["line_side"][str(m)] for m in range(9)],
                "point_side_counts_m0_to_m8": [cen["classes"][a]["point_side"][str(m)] for m in range(9)],
                "cover_ids": [id_of[s] for s in per_class[a]],
            } for a in C.CLASSES
        },
        "singer_subgroup_note": "g_a = g_1^a as matrices for a=1,2,3,6,9 (asserted), so all five classes are generators of the same cyclic subgroup S=<g_1> of order 25; S-invariant subsets are the same for all five.",
        "N": N,
        "N_orientation": "N[k][j] = # lines of line-orbit k through a fixed point of point-orbit j = # points of point-orbit j on a fixed line of line-orbit k; N[k][j] constant along both orbits.",
        "lines": lines,
        "points_lex": cen["points"],
        "point_orbits": cen["classes"][1]["porbs"],
        "line_orbits": cen["classes"][1]["lorbs"],
        "line_side_orbit_subsets": subsets_by_m,
        "distinct_cover_count": len(distinct),
        "labelled_cover_count": sum(len(v) for v in per_class.values()),
        "covers": covers,
    }
    C.write_json(C.HERE / "output" / "invariant_m4_covers.json", out)
    log(f"wrote output/invariant_m4_covers.json  ({len(covers)} covers x 200 lines) in {time.time()-t0:.2f} s")
    log("orbit subsets of each cover and complement:")
    for c in covers:
        log(f"  {c['id']}: orbits={c['orbits']} complement={c['complement']}")
    LOG.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
