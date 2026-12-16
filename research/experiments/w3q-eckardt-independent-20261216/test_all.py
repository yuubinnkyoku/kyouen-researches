"""Calibration and regression tests.  Run:  python test_all.py

Every test either checks a closed formula that was known before the experiment
(so the machinery is calibrated) or re-derives a number in a second, independent
way.  Nothing here is a tautology: the point of the file is that a bug in
field.py / projective.py / cubic.py / analyze.py shows up as a failure.
"""

from __future__ import annotations

import itertools
import sys

from field import gf, GaloisField
from projective import PG3
import cubic
import analyze

FAILS = []


def check(name, cond, extra=""):
    if cond:
        print("  PASS  %s" % name)
    else:
        print("  FAIL  %s   %s" % (name, extra))
        FAILS.append(name)


# ---------------------------------------------------------------- fields
def test_fields():
    print("[fields]")
    for q in (2, 4, 5, 7, 8, 9, 13, 16):
        F = gf(q)
        ok_zero = all(F.add(a, F.zero) == a for a in range(F.q))
        ok_one = all(F.mul(a, F.one) == a for a in range(F.q))
        ok_comm = all(F.add(a, b) == F.add(b, a) and F.mul(a, b) == F.mul(b, a)
                      for a in range(F.q) for b in range(F.q))
        ok_assoc = all(F.add(F.add(a, b), c) == F.add(a, F.add(b, c))
                       and F.mul(F.mul(a, b), c) == F.mul(a, F.mul(b, c))
                       for a in range(F.q) for b in range(F.q) for c in range(F.q))
        ok_dist = all(F.mul(a, F.add(b, c)) == F.add(F.mul(a, b), F.mul(a, c))
                      for a in range(F.q) for b in range(F.q) for c in range(F.q))
        ok_inv = all(F.mul(a, F.inv(a)) == F.one for a in range(1, F.q))
        ok_neg = all(F.add(a, F.neg(a)) == F.zero for a in range(F.q))
        ok_flt = all(F.pow(a, F.q) == a for a in range(F.q))
        # additivity of x -> x^p (Frobenius), p = characteristic
        ok_frob = all(F.pow(F.add(a, b), F.p) == F.add(F.pow(a, F.p), F.pow(b, F.p))
                      for a in range(F.q) for b in range(F.q))
        check("GF(%d): field axioms (add/mul assoc, comm, distrib, 0, 1, inv, neg)"
              % q, ok_zero and ok_one and ok_comm and ok_assoc and ok_dist
              and ok_inv and ok_neg)
        check("GF(%d): a^q = a for all a, and Frobenius is additive" % q,
              ok_flt and ok_frob)
        check("GF(%d): characteristic is %d (3 == 0? %s)"
              % (q, F.p, F.add(F.add(F.one, F.one), F.one) == 0), F.p == F.ch)
    F4 = gf(4)
    w = 2
    check("GF(4): w^2 = w+1", F4.mul(w, w) == 3)
    check("GF(4): w^3 = 1 and w != 1", F4.pow(w, 3) == 1 and w != 1)
    F7 = gf(7)
    check("GF(7): 2^3 = 1 (2 is a primitive cube root)",
          F7.pow(2, 3) == 1 and F7.pow(2, 1) != 1)
    F5 = gf(5)
    check("GF(5): only trivial cube root of unity (3 does not divide 4)",
          F5.third_roots_of_unity() == [1])


# ---------------------------------------------------------------- geometry
def test_pg():
    print("[projective geometry]")
    for q in (2, 3, 4, 5, 7):
        F = gf(q)
        P = PG3(F)
        check("q=%d: point count = (q^4-1)/(q-1)" % q,
              P.npoints == (q ** 4 - 1) // (q - 1))
        check("q=%d: line count = (q^2+1)(q^2+q+1)" % q,
              P.nlines == (q * q + 1) * (q * q + q + 1))
        check("q=%d: plane count = point count (duality)" % q, P.nplanes == P.npoints)
        check("q=%d: every line has q+1 points" % q,
              all(len(L.points) == q + 1 for L in P.lines))
        check("q=%d: every point is on (q^3-1)/(q-1) lines" % q,
              all(len(v) == (q ** 3 - 1) // (q - 1) for v in P.lines_through))
        n_pl = q * q + q + 1
        check("q=%d: every plane has q^2+q+1 = %d lines" % (q, n_pl),
              all(len(P.lines_in_plane(pl)) == n_pl for pl in range(P.nplanes)))
        check("q=%d: every line lies in q+1 planes" % q,
              all(sum(1 for pl in range(P.nplanes) if P.plane_contains_line(pl, L.index))
                  == q + 1 for L in P.lines))
        # two independent enumerations of ALL lines must agree
        bypairs = P.lines_by_pairs()
        check("q=%d: RREF enumeration == pairwise enumeration of all lines" % q,
              set(bypairs) == set(L.rows for L in P.lines) and len(bypairs) == P.nlines)
        # meeting criterion: 4x4 determinant vs shared point
        bad = 0
        for a, b in itertools.combinations(range(P.nlines), 2):
            if cubic.lines_meet_by_det(P, a, b) != bool(P.lines[a].points & P.lines[b].points):
                bad += 1
        check("q=%d: det[u,v,u',v']==0 <=> the two lines share a point (all pairs)" % q,
              bad == 0, "%d mismatches" % bad)


def test_quadric():
    print("[calibration surface: hyperbolic quadric xy - zt = 0]")
    for q in (2, 3, 4, 5, 7):
        F = gf(q)
        P = PG3(F)
        ql = cubic.quadric_lines(P)
        check("q=%d: the hyperbolic quadric carries 2(q+1) = %d lines" % (q, 2 * (q + 1)),
              len(ql) == 2 * (q + 1), "got %d" % len(ql))
        # two rulings: lines meeting a fixed one are exactly the other ruling
        adj = {a: set(b for b in ql if b != a and cubic.lines_meet_by_det(P, a, b))
               for a in ql}
        # lines of one ruling are pairwise skew and share the whole other
        # ruling as common transversals; lines of different rulings meet
        ruling_ok = all(len(adj[a]) == q + 1 for a in ql)
        ruling_ok = ruling_ok and all(len(adj[a] & adj[b]) == 0
                                      for a in ql for b in adj[a])
        ruling_ok = ruling_ok and all(len(adj[a] & adj[b]) == q + 1
                                      for a in ql for b in ql
                                      if b != a and b not in adj[a])
        # exactly two rulings, each of size q+1, each an independent set
        seen, comps = set(), []
        for a in ql:
            if a in seen:
                continue
            comp = set([a])
            stack = [a]
            while stack:
                x = stack.pop()
                for y in ql:
                    if y not in comp and y not in adj[x]:
                        comp.add(y)
                        stack.append(y)
            seen |= comp
            comps.append(comp)
        ruling_ok = ruling_ok and len(comps) == 2 and all(len(c) == q + 1 for c in comps)
        check("q=%d: quadric lines split into two rulings of q+1 mutually skew lines"
              % q, ruling_ok)


# ---------------------------------------------------------------- Fermat model
def test_fermat_model():
    print("[Fermat cubic x^3+y^3+z^3+t^3 = 0]")
    for q in (4, 7):
        F = gf(q)
        P = PG3(F)
        lines = cubic.surface_lines(P, "coeff")
        check("q=%d: exactly 27 lines on the surface (coefficient test)" % q,
              len(lines) == 27, "got %d" % len(lines))
        check("q=%d: the same 27 lines by the point test" % q,
              sorted(lines) == sorted(cubic.surface_lines(P, "points")))
        check("q=%d: the same 27 lines as the hand-written closed form" % q,
              sorted(lines) == cubic.closed_form_lines(P))
        check("q=%d: no two of the 27 lines coincide as point sets" % q,
              len(set(P.lines[i].points for i in lines)) == 27)
        check("q=%d: the Fermat cubic is smooth (gradient only vanishes at 0)" % q,
              cubic.is_smooth(P))
    F5 = gf(5)
    P5 = PG3(F5)
    l5 = cubic.surface_lines(P5, "coeff")
    check("q=5: exactly 3 lines (3 does not divide q-1=4), coefficient test",
          len(l5) == 3, "got %d" % len(l5))
    check("q=5: the same 3 lines by the point test",
          sorted(l5) == sorted(cubic.surface_lines(P5, "points")))
    check("q=5: 3 is not a zero in GF(5) (the surface is smooth)", cubic.is_smooth(P5))
    # GF(4): x^3 in {0,1}, so the equation is "even number of nonzero coordinates"
    F4 = gf(4)
    P4 = PG3(F4)
    descr = [p for p in range(P4.npoints)
             if sum(1 for c in P4.points[p] if c != 0) % 2 == 0]
    check("q=4: surface = points with an even number of nonzero coordinates",
          sorted(descr) == sorted(cubic.surface_points(P4)))
    check("q=4: 45 = 18 (two nonzero coordinates) + 27 (four nonzero coordinates)",
          len(cubic.surface_points(P4)) == 45)


# ---------------------------------------------------------------- the answers
def test_eckardt():
    print("[Eckardt structure]")
    for q, T_expected, profiles, planes_eq_concurrent in (
            (4, 45, [(2, 2, 2, 2, 2)], True),
            (7, 18, [(1, 1, 1, 1, 1, 1, 2, 2)], False)):
        F = gf(q)
        P = PG3(F)
        lines = cubic.surface_lines(P)
        adj, meet = analyze.meeting_graph(P, lines)
        A = analyze.part_A(adj, lines)
        check("q=%d: every one of the 27 lines meets exactly 10 others" % q,
              A["multiset"] == {10: 27}, str(A["multiset"]))
        B = analyze.part_B(P, lines, adj, meet)
        check("q=%d: 135 meeting pairs" % q, B["npairs"] == 135)
        C = analyze.part_C(B["m_of"])
        check("q=%d: T = %d points with >= 3 lines" % (q, T_expected),
              C["T"] == T_expected, "got %d" % C["T"])
        check("q=%d: sum of C(m_P+1,2) over meeting points = 135" % q,
              C["pair_check"] == 135)
        D = analyze.part_D(P, lines, B["m_of"])
        check("q=%d: each line's m_P profile is %s and sums to 10"
              % (q, profiles[0]),
              sorted(set(tuple(r["m_list"]) for r in D)) == profiles
              and all(r["sum"] == 10 for r in D))
        E = analyze.part_E(adj)
        check("q=%d: 135 edges and 45 triangles (3-cliques)" % q,
              E["edges"] == 135 and E["count"] == 45,
              "%d edges %d triangles" % (E["edges"], E["count"]))
        check("q=%d: edges*lambda/3 = 135*1/3 = 45 = #triangles (consistency)" % q,
              E["edges"] // 3 == E["count"])
        Fp = analyze.part_F(P, lines, adj, meet, E["triangles"])
        check("q=%d: exactly 45 planes contain >= 3 of the 27 lines" % q,
              Fp["nplanes"] == 45, "got %d" % Fp["nplanes"])
        check("q=%d: each such plane contains exactly 3 lines" % q,
              all(v == 3 for v in [len(x) for x in Fp["plane_lines"].values()]))
        check("q=%d: plane-triples == concurrent triples ? %s"
              % (q, planes_eq_concurrent),
              (Fp["plane_triples"] == Fp["concurrent_set"]) == planes_eq_concurrent)
        check("q=%d: 18 <= T ; T=18 for odd characteristic, T=45 for GF(4)" % q,
              T_expected == (18 if q == 7 else 45))
        G = analyze.part_G(adj)
        check("q=%d: meeting graph is srg(27,10,1,5)" % q, G["is_srg_27_10_1_5"],
              str((G["degrees"], G["lambda_multiset"], G["mu_multiset"])))
        # the residual-line mechanism that forces lambda = 1
        resid_ok = True
        for (i, j), p in meet.items():
            pl = P.plane_of_line_pair(lines[i], lines[j])
            if pl is None:
                resid_ok = False
                continue
            third = [x for x in range(27) if x not in (i, j)
                     and P.plane_contains_line(pl, lines[x])]
            if len(third) != 1:
                resid_ok = False
        check("q=%d: every meeting pair spans a plane holding a unique third line"
              % q, resid_ok)


def main():
    test_fields()
    test_pg()
    test_quadric()
    test_fermat_model()
    test_eckardt()
    print()
    if FAILS:
        print("%d FAILURES: %s" % (len(FAILS), FAILS))
        sys.exit(1)
    print("ALL TESTS PASSED")


if __name__ == "__main__":
    main()
