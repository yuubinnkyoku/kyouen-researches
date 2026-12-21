"""Round 132: the zeta function of a smooth cubic surface as a Frobenius class.

Run:  python run.py       (writes output/model.json)

What this computes
------------------
For a smooth cubic surface X over F_q (p != 3) with 27-line isometry U on the
Neron-Severi lattice NS = Z^7,

    #X(F_{q^n}) = 1 + q^{2n} + q^n * tr(U^n | NS)

(K2537).  The trace is the first moment; the whole sequence is the class of U.
This script computes the characteristic polynomial of U exactly for the genuine
conjugacy classes of W(E6), and asks what arithmetic sees:

  * all 25 classes have DISTINCT characteristic polynomials, so the zeta function
    determines the class and no two classes are isospectral;
  * the point count t = tr(U) separates the 25 classes only into 9 groups;
  * t_1..t_7 determine chi by Newton's identities, so seven extension counts
    determine the class.

and on the geometric side: an explicit pair of smooth cubics over F_5 with equal
#X(F_5) and different #X(F_25).
"""

import json
import os
import sys

import gf
import zeta

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(HERE, os.pardir, "w3q-e6-trace-set-20261217", "output", "model.json")
OUT = os.path.join(HERE, "output")

TRACE_SET = [-2, -1, 0, 1, 2, 3, 4, 5, 7]

FERMAT = gf.diagonal([1, 1, 1, 1])
# The witness pair over F_5: X is the Fermat, Y adds the cross term x^2 y.
WITNESS_Y = dict(FERMAT)
WITNESS_Y[(2, 1, 0, 0)] = 1


def main():
    gates = []

    def gate(name, ok, detail=None):
        gates.append({"gate": name, "ok": bool(ok), "detail": detail})
        return ok

    # ------------------------------------------------------------------
    # Lattice
    # ------------------------------------------------------------------
    ls = zeta.lines()
    h = zeta.h_class()
    gate("LATTICE/h_self_intersection_3", zeta.dot(h, h) == 3, {"h.h": zeta.dot(h, h)})

    meet = [[zeta.dot(a, b) for b in ls] for a in ls]
    degs = sorted({sum(1 for j in range(27) if j != i and meet[i][j] == 1) for i in range(27)})
    lam, mu = set(), set()
    for i in range(27):
        for j in range(27):
            if i == j:
                continue
            common = sum(
                1
                for x in range(27)
                if x != i and x != j and meet[i][x] == 1 and meet[j][x] == 1
            )
            (lam if meet[i][j] == 1 else mu).add(common)
    gate(
        "LATTICE/lines_27_srg_27_10_1_5",
        len(ls) == 27
        and degs == [10]
        and sorted(lam) == [1]
        and sorted(mu) == [5]
        and all(meet[i][i] == -1 for i in range(27)),
        {"degrees": degs, "lambda": sorted(lam), "mu": sorted(mu)},
    )

    rs = zeta.roots()
    gate(
        "LATTICE/h_perp_has_72_roots",
        len(rs) == 72 and all(zeta.dot(a, h) == 0 and zeta.dot(a, a) == -2 for a in rs),
        {"count": len(rs)},
    )

    # ------------------------------------------------------------------
    # Group
    # ------------------------------------------------------------------
    gens = zeta.generators()
    G = zeta.enumerate_group(gens)
    gate("GROUP/order_51840", len(G) == 51840, {"order": len(G)})

    bad = 0
    rset = set(rs)
    for alpha in rs:
        p = zeta.perm_of_map(lambda v, a=alpha: zeta.reflect(a, v), ls)
        if p is None:
            bad += 1
            continue
        if not all(zeta.reflect(alpha, r) in rset for r in rs):
            bad += 1
    gate("GROUP/all_72_reflections_permute_lines_and_roots", bad == 0, {"failures": bad})

    # ------------------------------------------------------------------
    # Conjugacy classes and the isometry
    # ------------------------------------------------------------------
    classes, elements, _ = zeta.conjugacy_classes(gens)
    gate(
        "CLASS/genuine_classes_25_covering_group",
        len(classes) == 25 and sum(len(c) for c in classes) == 51840,
        {"count": len(classes), "total": sum(len(c) for c in classes)},
    )

    rows = []
    for comp in classes:
        p = elements[comp[0]]
        U = zeta.isometry_matrix(p)
        cs = zeta.char_poly(U)
        order = zeta.perm_order(p)
        rows.append(
            {
                "size": len(comp),
                "order": order,
                "cycle_type": list(zeta.cycle_type(p)),
                "trace": zeta.trace_int(U),
                "char_poly": cs,
                "fixed_lines": sum(1 for i in range(27) if p[i] == i),
                "det": zeta.bareiss_det(U),
                "cayley_hamilton": zeta.char_poly_holds(U, cs),
                "matrix_order": zeta.matrix_order(U, 64),
                "h_fixed": zeta.mat_vec(U, list(h)) == list(h),
                "eigenvalues_are_order_th_roots": zeta.char_poly_supported_on_order_th_roots(cs, order),
                "power_sums": zeta.power_sums(U, 12),
                "newton_recovered": zeta.char_poly_from_power_sums(zeta.power_sums(U, 7), 7),
                "q_poly": zeta.zeta_numerator(cs),
                "matrix": U,
            }
        )

    gate(
        "ISO/matrix_order_equals_permutation_order",
        all(r["matrix_order"] == r["order"] for r in rows),
        {"failures": [r for r in rows if r["matrix_order"] != r["order"]][:3],
         "orders": sorted({r["order"] for r in rows})},
    )
    gate(
        "ISO/cayley_hamilton_on_ns",
        all(r["cayley_hamilton"] for r in rows),
        {"failed": sum(0 if r["cayley_hamilton"] else 1 for r in rows)},
    )
    gate(
        "ISO/h_is_eigenvector_with_eigenvalue_1",
        all(r["h_fixed"] for r in rows),
        {"failed": sum(0 if r["h_fixed"] else 1 for r in rows),
         "note": "so chi(1) = 0 for every class"},
    )
    gate(
        "ISO/eigenvalues_are_ord_th_roots_of_unity",
        all(r["eigenvalues_are_order_th_roots"] for r in rows),
        {"failed": sum(0 if r["eigenvalues_are_order_th_roots"] else 1 for r in rows),
         "note": "chi divides (x^ord - 1)^7; both 'chi | x^ord - 1' and "
                 "'x^ord = x mod chi' are false here for degree and multiplicity "
                 "reasons, and both were measured wrong before this gate was right"},
    )

    # ------------------------------------------------------------------
    # Cross-check against round 131 (independent code path)
    # ------------------------------------------------------------------
    reference = None
    if os.path.exists(R131):
        with open(R131) as fh:
            reference = json.load(fh)

    if reference is not None:
        mine = sorted((r["order"], tuple(r["cycle_type"]), r["trace"], r["size"]) for r in rows)
        theirs = sorted(
            (c["order"], tuple(c["cycle_type"]), c["trace"], c["size"]) for c in reference["classes"]
        )
        gate(
            "CHECK/classes_match_round131",
            mine == theirs,
            {"classes": len(mine), "differing": [a for a in mine if a not in theirs][:3]},
        )
        mult = {}
        for r in rows:
            mult[str(r["trace"])] = mult.get(str(r["trace"]), 0) + r["size"]
        gate(
            "CHECK/trace_multiset_matches_round131",
            mult == reference["trace_multiplicities"],
            {"mine": mult, "theirs": reference["trace_multiplicities"]},
        )
        gate(
            "CHECK/trace_set_is_the_nine_values",
            sorted(mult) == sorted(str(x) for x in TRACE_SET)
            and reference["trace_set"] == TRACE_SET,
            {"trace_set": TRACE_SET},
        )
    else:
        gate("CHECK/classes_match_round131", False, {"reason": "round 131 model.json not found"})

    # ------------------------------------------------------------------
    # Characteristic polynomials: does arithmetic see the class?
    # ------------------------------------------------------------------
    polys = [tuple(r["char_poly"]) for r in rows]
    gate(
        "CHARPOLY/distinct_25_no_isospectral_pair",
        len(set(polys)) == 25,
        {"distinct": len(set(polys)), "classes": len(polys),
         "note": "the zeta function is a bijective function of the conjugacy class"},
    )

    ambiguity = {}
    for r in rows:
        ambiguity.setdefault(r["trace"], set()).add(tuple(r["char_poly"]))
    ambiguity_table = {str(k): len(v) for k, v in sorted(ambiguity.items())}
    gate(
        "CHARPOLY/trace_alone_leaves_ambiguity",
        sum(ambiguity_table.values()) == 25
        and [k for k, v in ambiguity_table.items() if v == 1] == ["-2", "4", "5", "7"],
        {"table": ambiguity_table,
         "note": "t determines the class only for t in {-2,4,5,7}"},
    )

    gate(
        "NEWTON/power_sums_recover_char_poly",
        all(tuple(r["newton_recovered"]) == tuple(r["char_poly"]) for r in rows),
        {"failed": sum(0 if tuple(r["newton_recovered"]) == tuple(r["char_poly"]) else 1 for r in rows),
         "note": "counts over F_q..F_{q^7} determine chi"},
    )

    orders = sorted({r["order"] for r in rows})
    gate(
        "ORDER/max_order_is_12",
        max(orders) == 12,
        {"orders": orders,
         "note": "ord(U) <= 12 for every element, so a count sequence has period at "
                 "most 12; the exponent of the group is lcm(orders) = 360, which is "
                 "not the bound that matters here"},
    )

    seqs = [tuple(r["power_sums"]) for r in rows]
    gate(
        "SEQUENCE/25_distinct_trace_sequences",
        len(set(seqs)) == 25,
        {"distinct": len(set(seqs))},
    )

    minimal_period = zeta.minimal_period

    gate(
        "SEQUENCE/minimal_period_equals_order",
        all(minimal_period(r["power_sums"]) == r["order"] for r in rows),
        {"failures": [
            {"order": r["order"], "period": minimal_period(r["power_sums"])}
            for r in rows
            if minimal_period(r["power_sums"]) != r["order"]
        ][:3]},
    )

    gate(
        "ZETA/det_one_minus_xU_equals_q_poly",
        all(
            tuple(zeta.det_one_minus_x_times(r["matrix"])) == tuple(r["q_poly"])
            for r in rows
        ),
        {"failed": sum(
            0 if tuple(zeta.det_one_minus_x_times(r["matrix"])) == tuple(r["q_poly"]) else 1
            for r in rows
        ),
         "note": "independent cofactor expansion versus Faddeev-LeVerrier; "
                 "Q(z) = det(I - zU) = P_2 with z = qT"},
    )
    gate(
        "ZETA/chi_is_reciprocal_for_det",
        all(zeta.chi_is_reciprocal(r["char_poly"], r["det"]) for r in rows),
        {"failed": sum(0 if zeta.chi_is_reciprocal(r["char_poly"], r["det"]) else 1 for r in rows),
         "note": "x^7 chi(1/x) = -det(U) chi(x): Poincare duality, the eigenvalue "
                 "multiset is stable under lambda -> 1/lambda"},
    )
    gate(
        "ZETA/25_distinct_q_polynomials",
        len({tuple(r["q_poly"]) for r in rows}) == 25,
        {"distinct": len({tuple(r["q_poly"]) for r in rows})},
    )

    # ------------------------------------------------------------------
    # Geometry: the Fermat's count sequence over consecutive extensions
    # ------------------------------------------------------------------
    def trace_of(n, q):
        return (n - 1 - q * q) // q

    fermat_rows = []
    for q in (2, 4, 8, 16):
        F = gf.GF(q)
        n = gf.count_points(F, FERMAT)
        fermat_rows.append({"q": q, "points": n, "t": trace_of(n, q)})
    gate(
        "GEOM/fermat_over_F2_gives_period_2",
        [r["t"] for r in fermat_rows] == [1, 7, 1, 7],
        {"rows": fermat_rows,
         "note": "same surface over F_2, F_4, F_8, F_16; U is an involution"},
    )

    law_rows = []
    for q, maxn in ((2, 4), (4, 3), (5, 2), (7, 1)):
        for n in range(1, maxn + 1):
            qn = q**n
            if qn > 64:
                continue
            F = gf.GF(qn)
            pts = gf.count_points(F, FERMAT)
            law_rows.append(
                {
                    "base_q": q,
                    "n": n,
                    "field": qn,
                    "points": pts,
                    "t": trace_of(pts, qn),
                    "predicted": 7 if (qn - 1) % 3 == 0 else 1,
                }
            )
    gate(
        "GEOM/fermat_law_t_is_7_iff_3_divides_q_to_n_minus_1",
        all(r["t"] == r["predicted"] for r in law_rows),
        {"rows": law_rows},
    )

    # ------------------------------------------------------------------
    # Geometry: the diagonal family over F_5 cannot witness
    # ------------------------------------------------------------------
    F5 = gf.GF(5)
    F25 = gf.GF(25)
    cubes25 = {F25.cube_t[x] for x in range(1, 25)}
    diagonal_rows = []
    for a in ((1, 1, 1, 1), (1, 1, 1, 2), (1, 1, 2, 3), (1, 2, 3, 4)):
        p = gf.diagonal(list(a))
        n1 = gf.count_points(F5, p)
        n2 = gf.count_points(F25, p)
        diagonal_rows.append(
            {"coeffs": list(a), "points_F5": n1, "t1": trace_of(n1, 5),
             "points_F25": n2, "t2": trace_of(n2, 25)}
        )
    gate(
        "GEOM/diagonal_cubics_over_F5_all_have_t2_7",
        all(r["t1"] == 1 and r["t2"] == 7 for r in diagonal_rows),
        {"rows": diagonal_rows,
         "reason": "every element of F_5* is a cube in F_25, so every diagonal cubic "
                   "with F_5 coefficients is F_25-isomorphic to the Fermat"},
    )
    gate(
        "GEOM/F5_star_inside_cubes_of_F25",
        {1, 2, 3, 4} <= cubes25,
        {"cubes_of_F25_nonzero": sorted(cubes25), "size": len(cubes25)},
    )

    # ------------------------------------------------------------------
    # Geometry: the witness pair over F_5
    # ------------------------------------------------------------------
    witness_rows = []
    for name, poly in (("X_fermat", FERMAT), ("Y_cross_term", WITNESS_Y)):
        entry = {"surface": name}
        for q in (5, 25):
            F = gf.GF(q)
            pts = gf.count_points(F, poly)
            entry["points_F%d" % q] = pts
            entry["t_F%d" % q] = trace_of(pts, q)
        entry["singular_F5"] = gf.singular_over(F5, poly)
        entry["singular_F25"] = gf.singular_over(F25, poly)
        entry["lines_F5"] = gf.count_lines(F5, poly)
        witness_rows.append(entry)

    gate(
        "GEOM/witness_equal_F5_different_F25",
        witness_rows[0]["points_F5"] == witness_rows[1]["points_F5"] == 31
        and witness_rows[0]["points_F25"] == 801
        and witness_rows[1]["points_F25"] == 651,
        {"rows": witness_rows,
         "note": "the F_q point count does not determine the arithmetic"},
    )
    gate(
        "GEOM/witness_both_smooth_over_F5_and_F25",
        all(r["singular_F5"] is None and r["singular_F25"] is None for r in witness_rows),
        {"note": "a singular locus of a cubic surface is a linear space, and a "
                 "Galois-stable linear space is defined over the base field"},
    )
    gate(
        "GEOM/rational_lines_match_class_cycle_types",
        witness_rows[0]["lines_F5"] == 3 and witness_rows[1]["lines_F5"] == 0,
        {"rows": [(r["surface"], r["lines_F5"]) for r in witness_rows],
         "note": "X is the involution 2^12 1^3 (3 fixed lines); Y is order 6 with "
                 "cycle type 6 6 6 6 3, which has no fixed point"},
    )
    gate(
        "GEOM/all_observed_t_in_the_nine_value_set",
        all(r["t_F5"] in TRACE_SET and r["t_F25"] in TRACE_SET for r in witness_rows),
        {"note": "a t outside the set would be a counting bug, not a discovery"},
    )

    # ------------------------------------------------------------------
    # Family census over F_5 (the diagonal dead end, for the record)
    # ------------------------------------------------------------------
    diagonal_all = []
    seen = set()
    for a in ((1, 1, 1, 1), (1, 1, 1, 2), (1, 1, 1, 3), (1, 1, 1, 4),
              (1, 1, 2, 2), (1, 2, 3, 4), (1, 1, 2, 4), (1, 2, 2, 3)):
        if a in seen:
            continue
        seen.add(a)
        p = gf.diagonal(list(a))
        n1 = gf.count_points(F5, p)
        n2 = gf.count_points(F25, p)
        diagonal_all.append((trace_of(n1, 5), trace_of(n2, 25)))
    gate(
        "GEOM/diagonal_family_census_is_one_type",
        len(set(diagonal_all)) == 1 and diagonal_all[0] == (1, 7),
        {"pairs": sorted(set(diagonal_all))},
    )

    # ------------------------------------------------------------------
    # Artifact
    # ------------------------------------------------------------------
    model = {
        "setting": {
            "what": "characteristic polynomial of the 27-line isometry on NS, and the "
                    "zeta function of a smooth cubic surface over a finite field",
            "lattice": "NS = Z^7, form diag(1,-1,-1,-1,-1,-1,-1), h = 3H - sum e_i",
            "trace_law": "#X(F_{q^n}) = 1 + q^{2n} + q^n tr(U^n | NS)  (K2537)",
            "zeta_law": "Z(X,T) = 1 / ((1-T)(1-q^2 T) Q(qT)),  Q(z) = -z^7 chi_U(1/z)",
            "excluded": "characteristic 3 (the Fermat cubic degenerates to a triple plane)",
        },
        "classes": [
            {
                "size": r["size"],
                "order": r["order"],
                "cycle_type": r["cycle_type"],
                "trace": r["trace"],
                "fixed_lines": r["fixed_lines"],
                "char_poly": r["char_poly"],
                "det": r["det"],
                "q_poly": r["q_poly"],
                "trace_sequence": r["power_sums"],
                "minimal_period": minimal_period(r["power_sums"]),
            }
            for r in sorted(rows, key=lambda r: (-r["size"], r["order"]))
        ],
        "ambiguity_table": ambiguity_table,
        "order_distribution": {
            str(o): sum(r["size"] for r in rows if r["order"] == o) for o in orders
        },
        "distinct_char_polys": len({tuple(r["char_poly"]) for r in rows}),
        "trace_multiplicities": {
            str(r["trace"]): sum(s["size"] for s in rows if s["trace"] == r["trace"])
            for r in rows
        },
        "fermat_sequence": fermat_rows,
        "fermat_law": law_rows,
        "diagonal_family": diagonal_rows,
        "witness": witness_rows,
        "gates": gates,
        "gates_total": len(gates),
        "gates_failed": sum(0 if g["ok"] else 1 for g in gates),
    }

    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    with open(os.path.join(OUT, "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(model, fh, indent=1, sort_keys=True)
        fh.write("\n")

    for g in gates:
        if not g["ok"]:
            print("FAIL %s  %s" % (g["gate"], g["detail"]), flush=True)
    print("gates %d failed %d" % (model["gates_total"], model["gates_failed"]), flush=True)
    return 0 if model["gates_failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
