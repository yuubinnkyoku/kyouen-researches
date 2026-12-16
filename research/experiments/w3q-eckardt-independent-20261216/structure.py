"""Extra structural numbers quoted in REPORT.md.

For each field: how the rational points of the surface split by the number of
nonzero coordinates and by m_P; which of the 45 three-line planes are tangent
planes (i.e. Eckardt) and which are genuine triangles; and, in characteristic
2, the Frobenius bijection P -> (P_0^2,...,P_3^2) between surface points and
three-line planes.
"""

from __future__ import annotations

from collections import Counter, defaultdict

from field import gf
from projective import PG3
import cubic
import analyze


def nz(x):
    return sum(1 for c in x if c != 0)


def report(q):
    F = gf(q)
    P = PG3(F)
    lines = cubic.surface_lines(P)
    adj, meet = analyze.meeting_graph(P, lines)
    B = analyze.part_B(P, lines, adj, meet)
    m_of = B["m_of"]
    E = analyze.part_E(adj)
    Fp = analyze.part_F(P, lines, adj, meet, E["triangles"])
    surf = [p for p in range(P.npoints) if cubic.point_on_surface(P, p)]
    print("=" * 70)
    print("GF(%d): char %d, %d lines on the surface, %d surface points"
          % (q, F.p, len(lines), len(surf)))
    print("  surface points by #nonzero coordinates and by m_P:")
    tab = Counter((nz(P.points[p]), m_of.get(p, 0)) for p in surf)
    for key in sorted(tab):
        print("      #nz=%d  m_P=%d  ->  %d points" % (key[0], key[1], tab[key]))
    print("  planes with 3 lines: %d ; of these tangent(=Eckardt): %d ; triangles: %d"
          % (Fp["nplanes"],
             sum(1 for i in Fp["plane_info"] for t in i["triples"]
                 if t["kind"] == "concurrent"),
             sum(1 for i in Fp["plane_info"] for t in i["triples"]
                 if t["kind"] == "triangle")))
    print("  normals of the 45 planes by #nonzero coordinates:")
    print("      ", dict(sorted(Counter(
        nz(P.planes[pl]) for pl in Fp["plane_lines"]).items())))
    print("  normals of Eckardt (tangent) planes by #nonzero coordinates:",
          dict(sorted(Counter(
              nz(P.planes[info["plane"]]) for info in Fp["plane_info"]
              for t in info["triples"] if t["kind"] == "concurrent").items())))
    print("  normals of triangle planes by #nonzero coordinates:",
          dict(sorted(Counter(
              nz(P.planes[info["plane"]]) for info in Fp["plane_info"]
              for t in info["triples"] if t["kind"] == "triangle").items())))
    # Frobenius: is the set of plane normals the set of squares of surface points?
    sq = set()
    for p in surf:
        sq.add(P.point_index[P.normalize(tuple(F.mul(c, c) for c in P.points[p]))])
    normals = set(Fp["plane_lines"].keys())
    print("  {P^2 : P in S} == {normals of the 3-line planes} ? %s   (%d vs %d)"
          % (sq == normals, len(sq), len(normals)))
    print("  surface points per 3-line plane:",
          dict(sorted(Counter(i["surface_points_in_plane"]
                              for i in Fp["plane_info"]).items())))
    # Gauss-map bookkeeping: a triangle plane is tangent at its 3 vertices,
    # an Eckardt plane is tangent at its triple point
    tangent_pts = Counter()
    for info in Fp["plane_info"]:
        for t in info["triples"]:
            for p in t["points"]:
                tangent_pts[p] += 1
    m1 = set(p for p in surf if m_of.get(p, 0) == 1)
    m2 = set(p for p in surf if m_of.get(p, 0) >= 2)
    print("  tangency points of the 45 planes: %d distinct; multiplicities %s"
          % (len(tangent_pts), dict(sorted(Counter(tangent_pts.values()).items()))))
    print("    every m=1 point is a vertex of exactly one triangle plane: %s"
          % (set(p for p, c in tangent_pts.items() if c and m_of.get(p, 0) == 1) == m1
             and all(tangent_pts[p] == 1 for p in m1)))
    print("    every Eckardt point is the tangency point of exactly one plane: %s"
          % (all(tangent_pts[p] == 1 for p in m2)
             and set(p for p in tangent_pts if m_of.get(p, 0) >= 2) == m2))
    print("    |S| = 3*#triangles + 1*#Eckardt + #points on no line : %d = %d + %d + %d"
          % (len(surf),
             3 * sum(1 for i in Fp["plane_info"] for t in i["triples"]
                     if t["kind"] == "triangle"),
             sum(1 for i in Fp["plane_info"] for t in i["triples"]
                 if t["kind"] == "concurrent"),
             sum(1 for p in surf if m_of.get(p, 0) == 0)))
    if q in (4, 7):
        print("  list of Eckardt points (m_P=2):")
        for p, m in sorted(m_of.items()):
            if m >= 2:
                print("      %-18s (%d nonzero coords), lines %s"
                      % (P.show_point(p), nz(P.points[p]),
                         ["L%d" % x for x in B["through"][p]]))
    print()


if __name__ == "__main__":
    for q in (4, 5, 7, 13):
        report(q)
