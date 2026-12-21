"""Driver: all numbers for the Eckardt structure of the Fermat cubic over GF(q).

Usage:  python run.py            # GF(4), GF(5), GF(7)  + GF(2), GF(8)
        python run.py 13         # add GF(13) (slow: PG(3,13) has 31110 lines)

Everything printed is recomputed from scratch; expected values appear only in
the "GATES" section, after the numbers, as assertions.
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter

from field import gf
from projective import PG3
import cubic
import analyze


def hr(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def run_field(q, do_full=True):
    F = gf(q)
    hr("FIELD %s   (p=%d, k=%d, modulus=%s)" % (F.name, F.p, F.k, F.modulus))
    PG = PG3(F)
    print("points of PG(3,q)      : %d   (formula (q^4-1)/(q-1) = %d)"
          % (PG.npoints, (q ** 4 - 1) // (q - 1)))
    print("lines  of PG(3,q)      : %d   (formula (q^2+1)(q^2+q+1) = %d)"
          % (PG.nlines, (q * q + 1) * (q * q + q + 1)))
    print("planes of PG(3,q)      : %d" % PG.nplanes)
    print("third roots of unity   : %s"
          % [F.show(a) for a in F.third_roots_of_unity()])
    print("char 2? %s   char 3? %s   smooth Fermat? %s"
          % (F.two_is_zero, F.three_is_zero, cubic.is_smooth(PG)))

    pts = cubic.surface_points(PG)
    surf_lines = cubic.surface_lines(PG, "coeff")
    surf_lines_pt = cubic.surface_lines(PG, "points")
    closed = cubic.closed_form_lines(PG)
    print("surface points S(F_q)  : %d  (of %d)" % (len(pts), PG.npoints))
    print("LINES ON THE SURFACE   : %d   [coefficient test]" % len(surf_lines))
    print("                         %d   [point test, valid only q>=3]"
          % len(surf_lines_pt))
    print("                         %d   [closed form by hand, 0 if no primitive cube root]"
          % len(closed))
    print("coeff-test set == point-test set : %s"
          % (sorted(surf_lines) == sorted(surf_lines_pt)))
    print("coeff-test set == hand-written set: %s"
          % (sorted(surf_lines) == sorted(closed)))
    if not do_full:
        return {"q": q, "nlines": len(surf_lines), "npoints": len(pts)}

    lines = surf_lines
    n = len(lines)
    adj, meet = analyze.meeting_graph(PG, lines)

    # ---------------- A
    A = analyze.part_A(adj, lines)
    hr("A. DEGREES OF THE MEETING GRAPH ON THE %d LINES" % n)
    print("multiset of degrees (# other lines met) : %s" % A["multiset"])
    print("per-line degrees  (line -> degree):")
    for i, d in enumerate(A["degrees"]):
        print("   L%-2d (%s)  -> %2d" % (i, PG.show_line(lines[i]), d))

    # ---------------- B / C
    B = analyze.part_B(PG, lines, adj, meet)
    m_of = B["m_of"]
    C = analyze.part_C(m_of)
    print()
    print("meeting pairs (edges)  : %d" % B["npairs"])
    print("distinct meeting points: %d" % B["nmeetpoints"])
    hr("B. THE MEETING PAIRS GROUPED BY THEIR COMMON POINT")
    print("m_P = (# lines of the 27 through P) - 1")
    for d in B["detail"]:
        print("   P=%-18s m_P=%d  lines=%s  (P lies on %d of the 27)"
              % (d["coords"], d["m"], ["L%d" % i for i in d["lines"]], d["m"] + 1))
    print()
    print("check: sum over P of C(m_P+1,2) = %d  (must equal #edges %d)"
          % (C["pair_check"], B["npairs"]))
    hr("C. HISTOGRAM OF m_P OVER ALL MEETING POINTS")
    print("histogram {m_P : #points} : %s" % C["histogram"])
    print("number of meeting points  : %d" % C["meetpoint_count"])
    print("T = #points with m_P >= 2 (Eckardt points / triple points) : %d" % C["T"])
    print("    = #points with at least 3 of the 27 lines through them")

    # ---------------- D
    D = analyze.part_D(PG, lines, m_of)
    hr("D. FOR EACH LINE: sorted m_P over its q+1 = %d points" % (q + 1))
    all_sum_ok = True
    for rec in D:
        all_sum_ok = all_sum_ok and (rec["sum"] == 10)
        print("   L%-2d (%s) : %s   sum=%d %s"
              % (rec["pos"], PG.show_line(lines[rec["pos"]]),
                 rec["m_list"], rec["sum"], "OK" if rec["sum"] == 10 else "MISMATCH"))
    print("every line has sum(m_P) == 10 : %s" % all_sum_ok)
    print("distinct per-line profiles    : %s"
          % sorted(set(tuple(r["m_list"]) for r in D)))

    # ---------------- E
    E = analyze.part_E(adj)
    kinds = Counter()
    tri_records = []
    for t in E["triangles"]:
        k = analyze.triple_kind(PG, lines, t, adj, meet)
        kinds[k["kind"]] += 1
        tri_records.append({"triple": t, "pos": t,
                            "kind": k["kind"], "rank": k["rank"],
                            "points": k["points"], "plane": k["plane"]})
    hr("E. TRIANGLES OF THE MEETING GRAPH")
    print("edges     : %d" % E["edges"])
    print("triangles : %d   (3-cliques of the meeting graph, brute force over C(%d,3)=%d triples)"
          % (E["count"], n, n * (n - 1) * (n - 2) // 6))
    print("of which concurrent (one common point): %d" % kinds["concurrent"])
    print("of which genuine triangles (3 distinct pairwise points): %d" % kinds["triangle"])
    print("rank-3 triples: %d, rank-4 triples: %d"
          % (sum(1 for r in tri_records if r["rank"] == 3),
             sum(1 for r in tri_records if r["rank"] == 4)))

    # ---------------- F
    Fp = analyze.part_F(PG, lines, adj, meet, E["triangles"])
    hr("F. PLANES CONTAINING AT LEAST 3 OF THE %d LINES" % n)
    print("number of such planes : %d" % Fp["nplanes"])
    print("(all planes of PG(3,q) enumerated: %d)" % PG.nplanes)
    print("lines per such plane  : %s"
          % dict(sorted(Counter(len(v) for v in Fp["plane_lines"].values()).items())))
    print()
    print("plane -> 3 lines, and the kind of the triple:")
    for info in Fp["plane_info"]:
        for t in info["triples"]:
            print("   plane %-16s : %s   %s (rank %d), pairwise points %s"
                  % (info["normal"],
                     ["L%d" % x for x in t["triple"]],
                     t["kind"], t["rank"],
                     [PG.show_point(p) for p in t["points"]]))
    print()
    print("number of plane-triples (planes with exactly 3 lines give 1 each) : %d"
          % Fp["nplane_triples"])
    print("number of concurrent triples (3 lines through one point)          : %d"
          % Fp["nconcurrent"])
    print("intersection of the two families                                  : %d"
          % Fp["intersection"])
    print("plane-triples that are NOT concurrent                             : %d"
          % len(Fp["only_plane"]))
    print("concurrent triples that are NOT plane-triples                     : %d"
          % len(Fp["only_concurrent"]))
    print()
    print("EQUAL? plane-triples == concurrent triples : %s"
          % (Fp["plane_triples"] == Fp["concurrent_set"]))
    if Fp["only_plane"]:
        t = Fp["only_plane"][0]
        print()
        print("WITNESS (plane-triple, not concurrent):")
        print("   lines L%s" % list(t))
        for x in t:
            print("      L%d = %s" % (x, PG.show_line(lines[x])))
        pij = meet.get((min(t[0], t[1]), max(t[0], t[1])))
        pik = meet.get((min(t[0], t[2]), max(t[0], t[2])))
        pjk = meet.get((min(t[1], t[2]), max(t[1], t[2])))
        print("   pairwise points: %s , %s , %s"
              % (PG.show_point(pij), PG.show_point(pik), PG.show_point(pjk)))
        pl = PG.plane_of_line_pair(lines[t[0]], lines[t[1]])
        print("   the plane is {x : %s . x = 0}" % PG.show_plane(pl))
        print("   check: each of the three lines lies in that plane: %s"
              % [PG.plane_contains_line(pl, lines[x]) for x in t])
    if Fp["only_concurrent"]:
        t = Fp["only_concurrent"][0]
        print()
        print("WITNESS (concurrent triple, not a plane-triple):")
        print("   lines L%s through %s"
              % (list(t), PG.show_point(Fp["concurrent"][t])))
        for x in t:
            print("      L%d = %s" % (x, PG.show_line(lines[x])))
    if Fp["concurrent_set"]:
        t = sorted(Fp["concurrent_set"])[0]
        print()
        print("WITNESS (a concurrent triple that IS also a plane-triple):")
        print("   point %s , lines L%s"
              % (PG.show_point(Fp["concurrent"][t]), list(t)))
        for x in t:
            print("      L%d = %s" % (x, PG.show_line(lines[x])))

    # ---------------- G
    G = analyze.part_G(adj)
    hr("G. STRONGLY REGULAR GRAPH CHECK")
    print("order n = %d" % G["n"])
    print("degree set : %s" % G["degrees"])
    print("lambda (# common neighbours of adjacent vertices) multiset : %s"
          % G["lambda_multiset"])
    print("mu     (# common neighbours of non-adjacent vertices)      : %s"
          % G["mu_multiset"])
    print("lambda == 1 constantly : %s" % G["lambda_constant_1"])
    print("is srg(27,10,1,5)      : %s" % G["is_srg_27_10_1_5"])

    # extra: how the surface points split
    print()
    print("all rational surface points: %d ; points lying on >=1 of the lines: %d"
          % (len(pts), len([p for p in pts if PG.lines_through[p]])))
    print("histogram of m over ALL surface points : %s"
          % dict(sorted(Counter(m_of.get(p, 0) for p in pts).items())))

    return {
        "q": q,
        "field": F.name,
        "char": F.p,
        "two_is_zero": F.two_is_zero,
        "smooth": cubic.is_smooth(PG),
        "npoints_pg": PG.npoints,
        "nlines_pg": PG.nlines,
        "nplanes_pg": PG.nplanes,
        "npoints_surface": len(pts),
        "nlines": n,
        "nlines_pointwise": len(surf_lines_pt),
        "nlines_closed": len(closed),
        "third_roots": [F.show(a) for a in F.third_roots_of_unity()],
        "A_multiset": {str(k): v for k, v in A["multiset"].items()},
        "A_degrees": A["degrees"],
        "B_npairs": B["npairs"],
        "B_nmeetpoints": B["nmeetpoints"],
        "B_detail": [{"coords": d["coords"], "m": d["m"],
                      "lines": d["lines"]} for d in B["detail"]],
        "C_histogram": {str(k): v for k, v in C["histogram"].items()},
        "C_T": C["T"],
        "C_pair_check": C["pair_check"],
        "D_profiles": sorted(set(tuple(r["m_list"]) for r in D)),
        "D_all_sum_10": all_sum_ok,
        "E_edges": E["edges"],
        "E_triangles": E["count"],
        "E_concurrent": kinds["concurrent"],
        "E_triangle": kinds["triangle"],
        "F_nplanes": Fp["nplanes"],
        "F_nplane_triples": Fp["nplane_triples"],
        "F_nconcurrent": Fp["nconcurrent"],
        "F_intersection": Fp["intersection"],
        "F_equal": Fp["plane_triples"] == Fp["concurrent_set"],
        "F_only_plane": len(Fp["only_plane"]),
        "F_only_concurrent": len(Fp["only_concurrent"]),
        "G_lambda": G["lambda_multiset"],
        "G_mu": G["mu_multiset"],
        "G_srg": G["is_srg_27_10_1_5"],
        "G_degrees": G["degrees"],
        "all_surface_m_hist": dict(sorted(Counter(m_of.get(p, 0) for p in pts).items())),
    }


def main(argv):
    qs = [4, 5, 7]
    extra = [2, 8]
    for a in argv[1:]:
        extra.append(int(a))
    results = {}
    for q in qs + extra:
        results[q] = run_field(q)

    hr("GATES (computed numbers vs the numbers this experiment was told to expect)")
    ok = True
    def gate(name, cond):
        nonlocal ok
        ok = ok and cond
        print("  [%s] %s" % ("PASS" if cond else "FAIL", name))
    for q in (4, 5, 7):
        r = results[q]
        gate("q=%d: 27 lines on the surface" % q if q != 5 else
             "q=5: exactly 3 lines on the surface", r["nlines"] == (27 if q != 5 else 3))
        gate("q=%d: coefficient test == point test" % q,
             r["nlines"] == r["nlines_pointwise"])
    for q in (4, 7):
        r = results[q]
        gate("q=%d: coefficient test == hand-written 27 lines" % q,
             r["nlines"] == r["nlines_closed"] == 27)
        gate("q=%d: every line meets exactly 10 others" % q, r["A_multiset"] == {"10": 27})
        gate("q=%d: 135 meeting pairs" % q, r["B_npairs"] == 135)
        gate("q=%d: every line has sum m_P = 10 over its %d points" % (q, q + 1),
             r["D_all_sum_10"])
        gate("q=%d: 45 triangles in the meeting graph" % q, r["E_triangles"] == 45)
        gate("q=%d: 135 edges" % q, r["E_edges"] == 135)
        gate("q=%d: srg(27,10,1,5)" % q, r["G_srg"])
    print()
    print("GATE SUMMARY: %s" % ("ALL PASS" if ok else "SOME FAILED"))

    hr("SUMMARY TABLE")
    print("%-8s %-9s %-9s %-6s %-6s %-8s %-6s %-8s %-8s %-8s %-6s"
          % ("field", "#linesS", "#pts", "edges", "tris", "T", "#meetp",
             "#planes3", "#concur", "#inter", "equal"))
    for q, r in results.items():
        print("%-8s %-9s %-9s %-6s %-6s %-8s %-6s %-8s %-8s %-8s %-6s"
              % ("GF(%d)" % q,
                 r["nlines"], r["npoints_surface"],
                 r.get("E_edges", "-"), r.get("E_triangles", "-"),
                 r.get("C_T", "-"), r.get("B_nmeetpoints", "-"),
                 r.get("F_nplanes", "-"), r.get("F_nconcurrent", "-"),
                 r.get("F_intersection", "-"), r.get("F_equal", "-")))

    os.makedirs("output", exist_ok=True)
    def enc(o):
        if isinstance(o, tuple):
            return list(o)
        raise TypeError(str(type(o)))
    with open("output/results.json", "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=1, sort_keys=True, default=enc)
    print()
    print("wrote output/results.json")


if __name__ == "__main__":
    main(sys.argv)
