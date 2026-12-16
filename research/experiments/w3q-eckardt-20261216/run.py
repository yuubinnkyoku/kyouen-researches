"""Round 125: the Eckardt census of the 27 lines, and what forces it.

The 27 lines of a smooth cubic surface over F_q, when all of them are
F_q-rational, form a configuration whose intersection points are the
F_q-rational points of the surface.  At a point where k of the lines meet,
the meeting graph sees C(k,2) edges and one triangle per triple.  The
classical object is the Eckardt point: a point where three of the 27 lines
meet, equivalently a point whose tangent plane cuts out three lines.

Three things are decided here.

1.  A point carries at most three of the lines, because every line through a
    point lies in the tangent plane there and a plane cubic contains at most
    three lines.  So m_P, the number of *other* lines through P, is at most 2.

2.  Each line meets exactly 10 others, and those meetings sit on the q+1
    rational points of the line: sum over P on L of m_P = 10 with m_P <= 2.
    For q = 2 and q = 3 that is 2(q+1) < 10, so no smooth cubic surface over
    those fields has all 27 lines rational.  For q = 4 the bound is tight and
    every point of every line must carry three lines: the Eckardt points are
    then the whole surface, forced, and the 45 tritangent planes and the 45
    Eckardt points are the same 45 triples.

3.  At q = 7 and q = 13 there is no forcing, and the census is 18 Eckardt
    points and 81 double points in both fields - the classical 18 of the
    Fermat cubic - with the 18 concurrent triples properly inside the 45
    tritangent planes.  The meeting graph is srg(27,10,1,5) in every field,
    so the cap polynomial cannot see any of this.
"""

import hashlib
import json
import os
import sys
import time

import caps
import census
import pg3
import polarity

# name, p, m, modulus (None for a prime field)
FIELDS = [
    ("GF(2)", 2, 1, None),
    ("GF(3)", 3, 1, None),
    ("GF(4)", 2, 2, [1, 1, 1]),
    ("GF(5)", 5, 1, None),
    ("GF(7)", 7, 1, None),
    ("GF(8)", 2, 3, [1, 1, 0, 1]),
    ("GF(9)", 3, 2, [1, 0, 1]),
    ("GF(13)", 13, 1, None),
    ("GF(16)", 2, 4, [1, 1, 0, 0, 1]),
]

EXPECTED_SPECTRUM = [1, 27, 216, 720, 1080, 648, 72]


def build(name, p, m, mod):
    F = pg3.GF(p, m, mod)
    pts = pg3.points(F)
    # enumerating every line of PG(3,q) costs 6 q^4 lines; past q = 9 only the
    # formula is used, and the formula is gated against the enumeration below
    all_lines = pg3.lines(F) if F.q <= 9 else None
    # the full line enumeration is the honest way, but it is 6 q^4 lines; for
    # the large fields the surface-point spanning is used instead and the two
    # are checked against each other at q = 4 and q = 7
    if all_lines is not None:
        on = pg3.fermat_lines(F, all_lines)
    else:
        on = pg3.fermat_lines_closed_form(F)
    return F, pts, all_lines, on


def surface_census(F, pts, all_lines, on):
    c = census.census(on)
    planes = census.line_planes(F, on, pts)
    plane_triples = {tuple(sorted(v)) for v in planes.values() if len(v) == 3}
    surface = [p for p in pts if pg3.fermat_value(F, p) == 0]
    on_line = set()
    for L in on:
        on_line |= set(L)
    single = [p for p in surface if p in on_line
              and sum(1 for L in on if p in L) == 1]
    payload = {
        "q": F.q,
        "characteristic": F.p,
        "points": len(pts),
        "lines": len(all_lines) if all_lines is not None else (F.q * F.q + 1) * (F.q * F.q + F.q + 1),
        "lines_enumerated": all_lines is not None,
        "lines_on_surface": len(on),
        "smooth_as_fermat": pg3.fermat_smooth(F),
        "surface_points": len(surface),
        "surface_points_formula": F.q ** 2 + 7 * F.q + 1,
        "surface_points_on_a_line": len(on_line),
        "surface_points_off_lines": len(surface) - len(on_line),
        "single_line_points": len(single),
        "planes_with_two_lines": len(planes),
        "plane_sizes": sorted({len(v) for v in planes.values()}) if planes else [],
        "plane_triples": len(plane_triples),
        "star_planes": sum(1 for v in planes.values()
                           if len(v) == 3 and len(on[v[0]] & on[v[1]] & on[v[2]]) == 1),
    }
    adj = _adjacency(on) if len(on) == 27 else None
    if len(on) == 27:
        payload.update({
            "edges": c["edges"],
            "degree_histogram": {str(k): v for k, v in sorted(c["degree_histogram"].items())},
            "m_histogram": {str(k): v for k, v in sorted(c["m_histogram"].items())},
            "edge_identity": sum((m + 1) * m // 2 for m in c["m_values"].values()),
            "incidences": c["incidences"],
            "triple_points": c["triple_points"],
            "quadruple_points": c["quadruple_points"],
            "double_points": c["m_histogram"].get(1, 0),
            "d_plus_3t": c["m_histogram"].get(1, 0) + 3 * c["triple_points"],
            "per_line_profiles": sorted(set(tuple(x) for x in c["per_line"])),
            "every_line_meets_ten": set(sum(x) for x in c["per_line"]) == {10},
            "max_m": max(c["m_values"].values()) if c["m_values"] else 0,
            "triangles": len(c["triangles"]),
            "concurrent_triples": len(c["concurrent_triples"]),
            "lambda_histogram": {str(k): v for k, v in sorted(c["lambda_histogram"].items())},
            "planes_equal_points": plane_triples == c["concurrent_triples"],
            "points_inside_planes": c["concurrent_triples"] <= plane_triples,
            "spectrum": caps.cap_spectrum(len(on), adj),
            "triangle_planes": len(plane_triples) - payload["star_planes"],
        })
        star_pairs = []
        for u, members in planes.items():
            if len(members) == 3:
                common = on[members[0]] & on[members[1]] & on[members[2]]
                if len(common) == 1:
                    star_pairs.append((u, next(iter(common))))
        payload["star_pairs"] = len(star_pairs)
        payload["correlation_dimension"] = len(polarity.correlations(F, star_pairs))
    return payload, c, adj, plane_triples


def _adjacency(lines_on):
    n = len(lines_on)
    return [[bool(lines_on[a] & lines_on[b]) for b in range(n)] for a in range(n)]


def run():
    t0 = time.time()
    data = {"fields": {}, "gate_count": 0}
    gates = []

    def gate(name, ok, detail=""):
        gates.append({"name": name, "ok": bool(ok), "detail": str(detail)})

    graphs = {}
    for name, p, m, mod in FIELDS:
        F, pts, all_lines, on = build(name, p, m, mod)
        payload, c, adj, plane_triples = surface_census(F, pts, all_lines, on)
        if len(on) == 27:
            graphs[name] = adj
        data["fields"][name] = payload

    # ---- the field layer -------------------------------------------------
    F4 = pg3.GF(2, 2, [1, 1, 1])
    gate("GF4-two-times-two-is-three", F4.mul(2, 2) == 3, F4.mul(2, 2))
    gate("GF4-frobenius-fixes-everything",
         all(F4.mul(F4.mul(x, x), F4.mul(x, x)) == x for x in range(4)))
    gate("GF4-inverses", all(F4.mul(x, F4.inv(x)) == 1 for x in range(1, 4)))
    F16 = pg3.GF(2, 4, [1, 1, 0, 0, 1])
    gate("GF16-inverses", all(F16.mul(x, F16.inv(x)) == 1 for x in range(1, 16)))

    # ---- the geometry layer ---------------------------------------------
    for name, payload in data["fields"].items():
        q = payload["q"]
        gate("points-of-PG3-" + name, payload["points"] == (q ** 4 - 1) // (q - 1), payload["points"])
        gate("lines-of-PG3-" + name,
             payload["lines"] == (q * q + 1) * (q * q + q + 1), payload["lines"])
    gate("each-line-has-q+1-points", _line_sizes_ok())
    gate("fermat-smooth-outside-characteristic-3",
         all(v["smooth_as_fermat"] for k, v in data["fields"].items() if v["characteristic"] != 3)
         and not pg3.fermat_smooth(pg3.GF(3)))
    gate("in-characteristic-3-the-fermat-cubic-is-a-triple-plane",
         data["fields"]["GF(3)"]["lines_on_surface"] == 13
         and data["fields"]["GF(9)"]["lines_on_surface"] == 91,
         (data["fields"]["GF(3)"]["lines_on_surface"], data["fields"]["GF(9)"]["lines_on_surface"]))

    # ---- the two line enumerations agree --------------------------------
    for name, p, m, mod in [("GF(4)", 2, 2, [1, 1, 1]), ("GF(7)", 7, 1, None)]:
        F = pg3.GF(p, m, mod)
        pts = pg3.points(F)
        full = {frozenset(x) for x in pg3.fermat_lines(F, pg3.lines(F))}
        closed = {frozenset(x) for x in pg3.fermat_lines_closed_form(F)}
        gate("closed-form-matches-the-exhaustive-enumeration-" + name,
             full == closed, (len(full), len(closed)))
    # three routes agree at q = 4, where spanning the surface points is cheap
    F = pg3.GF(2, 2, [1, 1, 1])
    pts = pg3.points(F)
    three = [ {frozenset(x) for x in pg3.fermat_lines(F, pg3.lines(F))},
              {frozenset(x) for x in pg3.fermat_lines_via_surface_points(F, pts)},
              {frozenset(x) for x in pg3.fermat_lines_closed_form(F)} ]
    gate("three-line-enumerations-agree-at-q-4", len({frozenset(s) for s in three}) == 1,
         [len(s) for s in three])

    # ---- the 27 lines ----------------------------------------------------
    for name in ["GF(4)", "GF(7)", "GF(13)", "GF(16)"]:
        gate("27-lines-on-fermat-" + name, data["fields"][name]["lines_on_surface"] == 27,
             data["fields"][name]["lines_on_surface"])
    for name in ["GF(5)", "GF(8)"]:
        gate("three-lines-without-cube-roots-" + name,
             data["fields"][name]["lines_on_surface"] == 3,
             data["fields"][name]["lines_on_surface"])
    gate("char-3-lines-are-all-lines-of-the-plane",
         data["fields"]["GF(9)"]["lines_on_surface"] == (9 ** 3 - 1) // 8,
         data["fields"]["GF(9)"]["lines_on_surface"])

    # ---- the point count of the surface ties this to the blow-up model ---
    for name, payload in data["fields"].items():
        if payload["lines_on_surface"] == 27:
            gate("surface-points-q2-plus-7q-plus-1-" + name,
                 payload["surface_points"] == payload["surface_points_formula"],
                 "%d vs %d" % (payload["surface_points"], payload["surface_points_formula"]))

    # ---- the three laws --------------------------------------------------
    for name in ["GF(4)", "GF(7)", "GF(13)", "GF(16)"]:
        f = data["fields"][name]
        gate("every-line-meets-ten-" + name, f["every_line_meets_ten"], f["per_line_profiles"])
        gate("edge-identity-135-" + name, f["edge_identity"] == 135, f["edge_identity"])
        gate("d-plus-3t-is-135-" + name, f["d_plus_3t"] == 135, f["d_plus_3t"])
        gate("at-most-three-lines-per-point-" + name, f["max_m"] <= 2, f["max_m"])
        gate("lambda-is-one-" + name, set(f["lambda_histogram"]) == {"1"}, f["lambda_histogram"])
        gate("srg-27-10-1-5-" + name, f["edges"] == 135 and f["degree_histogram"] == {"10": 27})
        gate("triangle-count-is-forty-five-" + name, f["triangles"] == 45, f["triangles"])
        gate("cap-spectrum-reproduces-K2520-" + name, f["spectrum"] == EXPECTED_SPECTRUM,
             f["spectrum"])
        gate("incidences-are-27(q+1)-" + name, f["incidences"] == 27 * (f["q"] + 1),
             f["incidences"])

    # ---- the q = 4 rigidity, forced not merely computed -------------------
    f4 = data["fields"]["GF(4)"]
    gate("GF4-all-five-points-of-a-line-are-triple",
         f4["per_line_profiles"] == [(2, 2, 2, 2, 2)], f4["per_line_profiles"])
    gate("GF4-forty-five-eckardt-points", f4["triple_points"] == 45, f4["triple_points"])
    gate("GF4-every-surface-point-is-an-eckardt-point",
         f4["triple_points"] == f4["surface_points"] and f4["surface_points_off_lines"] == 0,
         "%d vs %d" % (f4["triple_points"], f4["surface_points"]))
    gate("GF4-the-45-planes-are-the-45-points", f4["planes_equal_points"])
    gate("GF4-forty-five-plane-triples", f4["plane_triples"] == 45, f4["plane_triples"])

    # ---- the characteristic decides the census ---------------------------
    for name in ["GF(7)", "GF(13)"]:
        f = data["fields"][name]
        gate("eighteen-eckardt-points-" + name, f["triple_points"] == 18, f["triple_points"])
        gate("eighty-one-double-points-" + name, f["double_points"] == 81, f["double_points"])
        gate("two-triple-six-double-per-line-" + name,
             tuple(sorted(x for x in f["per_line_profiles"][0] if x)) == (1, 1, 1, 1, 1, 1, 2, 2),
             f["per_line_profiles"])
        gate("points-sit-inside-planes-" + name, f["points_inside_planes"])
        gate("but-planes-are-not-points-" + name, not f["planes_equal_points"])
        gate("forty-five-planes-" + name, f["plane_triples"] == 45, f["plane_triples"])
        gate("twenty-seven-plane-triangles-" + name, f["triangle_planes"] == 27,
             f["triangle_planes"])

    f16 = data["fields"]["GF(16)"]
    gate("sixteen-forty-five-eckardt-points", f16["triple_points"] == 45, f16["triple_points"])
    gate("sixteen-no-double-points", f16["double_points"] == 0, f16["double_points"])
    gate("sixteen-five-triple-points-per-line",
         tuple(sorted(x for x in f16["per_line_profiles"][0] if x)) == (2,) * 5,
         f16["per_line_profiles"])
    gate("sixteen-the-45-planes-are-the-45-points", f16["planes_equal_points"])
    gate("sixteen-no-plane-triangles", f16["triangle_planes"] == 0, f16["triangle_planes"])
    gate("characteristic-2-gives-45-and-odd-gives-18",
         f4["triple_points"] == 45 and f16["triple_points"] == 45
         and data["fields"]["GF(7)"]["triple_points"] == 18
         and data["fields"]["GF(13)"]["triple_points"] == 18)
    gate("characteristic-2-is-not-a-q-effect",
         f4["q"] != f16["q"] and f4["triple_points"] == f16["triple_points"]
         and data["fields"]["GF(7)"]["q"] != data["fields"]["GF(13)"]["q"]
         and data["fields"]["GF(7)"]["triple_points"] == data["fields"]["GF(13)"]["triple_points"])

    # ---- the pigeonhole needed q >= 4 ------------------------------------
    gate("q-equals-2-cannot-carry-27-lines", data["fields"]["GF(2)"]["lines_on_surface"] < 27,
         data["fields"]["GF(2)"]["lines_on_surface"])
    gate("q-equals-3-cannot-carry-27-lines", data["fields"]["GF(3)"]["lines_on_surface"] < 27,
         data["fields"]["GF(3)"]["lines_on_surface"])
    gate("pigeonhole-bound-fails-for-q-le-3", all(2 * (q + 1) < 10 for q in (2, 3)))
    gate("pigeonhole-bound-tight-only-at-q-4", 2 * (4 + 1) == 10)

    # ---- the correspondence is not a polarity ----------------------------
    for name in ["GF(4)", "GF(7)", "GF(13)", "GF(16)"]:
        f = data["fields"][name]
        gate("no-correlation-carries-planes-to-points-" + name,
             f["correlation_dimension"] == 0, f["correlation_dimension"])
    # A solver that never finds anything would make the negative result above
    # vacuous, so it has to recover a correlation that exists.  This lives in
    # the artifact and not only in the tests for exactly that reason.
    Fc = pg3.GF(7)
    units = [pg3.canonical(Fc, v) for v in
             [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 1)]]
    basis = polarity.correlations(Fc, [(u, u) for u in units])
    gate("correlation-solver-recovers-the-identity",
         any(polarity.determinant(Fc, [list(b[i * 4:(i + 1) * 4]) for i in range(4)]) != 0
             for b in basis), len(basis))

    # ---- the graph is the same board in every field ----------------------
    base = graphs["GF(4)"]
    for name in ["GF(7)", "GF(13)", "GF(16)"]:
        mapping = caps.isomorphic(27, base, graphs[name])
        gate("board-isomorphic-" + name, mapping is not None, mapping)
        data["fields"][name]["isomorphism_to_GF4"] = mapping

    data["gates"] = gates
    data["gate_count"] = len(gates)
    data["gates_failed"] = [g for g in gates if not g["ok"]]
    data["elapsed_seconds"] = round(time.time() - t0, 2)
    blob = json.dumps({k: v for k, v in data.items()
                       if k not in ("elapsed_seconds",)}, sort_keys=True)
    data["digest"] = hashlib.sha256(blob.encode()).hexdigest()
    return data


def _line_sizes_ok():
    for name, p, m, mod in [("GF(4)", 2, 2, [1, 1, 1]), ("GF(7)", 7, 1, None)]:
        F = pg3.GF(p, m, mod)
        for L in pg3.lines(F):
            if len(L) != F.q + 1:
                return False
    return True


def main():
    data = run()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out, exist_ok=True)
    payload = {k: v for k, v in data.items() if k != "elapsed_seconds"}
    with open(os.path.join(out, "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(payload, fh, indent=1, sort_keys=True)
        fh.write("\n")
    with open(os.path.join(out, "timing.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"elapsed_seconds": data["elapsed_seconds"]}, fh, indent=1)
        fh.write("\n")
    print("gates: %d, failed: %d" % (data["gate_count"], len(data["gates_failed"])))
    for g in data["gates_failed"]:
        print("  FAILED", g["name"], g["detail"])
    print("digest:", data["digest"])
    return data


if __name__ == "__main__":
    main()
