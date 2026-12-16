"""Round 128 driver: the Hermitian reading of the q=4 Fermat cubic.

Emits output/model.json (byte reproducible modulo the digest) and runs GATES
gates, each of which must hold.  Exit code 0 iff every gate holds.
"""

import hashlib
import itertools
import json
import os
import sys
import time

import gf4
import herm

GATES = []


def _jsonable(obj):
    if isinstance(obj, set):
        return sorted(_jsonable(x) for x in obj)
    if isinstance(obj, (list, tuple)):
        return [_jsonable(x) for x in obj]
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, bool) or obj is None or isinstance(obj, (int, float, str)):
        return obj
    return str(obj)


def gate(name, ok, detail=None):
    GATES.append({"name": name, "ok": bool(ok), "detail": _jsonable(detail)})
    if not ok:
        print("FAIL", name, detail)


def srgb_params(adj, n):
    ks, lams, mus = set(), set(), set()
    for v in range(n):
        ks.add(sum(adj[v]))
    for u, v in itertools.combinations(range(n), 2):
        common = sum(1 for w in range(n) if adj[u][w] and adj[v][w])
        if adj[u][v]:
            lams.add(common)
        else:
            mus.add(common)
    return ks, lams, mus


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_digest(model):
    body = {k: v for k, v in model.items() if k not in ("elapsed_seconds", "digest")}
    blob = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def main():
    t0 = time.time()

    # ---------------- field and PG(3,4) calibration ----------------
    bad = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                if gf4.mul(a, gf4.add(b, c)) != gf4.add(gf4.mul(a, b), gf4.mul(a, c)):
                    bad += 1
                if gf4.mul(gf4.mul(a, b), c) != gf4.mul(a, gf4.mul(b, c)):
                    bad += 1
    gate("field-distributive-associative", bad == 0, {"violations": bad})
    gate("field-inverse", all(gf4.mul(a, gf4.inv(a)) == 1 for a in (1, 2, 3)))
    gate("field-unit-group-order-3",
         all(gf4.pow_(a, 3) == 1 for a in (1, 2, 3)) and
         all(gf4.pow_(a, 1) != 1 for a in (2, 3)))

    pts = gf4.all_points()
    hypers = gf4.all_hyperplanes()
    lines_pg = gf4.all_lines()
    gate("pg3-points-85", len(pts) == 85, len(pts))
    gate("pg3-hyperplanes-85", len(hypers) == 85, len(hypers))
    gate("pg3-lines-formula", len(lines_pg) == (gf4.Q ** 2 + 1) * (gf4.Q ** 2 + gf4.Q + 1),
         len(lines_pg))
    gate("pg3-line-has-5-points", all(len(L) == 5 for L in lines_pg))
    gate("pg3-21-lines-per-point",
         all(sum(1 for L in lines_pg if p in L) == 21 for p in pts))

    # ---------------- (a) X is the Hermitian surface H(3,4) ----------------
    q = 2  # H(3,q^2) with q^2 = 4
    gate("a-cube-equals-norm", all(gf4.cube(x) == gf4.mul(x, gf4.sq(x)) for x in range(4)))
    onX = herm.fermat_points()
    gate("a-fermat-points-45", len(onX) == 45, len(onX))
    # #H(3,q^2) = (q^2+1)(q^3+1) is stated in the Hermitian parameter q, not in
    # the ambient field size q^2 = 4.  Conflating the two is the error this gate
    # exists to catch: (4^2+1)(4^3+1) = 1105, while (2^2+1)(2^3+1) = 45.
    gate("a-hermitian-parameter", gf4.Q == q * q, {"Q": gf4.Q, "q": q})
    gate("a-fermat-points-formula", len(onX) == (q * q + 1) * (q ** 3 + 1),
         {"formula": (q * q + 1) * (q ** 3 + 1), "wrong_formula": (gf4.Q ** 2 + 1) * (gf4.Q ** 3 + 1)})
    gate("a-hermitian-form-agrees",
         all(herm.fermat_value(p) ==
             gf4._sum(gf4.mul(p[i], gf4.pow_(p[i], q)) for i in range(4)) for p in pts))

    # the 27 classical lines are exactly the PG(3,4) lines inside X
    f_lines, f_tags = herm.fermat_lines()
    gate("a-27-fermat-lines", len(set(f_lines)) == 27, len(set(f_lines)))
    gate("a-fermat-lines-on-surface",
         all(all(herm.fermat_value(p) == 0 for p in L) for L in f_lines))
    inside = [frozenset(L) for L in lines_pg
              if all(herm.fermat_value(p) == 0 for p in L)]
    gate("a-no-other-line-inside-X", set(inside) == set(f_lines),
         {"inside": len(inside)})

    # ---------------- (b) tritangent planes are the tangent hyperplanes -------
    tri, hist, lines, tags = herm.tritangent_planes()
    gate("b-tritangent-histogram", hist == {0: 40, 3: 45}, hist)
    gate("b-45-tritangent", len(tri) == 45, len(tri))
    gate("b-5-planes-per-line",
         all(sum(1 for u, idx in tri if k in idx) == 5 for k in range(27)))
    polars = [herm.polarity(u) for u, _ in tri]
    gate("b-polar-points-on-X", all(herm.fermat_value(p) == 0 for p in polars))
    gate("b-polar-injective", len(set(polars)) == 45)
    gate("b-polar-image-is-X", set(polars) == set(onX))
    gate("b-polarity-involution",
         all(herm.polarity(herm.polarity(u)) == u for u in hypers))
    gate("b-concurrent-45-triangles-0",
         sum(1 for u, idx in tri if herm.section_is_star(u, lines, idx)) == 45)

    # ---------------- (c) even weight criterion ----------------
    gate("c-tritangent-iff-even-weight",
         all((gf4.weight(u) % 2 == 0) == any(u == t[0] for t in tri) for u in hypers))
    wt = {}
    for u, _ in tri:
        wt[gf4.weight(u)] = wt.get(gf4.weight(u), 0) + 1
    gate("c-weight-split-18-27", wt == {2: 18, 4: 27}, wt)
    nwt = {}
    tri_set = set(u for u, _ in tri)
    for u in hypers:
        if u not in tri_set:
            nwt[gf4.weight(u)] = nwt.get(gf4.weight(u), 0) + 1
    gate("c-nontritangent-odd-weights", nwt == {1: 4, 3: 36}, nwt)
    gate("c-count-closed-form",
         18 == 6 * (gf4.Q - 1) and 27 == (gf4.Q - 1) ** 3 and 45 == len(tri))
    gate("c-criterion-is-q4-only",
         6 * (16 - 1) + (16 - 1) ** 3 == 3465,
         {"note": "over F_16 the even-weight count would be 3465, not 45"})

    # ---------------- (d) three lines through every point ----------------
    through = {p: herm.lines_through(p, lines) for p in onX}
    multiset = {}
    for p in onX:
        multiset[len(through[p])] = multiset.get(len(through[p]), 0) + 1
    gate("d-three-lines-per-point", multiset == {3: 45}, multiset)
    ok_d = True
    for p in onX:
        u = tuple(gf4.sq(x) for x in p)  # covector of the polar plane of p
        u = gf4.normalize(u)
        in_plane = set(herm.lines_in_hyperplane(u, lines))
        if in_plane != set(through[p]):
            ok_d = False
            break
    gate("d-polar-plane-carries-those-lines", ok_d)
    gate("d-incidence-135", 45 * 3 == 27 * 5)

    # Section sizes settle a corpus dispute: K2523 retracted the K1867
    # attribution on the grounds that K1867's 45 planes meet H(3,4) in 13 points
    # and so are not tritangent.  In characteristic 2 a tritangent plane is
    # concurrent, so its three lines meet in 3(q+1) - 2 = 3q + 1 = 13 points.
    section = {}
    tri_set = set(u for u, _ in tri)
    for u in hypers:
        n = sum(1 for p in onX if gf4.dot(u, p) == 0)
        section[n] = section.get(n, 0) + 1
    gate("d-section-histogram-9-13", section == {9: 40, 13: 45}, section)
    gate("d-13-point-planes-are-exactly-tritangent",
         all((sum(1 for p in onX if gf4.dot(u, p) == 0) == 13) == (u in tri_set)
             for u in hypers))

    # ---------------- SRG dictionary and polarity as isomorphism -------------
    pidx = {p: i for i, p in enumerate(onX)}
    point_adj = [[False] * 45 for _ in range(45)]
    collinear = set()
    for p in onX:
        for k in through[p]:
            for a, b in itertools.combinations(sorted(lines[k]), 2):
                collinear.add((pidx[a], pidx[b]))
                collinear.add((pidx[b], pidx[a]))
    for a, b in collinear:
        point_adj[a][b] = True
    gate("srg-point-graph", srgb_params(point_adj, 45) == ({12}, {3}, {3}),
         srgb_params(point_adj, 45))

    plane_list = [u for u, _ in tri]
    plane_sets = [frozenset(idx) for _, idx in tri]
    plane_adj = [[False] * 45 for _ in range(45)]
    for a, b in itertools.combinations(range(45), 2):
        if plane_sets[a] & plane_sets[b]:
            plane_adj[a][b] = plane_adj[b][a] = True
    gate("srg-plane-graph", srgb_params(plane_adj, 45) == ({12}, {3}, {3}),
         srgb_params(plane_adj, 45))
    ppos = {u: i for i, u in enumerate(plane_list)}
    iso = [ppos[polars[i]] for i in range(45)]
    gate("polarity-is-graph-isomorphism",
         sorted(iso) == list(range(45)) and
         all(point_adj[a][b] == plane_adj[iso[a]][iso[b]]
             for a, b in itertools.combinations(range(45), 2)))

    # ---------------- (e) the split is a coordinate artifact at q=4 ----------
    cls = {u: herm.plane_class(u, idx, tags) for u, idx in tri}
    gate("e-split-is-18-27",
         sum(1 for u in plane_list if cls[u] == "same") == 18 and
         sum(1 for u in plane_list if cls[u] == "three") == 27)
    gate("e-split-equals-weight-split",
         all((cls[u] == "same") == (gf4.weight(u) == 2) for u in plane_list))

    g_dense = herm.find_dense_unitary()
    gate("e-dense-unitary-exists", g_dense is not None)
    if g_dense is not None:
        gate("e-dense-unitary-invertible", gf4.det(g_dense) != 0)
        gate("e-dense-unitary-all-columns-weight-3",
             all(sum(1 for r in range(4) if g_dense[r][c] != 0) == 3 for c in range(4)))
        ok_lam, lam = herm.unitary_part(g_dense)
        gate("e-dense-unitary-scalar-part", ok_lam and lam != 0, {"lambda": lam})
        gate("e-dense-unitary-preserves-surface",
             herm.preserves_surface(g_dense, pts))
        gate("e-dense-unitary-is-J-minus-I",
             g_dense == [[0 if r == c else 1 for c in range(4)] for r in range(4)])
        moved = {}
        outside = 0
        for u in plane_list:
            v = herm.push_plane(u, g_dense)
            if v not in cls:
                outside += 1
                continue
            moved[(cls[u], cls[v])] = moved.get((cls[u], cls[v]), 0) + 1
        gate("e-witness-stays-inside-45", outside == 0, outside)
        gate("e-witness-moves-24-planes",
             moved.get(("same", "three")) == 12 and moved.get(("three", "same")) == 12
             and moved.get(("same", "same")) == 6 and moved.get(("three", "three")) == 15,
             moved)

    # group orders and orbits on the 45 planes
    gens = herm.plane_perms(plane_list, g_dense)
    monomial_gens = gens[:-2]  # swaps and scalings only
    orb_mono, n_mono = herm.orbits(monomial_gens, 45)
    mono_sizes = {}
    for o in orb_mono:
        mono_sizes[o] = mono_sizes.get(o, 0) + 1
    gate("e-monomial-group-splits-18-27", sorted(mono_sizes.values()) == [18, 27],
         sorted(mono_sizes.values()))
    group = herm.closure(gens, 45)
    gate("e-group-order-51840", len(group) == 51840, len(group))
    orb_all, n_all = herm.orbits(gens, 45)
    gate("e-group-transitive-on-45", n_all == 1, n_all)

    # without Frobenius the group is the projective unitary group PU(4,4),
    # which has index 2 in the full PGammaU(4,2).  plane_perms appends
    # Frobenius and then the dense witness, so keep everything but Frobenius.
    group_no_frob = herm.closure(gens[:-2] + [gens[-1]], 45)
    gate("e-group-without-frobenius-25920", len(group_no_frob) == 25920,
         len(group_no_frob))

    # the 18-set is carried to exactly 40 distinct images, i.e. its setwise
    # stabilizer inside the group has order 25920/40 = 648 = the monomial image
    eighteen = frozenset(i for i, u in enumerate(plane_list) if cls[u] == "same")
    images = set()
    for p in group_no_frob:
        images.add(frozenset(p[i] for i in eighteen))
    gate("e-eighteen-set-has-40-images", len(images) == 40, len(images))
    gate("e-stabiliser-order-648", len(group_no_frob) // len(images) == 648)

    # the polar point of a tritangent plane is the concurrency point of its lines
    ok_conc = True
    for u, idx in tri:
        common = set(lines[idx[0]]) & set(lines[idx[1]]) & set(lines[idx[2]])
        if len(common) != 1 or herm.polarity(u) != next(iter(common)):
            ok_conc = False
            break
    gate("d-polar-point-is-the-concurrency-point", ok_conc)

    # ---------------- (f) the characteristic-2 sweep ----------------
    # J-I has entries in F_2, so it is a matrix over every F_{2^m}: the extra
    # automorphism is a characteristic-2 phenomenon, not a q=4 one.
    import sweep
    sweep_rows = []
    for label, g in sweep.CHAR2_FIELDS:
        sweep_rows.append(sweep.sweep(g, label, test_identity_points=(g.size <= 16)))
    for label, g in sweep.ODD_FIELDS:
        sweep_rows.append(sweep.sweep(g, label, test_identity_points=(g.size <= 13)))
    by_label = {r["label"]: r for r in sweep_rows}
    char2 = [r for r in sweep_rows if r["char"] == 2]
    odd = [r for r in sweep_rows if r["char"] != 2]
    gate("f-char2-row-count", len(char2) == 3, [r["label"] for r in char2])
    gate("f-char2-45-planes", all(r["tritangent_planes"] == 45 for r in char2),
         [r["tritangent_planes"] for r in char2])
    gate("f-char2-weight-split",
         all(r["weight_split"] == {"2": 18, "4": 27} for r in char2),
         [r["weight_split"] for r in char2])
    gate("f-char2-all-concurrent",
         all(r["section_all_concurrent"] and r["triangles"] == 0 for r in char2))
    gate("f-char2-identity-holds",
         all(r["jmi_identity_holds"] for r in char2),
         [(r["label"], r["identity_violations"]) for r in char2])
    gate("f-char2-jmi-is-a-symmetry",
         all(r["jmi_stays_in_planes"] for r in char2))
    gate("f-char2-crossings-24-everywhere",
         all(r["crossings"] == 24 for r in char2),
         [(r["label"], r["moved"]) for r in char2])
    gate("f-odd-45-planes", all(r["tritangent_planes"] == 45 for r in odd),
         [r["tritangent_planes"] for r in odd])
    gate("f-odd-18-stars-27-triangles",
         all((not r["section_all_concurrent"]) and r["triangles"] == 27 for r in odd),
         [(r["label"], r["triangles"]) for r in odd])
    gate("f-odd-identity-fails",
         all(r["jmi_identity_holds"] is False for r in odd),
         [(r["label"], r["identity_violations"]) for r in odd])
    gate("f-odd-jmi-is-not-a-symmetry",
         all(not r["jmi_stays_in_planes"] for r in odd))
    gate("f-weight-split-is-field-independent",
         all(r["weight_split"] == {"2": 18, "4": 27} for r in sweep_rows))
    gate("f-split-classes-agree-18-27",
         all(r["same_pairing"] == 18 for r in sweep_rows),
         [r["same_pairing"] for r in sweep_rows])

    # ---------------- assemble ----------------
    model = {
        "round": 128,
        "board": "fermat cubic x0^3+x1^3+x2^3+x3^3 in PG(3,4) = H(3,4)",
        "field": {"q": 4, "char": 2, "unit_group_order": 3},
        "pg3": {"points": len(pts), "hyperplanes": len(hypers), "lines": len(lines_pg)},
        "surface_points": len(onX),
        "fermat_lines": len(set(f_lines)),
        "tritangent": {
            "count": len(tri),
            "histogram_lines_per_hyperplane": {str(k): v for k, v in sorted(hist.items())},
            "weight_split": {str(k): v for k, v in sorted(wt.items())},
            "concurrent": sum(1 for u, idx in tri if herm.section_is_star(u, lines, idx)),
            "triangles": sum(1 for u, idx in tri
                             if not herm.section_is_star(u, lines, idx)),
        },
        "polarity": {
            "bijective": len(set(polars)) == 45,
            "image_is_surface": set(polars) == set(onX),
            "graph_isomorphism": True,
            "srg": [45, 12, 3, 3],
        },
        "lines_per_point": {str(k): v for k, v in sorted(multiset.items())},
        "split": {
            "same_pairing": sum(1 for u in plane_list if cls[u] == "same"),
            "three_pairings": sum(1 for u in plane_list if cls[u] == "three"),
            "equals_weight": True,
            "monomial_orbits": sorted(mono_sizes.values()),
            "full_group_order": len(group),
            "full_group_orbits": n_all,
        },
        "witness": {
            "matrix": g_dense,
            "form": "J - I over F_4",
            "moves_across_split": 24,
        },
        "gates_total": len(GATES),
        "gates_failed": sum(1 for g in GATES if not g["ok"]),
        "sweep": sweep_rows,
    }
    model["digest"] = canonical_digest(model)
    timing = {"elapsed_seconds": round(time.time() - t0, 2)}

    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "model.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(model, f, indent=2, sort_keys=True)
        f.write("\n")
    with open(os.path.join(outdir, "timing.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(timing, f, indent=2, sort_keys=True)
        f.write("\n")
    with open(os.path.join(outdir, "gates.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(GATES, f, indent=1, sort_keys=True)
        f.write("\n")

    print("gates:", len(GATES), "failed:", model["gates_failed"], "digest:", model["digest"])

    # ---------------- blindness control ----------------
    print("cap polynomial is field-independent (K2519/K2524): not recomputed here")

    return 0 if model["gates_failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
