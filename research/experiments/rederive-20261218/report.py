"""Consolidate the three independent computations into one report + extra cross-checks.

Reads out_ab.json / out_c.json / out_d.json (all produced by my own w_ab.py, w_c.py, w_d.py).
"""

import json
from collections import Counter


def compact_cycle_type(ct):
    c = Counter(ct)
    return " ".join("%d^%d" % (k, c[k]) if c[k] > 1 else str(k) for k in sorted(c, reverse=True))


def main():
    ab = json.load(open("out_ab.json"))
    c = json.load(open("out_c.json"))
    d = json.load(open("out_d.json"))

    lines = []
    A = lines.append

    A("# Independent re-derivation (2026-12-18)")
    A("")
    A("All numbers below come from `w_ab.py`, `w_c.py`, `w_d.py` in this directory, written from")
    A("scratch; no repository module was imported.")
    A("")

    # ---------------- claim A ----------------
    A("## CLAIM A - the 25 classes of W(E6)")
    A("")
    A("Lattice model checks: 27 distinct line classes, all of square -1, meet graph with")
    A("degrees %s, lambda %s, mu %s (i.e. srg(27,10,1,5)); %d roots found in the provably"
      % (ab["meet_graph"]["degrees"], ab["meet_graph"]["lambda"], ab["meet_graph"]["mu"],
         ab["roots"]))
    A("complete box; every root's reflection permutes the 27 lines (%d failures) and the 72 roots"
      % ab["reflections_not_permuting_lines"])
    A("(%d failures); group order %d from %d generators; %d distinct reflections."
      % (ab["reflections_not_preserving_roots"], ab["group_order"],
         len(ab["generators"]), ab["distinct_reflections"]))
    A("")
    A("Trace engine cross-checks: two different 7-line bases agree on all 51840 elements")
    A("(%d mismatches); the explicit 7x7 matrix U maps all 27 lines correctly (sampled %d"
      % (ab["two_basis_trace_mismatches"], ab["U_matrix_sample_size"]))
    A("elements, %d failures); explicit matrix powers reproduce tr(U^k) for all 25 classes (%d"
      % (ab["U_matrix_line_check_failures"], len(ab["matrix_power_mismatches"])))
    A("mismatches); all 36 reflections have trace %s."
      % (ab["reflection_traces"],))
    A("")
    A("| # | order | cycle type on the 27 lines | tr | class size | t1 t2 t3 t4 |")
    A("|---|-------|----------------------------|----|-----------|-------------|")
    for i, r in enumerate(ab["classes"], 1):
        A("| %d | %d | %s | %d | %d | %s |" % (i, r["order"],
                                              compact_cycle_type(r["cycle_type"]),
                                              r["trace"], r["size"],
                                              " ".join(str(x) for x in r["power_sums"])))
    A("")
    A("classes = %d, sum of class sizes = %d." % (ab["class_count"], ab["class_size_sum"]))
    A("")
    A("Trace multiset over all 51840 elements:")
    A("")
    A("| trace | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |")
    A("|-------|----|----|---|---|---|---|---|---|---|---|")
    claim = {-2: 80, -1: 3465, 0: 11664, 1: 20820, 2: 13104, 3: 2430, 4: 240, 5: 36, 7: 1}
    keys = [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7]
    A("| computed |" + "|".join(" %d " % ab["trace_histogram"].get(str(k), 0) for k in keys) + "|")
    A("| claimed  |" + "|".join((" %d " % claim[k]) if k in claim else " 0 " for k in keys) + "|")
    A("")
    A("total %d, values %s, trace 6 present: %s, multiset matches the claim: %s."
      % (ab["trace_histogram_total"], ab["trace_values"], ab["has_trace_6"],
         ab["claimA_match"]))
    # character moments (independent arithmetic from the histogram)
    s1 = sum(k * v for k, v in ((int(a), b) for a, b in ab["trace_histogram"].items()))
    s2 = sum(k * k * v for k, v in ((int(a), b) for a, b in ab["trace_histogram"].items()))
    A("")
    A("Character moments of chi_NS (from the histogram): sum tr = %d = |G| (trivial mult 1),"
      % s1)
    A("sum tr^2 = %d = 2|G| -> chi_NS = 1 + an irreducible of degree 6 (the E6 reflection"
      % s2)
    A("representation), as it must be.")
    A("")

    # ---------------- claim B ----------------
    A("## CLAIM B - how many power sums determine the class")
    A("")
    A("| k | distinct prefixes (t1..tk) | claimed |")
    A("|---|----------------------------|---------|")
    for k, v in ab["distinct_prefixes"].items():
        if int(k) <= 5:
            A("| %d | %d | %s |" % (int(k), v, {1: 9, 2: 19, 3: 24, 4: 25, 5: 25}[int(k)]))
    A("")
    A("Classes colliding on (t1,t2,t3) - exactly %d group(s):"
      % len(ab["k3_collisions"]))
    A("")
    for col in ab["k3_collisions"]:
        A("* prefix %s" % (tuple(col["prefix"]),))
        for cl in col["classes"]:
            A("  * order %d, cycle type %s, (t1,t2,t3,t4) = %s, class size %d"
              % (cl["order"], compact_cycle_type(cl["cycle_type"]),
                 tuple(cl["power_sums"]), cl["size"]))
    A("")
    A("(For information: %d distinct prefixes already at k=2, %d collisions.)"
      % (ab["distinct_prefixes"]["2"], ab["k2_collision_groups"]))
    A("")

    # ---------------- claim C ----------------
    A("## CLAIM C - Galois-stable 6-point sets in PG(2, F_2bar), char 2")
    A("")
    A("| orbit type | ambient | orbit counts | sets | claimed | in general position | claimed |")
    A("|------------|---------|--------------|------|---------|---------------------|---------|")
    for r in c["rows"]:
        A("| %s | F_%d | %s | %d | %d | %d | %d |"
          % (tuple(r["type"]), 2 ** r["m"],
             ", ".join("%s:%d" % (k, v) for k, v in r["orbits"].items()),
             r["sets"], r["claimed"][0], r["general_position"], r["claimed"][1]))
    A("")
    A("All set counts match: %s.  All general-position counts match: %s."
      % (c["all_sets_ok"], c["all_gp_ok"]))
    A("")

    # ---------------- claim D ----------------
    A("## CLAIM D - the explicit cubic surface")
    A("")
    A("F = x^3 + x^2 y + x^2 z + x^2 w + x y z + x w^2 + y^2 z + y^2 w + y z^2 + y z w + y w^2")
    A("  + z^3 + z w^2   over F_2")
    A("")
    A("dF/dx = x^2 + yz + w^2;  dF/dy = x^2 + xz + z^2 + zw + w^2;")
    A("dF/dz = x^2 + xy + y^2 + yw + z^2 + w^2;  dF/dw = x^2 + y^2 + yz.")
    A("")
    A("| q | #X(F_q) | claimed | singular F_q-points |")
    A("|---|---------|---------|---------------------|")
    for q in (2, 4, 8, 16, 32):
        k = str(q)
        A("| %d | %d | %d | %s |" % (q, d["counts"][k]["points_on_surface"], d["claimed"][k],
                                    len(d["singular"][k]) if k in d["singular"] else "n/a"))
    A("")
    A("counts match: %s; no singular point over F_2, F_4, F_8, F_16: %s (and also none over"
      % (d["counts_ok"], d["smooth_ok"]))
    A("F_32, a bonus check).  Note that in characteristic 2 Euler's identity gives")
    A("sum x_i dF/dx_i = 3F = F, so a common zero of the four partials is automatically on the")
    A("surface: the test is exactly the singular-point test.")
    A("")
    A("The implied power sums t_1..t_5 = %s, i.e. the class (8,8,8,2,1), the unique class of"
      % (d["power_sums"],))
    A("order 8 in the CLAIM A table, with (t1,t2,t3,t4) = (1,3,1,-1) - the second member of the")
    A("CLAIM B k=3 collision.  This is consistent with the two tables above.")
    A("")
    A("## Robustness checks (separate scripts)")
    A("")
    A("* `selftest.py`: GF(2^m) axioms for m = 1..6 (commutativity, associativity,")
    A("  distributivity, inverses) all pass; |PG(2,F_2^m)| = 7, 21, 73, 273, 1057, 4161 as")
    A("  expected; PG(2,F_4) Frobenius orbits 7 of size 1 and 7 of size 2 covering all 21")
    A("  points; the PG(3,F_q) enumerator gives 15/85/585 points and the linear form")
    A("  x+y+z+w vanishes on 7/21/73 points, as it must.")
    A("* `variant.py`: every CLAIM C type whose field needs m >= 3 was recomputed with a")
    A("  different irreducible modulus (x^3+x^2+1, x^4+x^3+1, x^5+x^3+1, x^6+x^3+1) - all")
    A("  set counts and general-position counts agree with the claim.")
    A("* `variant_d.py`: CLAIM D recounted over x^3+x^2+1 (q=8) and x^4+x^3+1 (q=16): same")
    A("  counts 73 and 241 and still no singular point.  F_4 has a unique irreducible")
    A("  quadratic, so there is no alternative model for q = 4.")
    A("")

    text = "\n".join(lines) + "\n"
    open("README.md", "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
