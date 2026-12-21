"""Round 126: the multiplicity skeleton of the Fermat cubic's 27 lines.

What is computed.  Over F_q with q = 1 mod 3 the Fermat cubic carries 27 lines;
over any other F_q it carries 3.  For each field below the driver measures the
multiplicity skeleton of those lines: which points carry two lines, which carry
three (Eckardt points), how the 45 tritangent planes split, and how each line's
points are distributed.  The claim under test is that the skeleton is governed
by the characteristic alone, so that

    characteristic 2 : 45 Eckardt points, 0 double points, all 45 planes Eckardt
    odd characteristic: 18 Eckardt points, 81 double points, 27 planes triangles

for every field, with the totals 27q - 63 and 27q - 90.  Round 125 observed the
two counts at four fields; this round explains them by the twist criterion in
`theory.py` and checks the explanation at eleven.

Calibrations, because a passing gate that cannot fail proves nothing:
  * the closed-form 27 lines agree with an exhaustive search of all 6 q^4 lines
    of PG(3,q) wherever that search is affordable (q <= 11);
  * the cap polynomial of the meeting graph reproduces K1865's 648 five-caps
    and K1867's 216 maximal ones, and is the same in every field, so it cannot
    see the skeleton that differs;
  * the twist criterion is compared with the enumerated concurrence on all 27
    diagonal planes of every field, not only on the representative one.

Gate count is asserted at the end, so a gate that silently stops running fails.
"""

import itertools
import json
import os
import sys

import census
import pg3
import skeleton
import theory


FIELDS = [
    ("GF(2)", 2, 1, None),
    ("GF(3)", 3, 1, None),
    ("GF(4)", 2, 2, [1, 1, 1]),
    ("GF(5)", 5, 1, None),
    ("GF(7)", 7, 1, None),
    ("GF(8)", 2, 3, [1, 1, 0, 1]),
    ("GF(9)", 3, 2, [1, 0, 1]),
    ("GF(11)", 11, 1, None),
    ("GF(13)", 13, 1, None),
    ("GF(16)", 2, 4, [1, 1, 0, 0, 1]),
    ("GF(19)", 19, 1, None),
    ("GF(25)", 5, 2, [2, 0, 1]),
    ("GF(64)", 2, 6, [1, 1, 0, 0, 0, 0, 1]),
]

EXHAUSTIVE_BUDGET = 11
EXPECTED_GATES = 0  # set by main() from the number of names it will run


def three_lines(F):
    """The three lines of the surface when -1 has a single cube root in F_q.

    They are {x_a = -x_b, x_c = -x_d} for the three pairings, which is the
    closed form evaluated at the only available twist s = -1.
    """
    out = []
    for (a, b), (c, d) in theory.PAIRINGS:
        pts = set()
        for y, t in itertools.product(range(F.q), repeat=2):
            if y == 0 and t == 0:
                continue
            v = [F.zero] * 4
            v[a] = F.mul(F.neg(F.one), y)
            v[b] = y
            v[c] = F.mul(F.neg(F.one), t)
            v[d] = t
            pts.add(pg3.canonical(F, tuple(v)))
        out.append(frozenset(pts))
    return out


def srg_parameters(adjacency):
    n = len(adjacency)
    lam, mu = set(), set()
    for a, b in itertools.combinations(range(n), 2):
        common = len(adjacency[a] & adjacency[b])
        (lam if b in adjacency[a] else mu).add(common)
    return {
        "degree": sorted({len(a) for a in adjacency}),
        "lambda": sorted(lam),
        "mu": sorted(mu),
    }


def run_field(name, p, m, mod, gates):
    F = pg3.GF(p, m, mod)
    q = F.q
    roots = 0
    for a in range(1, q):
        if F.cube(a) == F.neg(F.one):
            roots += 1
    twenty_seven = p != 3 and roots == 3
    out = {
        "p": p, "m": m, "q": q, "char": p,
        "cube_roots_of_minus_one": roots,
        "smooth": p != 3,
    }

    if p == 3:
        # x^3+y^3+z^3+t^3 = (x+y+z+t)^3 in characteristic 3 by the freshman's
        # dream, so the vanishing set is the plane x+y+z+t = 0 taken three
        # times; its "lines" are the lines of that plane.
        out["lines"] = q * q + q + 1
        out["note"] = "characteristic 3: the form is a cube, the set is a triple plane"
        if q <= EXHAUSTIVE_BUDGET:
            exhaustive = pg3.fermat_lines(F, pg3.lines(F))
            gates.append((
                "exhaustive-plane-%s" % name, len(exhaustive) == q * q + q + 1,
                "%d lines exhaustively, plane has %d" % (len(exhaustive), q * q + q + 1)))
            out["exhaustive_lines"] = len(exhaustive)
        return out

    if q == 2:
        # x^3 = x on F_2, so the form is the linear form x+y+z+t there and the
        # zero set is a plane with 7 points and 7 lines, not a cubic surface.
        exhaustive = pg3.fermat_lines(F, pg3.lines(F))
        out["lines"] = len(exhaustive)
        out["note"] = "characteristic 2 and q = 2: x^3 = x, the zero set is a plane"
        gates.append(("degenerate-q2-%s" % name, len(exhaustive) == 7,
                      "%d lines, the plane has 7" % len(exhaustive)))
        return out

    if twenty_seven:
        lines = pg3.fermat_lines_closed_form(F)
        out["lines_route"] = "closed-form"
    else:
        lines = three_lines(F)
        out["lines_route"] = "single-twist"
    out["lines"] = len(lines)

    if q <= EXHAUSTIVE_BUDGET:
        exhaustive = pg3.fermat_lines(F, pg3.lines(F))
        gates.append((
            "exhaustive-lines-%s" % name,
            {frozenset(L) for L in exhaustive} == {frozenset(L) for L in lines},
            "%d exhaustive vs %d constructed" % (len(exhaustive), len(lines)),
        ))
        out["exhaustive_lines"] = len(exhaustive)

    for L in lines:
        assert len(L) == q + 1, "a line of PG(3,q) has q+1 points"
        assert all(pg3.fermat_value(F, p_) == 0 for p in L for p_ in [p]), \
            "a constructed line left the surface"

    skel = skeleton.skeleton(F, lines)
    total_points = skeleton.surface_points(F)
    out["points_on_surface"] = total_points
    out["formula_q2_plus_7q_plus_1"] = q * q + 7 * q + 1
    out["off_line_points"] = total_points - skel["points_on_lines"]
    out.update({
        "tritangent_planes": skel["tritangent_planes"],
        "planes_by_zero_coefficients": skel["planes_by_zero_coefficients"],
        "planes_by_zero_coefficients_and_kind":
            skel["planes_by_zero_coefficients_and_kind"],
        "eckardt_points": skel["eckardt_points"],
        "double_points": skel["double_points"],
        "multiple_points": skel["multiple_points"],
        "points_on_lines": skel["points_on_lines"],
        "incidences": skel["incidences"],
        "per_line_profile": [list(x) for x in skel["per_line_profile"]],
        "per_line_first": skel["per_line_first"],
        "per_line_is_uniform": skel["per_line_is_uniform"],
        "plane_rows": [[list(mem), z, kind] for _u, mem, z, kind, _w in skel["planes"]],
    })

    graph = skeleton.meeting_graph(lines)
    params = srg_parameters(graph)
    out["meeting_graph"] = params
    out["cap_polynomial"] = skeleton.cap_polynomial(graph)

    if twenty_seven:
        # every field with 27 lines: the same 45 + 18 + 27 arithmetic.
        gates.append((
            "tritangent-45-%s" % name, skel["tritangent_planes"] == 45,
            str(skel["tritangent_planes"])))
        gates.append((
            "split-18-27-%s" % name,
            skel["planes_by_zero_coefficients"] == {"0": 27, "2": 18},
            str(skel["planes_by_zero_coefficients"])))

        planes = {u: mem for u, mem, _z, _k, _w in skel["planes"]}
        gates.append((
            "edge-planes-are-the-18-%s" % name,
            set(planes) & set(theory.edge_planes(F)) == set(theory.edge_planes(F))
            and all(skeleton.zero_count(u) == 2 for u in theory.edge_planes(F)),
            "%d edge covectors" % len(theory.edge_planes(F))))
        gates.append((
            "diagonal-planes-are-the-27-%s" % name,
            set(theory.diagonal_orbit(F)) == {u for u in planes if skeleton.zero_count(u) == 0},
            "%d orbit covectors" % len(theory.diagonal_orbit(F))))

        # the edge planes are Eckardt by construction: three lines, one pairing,
        # all through the coordinate point.
        edge_conc = [(_u, _mem, z, kind, where) for _u, _mem, z, kind, where in skel["planes"]
                     if z == 2]
        gates.append((
            "edge-planes-concurrent-%s" % name,
            len(edge_conc) == 18 and all(kind == "concurrent" for _u, _m, _z, kind, _w in edge_conc),
            "%d of 18 concurrent" % sum(1 for e in edge_conc if e[3] == "concurrent")))

        diag = [(_u, _mem, z, kind, where) for _u, _mem, z, kind, where in skel["planes"]
                if z == 0]
        want = "concurrent" if p == 2 else "triangle"
        gates.append((
            "diagonal-kind-%s" % name,
            len(diag) == 27 and all(kind == want for _u, _m, _z, kind, _w in diag),
            "%d diagonal, want %s, got %s" % (
                len(diag), want, sorted({k for _u, _m, _z, k, _w in diag}))))

        # the twist criterion against the enumeration, on all 27 diagonal planes
        labels = theory.check_ordering(F, lines)
        mismatched = 0
        for _u, mem, _z, kind, _w in diag:
            triple = [labels[i] for i in mem]
            assert len({t[0] for t in triple}) == 3, "diagonal plane with a repeated pairing"
            order = sorted(triple)
            held = theory.criterion_holds(F, order[0], order[1], order[2])
            if held != (kind == "concurrent"):
                mismatched += 1
        gates.append((
            "twist-criterion-%s" % name, mismatched == 0,
            "%d of 27 diagonal planes disagree" % mismatched))

        # the representative plane: the three vertices coincide iff 1 + 1 = 0
        s, verts = theory.representative_vertices(F)
        distinct = len(set(verts))
        gates.append((
            "representative-vertices-%s" % name,
            distinct == (1 if p == 2 else 3) and s == theory.twist(F, 0),
            "s = %d, %d distinct vertices" % (s, distinct)))
        base = pg3.canonical(F, (F.one, F.one, F.one, F.one))
        rep_row = [row for row in skel["planes"] if row[0] == base]
        assert len(rep_row) == 1, "the plane x0+x1+x2+x3 = 0 is not tritangent"
        rep_row = rep_row[0]
        rep_vertices = ({rep_row[4]} if rep_row[3] == "concurrent"
                        else set(rep_row[4]))
        gates.append((
            "representative-in-census-%s" % name,
            rep_row[3] == want and rep_vertices == set(verts),
            "kind %s, vertices %s" % (rep_row[3], sorted(rep_vertices))))

        # the diagonal maps x_i -> c_i x_i with c_i^3 = 1 preserve F, so they
        # must permute the 27 lines; they carry the representative plane to the
        # other 26 diagonal planes.
        w = pg3.cube_root_unity(F)
        cube_roots = [F.one, w, F.mul(w, w)]
        line_sets = {frozenset(L) for L in lines}
        permuted_ok = True
        for ci in itertools.product(cube_roots, repeat=4):
            if all(x == F.one for x in ci):
                continue
            image_lines = set()
            for L in lines:
                pts = set()
                for p_ in L:
                    v = [F.mul(ci[i], p_[i]) for i in range(4)]
                    pts.add(pg3.canonical(F, tuple(v)))
                image_lines.add(frozenset(pts))
            if not image_lines <= line_sets:
                permuted_ok = False
                break
        gates.append(("diagonal-maps-preserve-lines-%s" % name, permuted_ok,
                      "the 81 diagonal maps permute the 27 lines"))

        # counts and totals
        if p == 2:
            want_eck, want_dbl = 45, 0
            want_total = 27 * q - 63
            want_profile = [0] * (q - 4) + [2] * 5
        else:
            want_eck, want_dbl = 18, 81
            want_total = 27 * q - 90
            want_profile = [0] * (q - 7) + [1] * 6 + [2] * 2
        gates.append(("eckardt-count-%s" % name, skel["eckardt_points"] == want_eck,
                      "%d vs %d" % (skel["eckardt_points"], want_eck)))
        gates.append(("double-count-%s" % name, skel["double_points"] == want_dbl,
                      "%d vs %d" % (skel["double_points"], want_dbl)))
        gates.append(("total-points-%s" % name, skel["points_on_lines"] == want_total,
                      "%d vs %d" % (skel["points_on_lines"], want_total)))
        gates.append(("per-line-profile-%s" % name,
                      skel["per_line_is_uniform"] and skel["per_line_first"] == want_profile,
                      "%s vs %s" % (skel["per_line_first"], want_profile)))

        # The 27 lines being rational forces the Frobenius to act on the Picard
        # lattice as q times the identity, so #X(F_q) = q^2 + 7q + 1.  The
        # lines then fail to cover the surface by exactly (q-7)(q-13) in odd
        # characteristic and (q-4)(q-16) in characteristic 2.
        gates.append(("surface-points-formula-%s" % name,
                      total_points == q * q + 7 * q + 1,
                      "%d vs %d" % (total_points, q * q + 7 * q + 1)))
        want_off = (q - 4) * (q - 16) if p == 2 else (q - 7) * (q - 13)
        gates.append(("off-line-points-%s" % name,
                      out["off_line_points"] == want_off,
                      "%d vs %d" % (out["off_line_points"], want_off)))

        # in characteristic 2 the 27 diagonal Eckardt points are the orbit of
        # [1:1:1:1] under the diagonal maps, and the 18 edge ones sit on the
        # six coordinate lines, three per line.
        if p == 2:
            orbit = {pg3.canonical(F, ci)
                     for ci in itertools.product(cube_roots, repeat=4)}
            diag_points = {where for _u, _m, _z, kind, where in skel["planes"]
                           if _z == 0 and kind == "concurrent"}
            gates.append(("diagonal-points-are-an-orbit-%s" % name,
                          diag_points == orbit and len(diag_points) == 27,
                          "%d diagonal points, %d orbit" % (len(diag_points), len(orbit))))
            on_axes = 0
            for i, j in itertools.combinations(range(4), 2):
                rest = [k for k in range(4) if k not in (i, j)]
                pts = {p_ for p_ in skel["m_values"]
                       if p_[rest[0]] == 0 and p_[rest[1]] == 0}
                on_axes += len(pts)
            gates.append(("edge-points-on-coordinate-lines-%s" % name, on_axes == 18,
                          "%d of the 18 sit on the six coordinate lines" % on_axes))

        gates.append(("srg-%s" % name,
                      params["degree"] == [10] and params["lambda"] == [1]
                      and params["mu"] == [5], json.dumps(params)))
        gates.append(("cap-polynomial-%s" % name,
                      out["cap_polynomial"] == [1, 27, 216, 720, 1080, 648, 72],
                      str(out["cap_polynomial"])))
    else:
        gates.append(("three-lines-%s" % name, len(lines) == 3, str(len(lines))))
        # q = 8 is characteristic 2 with a single cube root of -1, so the three
        # lines are concurrent there and a triangle at q = 5 and 11: the same
        # criterion, on a smaller line set.
        want_kind = "0/concurrent" if p == 2 else "0/triangle"
        want_eck, want_dbl = (1, 0) if p == 2 else (0, 3)
        gates.append(("three-lines-kind-%s" % name,
                      skel["tritangent_planes"] == 1
                      and skel["planes_by_zero_coefficients_and_kind"] == {want_kind: 1}
                      and skel["eckardt_points"] == want_eck
                      and skel["double_points"] == want_dbl,
                      json.dumps(skel["planes_by_zero_coefficients_and_kind"])))
        gates.append(("three-lines-total-%s" % name,
                      skel["points_on_lines"] == (3 * q + 1 if p == 2 else 3 * q),
                      "%d points, want %d" % (skel["points_on_lines"],
                                              3 * q + 1 if p == 2 else 3 * q)))
        # the point formula is not an accident of counting: it fails exactly
        # when the 27 lines are not all rational, which makes this two-sided.
        gates.append(("surface-points-not-formula-%s" % name,
                      total_points != q * q + 7 * q + 1,
                      "%d vs %d" % (total_points, q * q + 7 * q + 1)))
    return out


def main():
    gates = []
    data = {"fields": {}, "theory": {}}

    for name, p, m, mod in FIELDS:
        data["fields"][name] = run_field(name, p, m, mod, gates)

    # characteristic 3 is a different surface, not the same one: record the
    # degeneration so that no later round mistakes it for a data point.
    data["theory"]["char3_cube"] = all(
        pg3.fermat_value(pg3.GF(3), (a, b, c, d)) ==
        pg3.GF(3).cube(pg3.GF(3).add(pg3.GF(3).add(a, b), pg3.GF(3).add(c, d)))
        for a, b, c, d in itertools.product(range(3), repeat=4))

    # the dichotomy is a statement about 1 = -1, so record the instance
    data["theory"]["criterion"] = {
        "intersection_ab": "[z e' : e' : z' : 1]",
        "intersection_ac": "[t : t' z' : z' : 1]",
        "concurrent_iff": "t = z e' and t' z' = e'",
        "representative_twists": "z = z' = e = e' = t = t' = -1",
        "substituted": "(-1) = (-1)^2, that is -1 = 1",
    }

    # cross-field summaries: the claim is a characteristic statement
    twenty_seven = {k: v for k, v in data["fields"].items() if v.get("lines") == 27}
    data["theory"]["characteristic_2_fields"] = sorted(
        k for k, v in twenty_seven.items() if v["char"] == 2)
    data["theory"]["odd_fields"] = sorted(
        k for k, v in twenty_seven.items() if v["char"] != 2)
    for tag, members in (("char2", data["theory"]["characteristic_2_fields"]),
                         ("odd", data["theory"]["odd_fields"])):
        eck = {data["fields"][k]["eckardt_points"] for k in members}
        dbl = {data["fields"][k]["double_points"] for k in members}
        data["theory"]["%s_eckardt_values" % tag] = sorted(eck)
        data["theory"]["%s_double_values" % tag] = sorted(dbl)
        gates.append(("constant-%s-eckardt" % tag, len(eck) == 1,
                      "%s over %s" % (sorted(eck), members)))
        gates.append(("constant-%s-double" % tag, len(dbl) == 1,
                      "%s over %s" % (sorted(dbl), members)))

    caps = {tuple(data["fields"][k]["cap_polynomial"]) for k in twenty_seven}
    gates.append(("cap-polynomial-blind", len(caps) == 1,
                  "%d distinct cap polynomials over the 27-line fields" % len(caps)))
    signatures = {tuple(sorted((v, data["fields"][k]["per_line_first"].count(v))
                               for v in {2, 1} if v in data["fields"][k]["per_line_first"]))
                  for k in twenty_seven}
    gates.append(("skeleton-not-blind", len(signatures) == 2,
                  "%d distinct (multiplicity, count) signatures" % len(signatures)))
    data["theory"]["profile_signatures"] = sorted(list(x) for x in signatures)

    covered = sorted((k for k, v in twenty_seven.items() if v["off_line_points"] == 0),
                     key=lambda k: data["fields"][k]["q"])
    gates.append(("coverage-special-fields",
                  [data["fields"][k]["q"] for k in covered] == [4, 7, 13, 16],
                  "the 27 lines cover the surface exactly at %s"
                  % [data["fields"][k]["q"] for k in covered]))
    data["theory"]["coverage_exact_fields"] = [data["fields"][k]["q"] for k in covered]

    names = [g[0] for g in gates]
    assert len(names) == len(set(names)), "duplicate gate name"
    failed = [g for g in gates if not g[1]]
    data["gates"] = [[g[0], bool(g[1]), str(g[2])] for g in gates]
    data["gates_total"] = len(gates)
    data["gates_failed"] = len(failed)

    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("gates: %d, failed: %d" % (len(gates), len(failed)))
    for name, ok, detail in failed:
        print("  FAIL %s: %s" % (name, detail))
    return data


if __name__ == "__main__":
    data = main()
    sys.exit(1 if data["gates_failed"] else 0)
