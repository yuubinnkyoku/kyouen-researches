#!/usr/bin/env python3
"""LAT3-NO7-PARTIAL verification kit (rank-3 lattice, r = 7, partial types).

Context: an on-set of size r in a rank-3 lattice L is the vertex set of a
Delaunay cell (an "empty circumsphere" configuration). Whether r = 7 is
achievable in rank 3 is open. Published results reduce the problem to
7-vertex 3-polytopes whose facets are non-obtuse triangles or rectangles.
This kit machine-checks the hand proofs eliminating two of the five Euler
cases and the structural lemmas behind them:

  Part A (Euler case analysis): for a 7-vertex cell with F3 triangle and
  F4 quadrilateral facets, complete enumeration of all (F3, F4) shows the
  only cases consistent with Euler's formula and the incidence count
  2E = 3*F3 + 4*F4 are (10,0), (8,1), (6,2), (4,3), (2,4). The case
  (0,5) is impossible (degree sum 2E = 20 < 21 = 3V).

  Part B (contracted cube, case (2,4), impossible): the edge-contracted
  cube combinatorial type is encoded by its face lattice (7 vertices,
  11 edges, 4 quad + 2 tri facets). From the edge structure alone the
  cyclic order of every facet is forced, hence the diagonal pairing of
  every quad: the four parallelogram relations
      (1) m+E = A+B   (2) m+F = C+D   (3) A+F = C+E   (4) B+F = D+E
  are forced. Constructing E, F, D from (1),(3),(4) makes (1),(3),(4)
  identities; (2) then reads m+F-C-D = A-C, so all four hold iff A = C,
  i.e. iff two vertices coincide. Machine-checked on random instances:
  (1),(3),(4) hold, (2) fails whenever A != C.

  Part C (box minus corner, case (4,3), forces 8 points): the face lattice
  of the unit cube minus one corner is encoded (7 vertices, 12 edges,
  4 tri + 3 quad facets). The three quad diagonal relations
      R1: a+phi = v_ab+v_ac  R2: b+phi = v_ab+v_bc  R3: g+phi = v_ac+v_bc
  are forced by the edge structure. Machine-checked on random instances:
    (i)  R1-R3 hold for the box model x + {u,v,w,u+v,u+w,v+w,u+v+w}
         with u,v,w pairwise orthogonal;
    (ii) recovery: x = v_ab+v_ac+v_bc-2*phi = (a+b+g-phi)/2 is forced and
         integral; u,v,w are recovered as a-x, b-x, g-x;
    (iii) the rectangle conditions on the three quads are IDENTICAL to
          pairwise orthogonality of u,v,w (identity check), so rectangles
          force the box structure;
    (iv) the 7 points and x lie on one sphere (circumcenter solved
         exactly, = x + (u+v+w)/2), so the on-set would contain the 8th
         box corner x: r = 7 is impossible for this type (it is the
         full box, r = 8);
    (v)  converse direction: generic a,b,g,phi with the parity conditions
         define integral v_ab,v_ac,v_bc via R1-R3 and the identities of
         (ii),(iii) are re-verified.

  Part D (structural lemmas, instance-checked):
    - odd r => 2*c0 not in L: if 2*c0 in L the reflection p -> 2*c0-p is
      a fixed-point-free involution of the on-set (c0 itself is not in L
      by emptiness), forcing r even. Checked on witnesses: cube (2c0 in
      L, r=8 even, reflection closes), octahedron (2c0 in L, r=6 even),
      pyramid (2c0 not in L, r=5 odd).
    - Delaunay cell P is point-minimal: P lies in the closed ball, so
      L intersect P = on-set; verified by certified-box enumeration
      (same certificate as the emptiness check).
    - chord-midpoint identity |m-c|^2 = R^2 - |p-q|^2/4 (m midpoint of a
      chord) and its mod-2 consequence: two on-set points in the same
      mod-2 class would put their midpoint (a lattice point) strictly
      inside the sphere; on-set points are distinct mod 2L.

Lattices use the Gram representation (integer coefficient vectors,
squared norm alpha^T G alpha). All arithmetic exact (Fraction), no
floats. stdlib only. Deterministic: single fixed-seed LCG.
"""

import itertools
import json
import math
import sys
from fractions import Fraction

F = Fraction

CHECKS = 0


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        raise AssertionError(msg)


# ---------------------------------------------------------------- RNG

_LCG_STATE = 9876543210987654321


def rng_next():
    global _LCG_STATE
    _LCG_STATE = (_LCG_STATE * 6364136223846793005
                  + 1442695040888963407) % (1 << 64)
    return _LCG_STATE >> 33


def rand_int(lo, hi):
    return lo + rng_next() % (hi - lo + 1)


def rand_vec3(lo=-4, hi=4):
    return (rand_int(lo, hi), rand_int(lo, hi), rand_int(lo, hi))


def vadd(p, q):
    return (p[0] + q[0], p[1] + q[1], p[2] + q[2])


def vsub(p, q):
    return (p[0] - q[0], p[1] - q[1], p[2] - q[2])


def vscal(k, p):
    return (k * p[0], k * p[1], k * p[2])


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]


def cross(p, q):
    return (p[1] * q[2] - p[2] * q[1],
            p[2] * q[0] - p[0] * q[2],
            p[0] * q[1] - p[1] * q[0])


def norm2(p):
    return dot(p, p)


def veq(p, q):
    return p == q


# ---------------------------------------------------- face lattice tools

def facet_cycle(facet, edges):
    """Cyclic order of a triangular/quadrilateral facet from the edge set.

    Inside the facet every vertex must have exactly two facet-neighbors;
    the cycle is then forced. Returns the cycle as a list of labels.
    """
    fs = set(facet)
    adj = {v: set() for v in facet}
    for e in edges:
        if e[0] in fs and e[1] in fs:
            adj[e[0]].add(e[1])
            adj[e[1]].add(e[0])
    for v in facet:
        check(len(adj[v]) == 2, "facet vertex degree != 2")
    start = facet[0]
    prev, cur = None, start
    cycle = [start]
    while True:
        nxt = [w for w in adj[cur] if w != prev]
        if len(nxt) not in (1, 2):
            raise AssertionError("facet walk not forced")
        if len(nxt) == 2 and prev is not None:
            raise AssertionError("facet walk not forced")
        nxt = nxt[0] if len(nxt) == 1 else sorted(nxt)[0]
        if nxt == start:
            break
        cycle.append(nxt)
        prev, cur = cur, nxt
        if len(cycle) > len(facet):
            raise AssertionError("facet not a simple cycle")
    check(len(cycle) == len(facet), "cycle covers facet")
    return cycle


def check_face_lattice(name, vertices, edges, facets):
    """Basic 3-polytope consistency checks (combinatorial)."""
    V, E, Fc = len(vertices), len(edges), len(facets)
    check(V - E + Fc == 2, name + ": Euler")
    eset = set(frozenset(e) for e in edges)
    check(len(eset) == E, name + ": edges distinct")
    edge_count = {e: 0 for e in eset}
    for facet in facets:
        check(len(facet) in (3, 4), name + ": facet size")
        cyc = facet_cycle(facet, edges)
        check(set(cyc) == set(facet), name + ": cycle = facet")
        for i in range(len(cyc)):
            e = frozenset((cyc[i], cyc[(i + 1) % len(cyc)]))
            check(e in eset, name + ": cycle edge exists")
            edge_count[e] += 1
    for e, cnt in edge_count.items():
        check(cnt == 2, name + ": edge in exactly 2 facets")
    deg = {v: 0 for v in vertices}
    for e in edges:
        deg[e[0]] += 1
        deg[e[1]] += 1
    check(sum(deg.values()) == 2 * E, name + ": degree sum = 2E")
    for v in vertices:
        check(deg[v] >= 3, name + ": vertex degree >= 3")
    return deg


# ------------------------------------------------------------- Part A

def part_a():
    """Complete enumeration of Euler cases for 7-vertex cells."""
    valid = []
    euler_only = []
    for F3 in range(0, 13):
        for F4 in range(0, 13):
            Fc = F3 + F4
            if Fc < 4 or Fc > 12:
                continue
            # incidence: 2E = 3*F3 + 4*F4 (each facet edge in 2 facets)
            if (3 * F3 + 4 * F4) % 2 != 0:
                continue
            E = (3 * F3 + 4 * F4) // 2
            # Euler for V = 7
            if 7 - E + Fc == 2:
                euler_only.append((F3, F4))
                # vertex degree bound: every vertex degree >= 3
                if 2 * E >= 3 * 7:
                    valid.append((F3, F4))
    check(set(euler_only) == {(10, 0), (8, 1), (6, 2), (4, 3), (2, 4),
                              (0, 5)},
          "Part A: Euler+incidence admits exactly 6 cases")
    check(set(valid) == {(10, 0), (8, 1), (6, 2), (4, 3), (2, 4)},
          "Part A: degree bound removes (0,5)")
    # (0,5) is excluded: degree sum 2E = 20 < 21 = 3*V
    check(2 * ((3 * 0 + 4 * 5) // 2) < 3 * 7,
          "Part A: (0,5) violates degree sum")
    # the two types eliminated in Parts B/C sit in cases (2,4) and (4,3)
    check((2, 4) in valid and (4, 3) in valid,
          "Part A: eliminated types are among the Euler cases")
    return {"euler_cases": valid,
            "impossible_0_5": "(0,5) excluded: 2E=20 < 21=3V"}


# ------------------------------------------------------------- Part B

CC_VERTS = ["m", "A", "B", "C", "D", "E", "F"]
CC_EDGES = [("m", "A"), ("m", "B"), ("m", "C"), ("m", "D"),
            ("A", "C"), ("A", "E"), ("B", "D"), ("B", "E"),
            ("C", "F"), ("D", "F"), ("E", "F")]
CC_QUADS = [["m", "A", "B", "E"], ["m", "C", "F", "D"],
            ["A", "C", "E", "F"], ["B", "D", "E", "F"]]
CC_TRIS = [["m", "A", "C"], ["m", "B", "D"]]


def part_b(instances=200):
    """Contracted cube: forced diagonal relations are inconsistent."""
    deg = check_face_lattice("contracted-cube", CC_VERTS, CC_EDGES,
                             CC_QUADS + CC_TRIS)
    check((deg["m"], deg["A"], deg["B"], deg["C"], deg["D"],
           deg["E"], deg["F"]) == (4, 3, 3, 3, 3, 3, 3),
          "Part B: degree sequence (4,3,3,3,3,3,3)")
    # forced diagonal pairings from the edge structure
    diags = {}
    for quad in CC_QUADS:
        cyc = facet_cycle(quad, CC_EDGES)
        diags[frozenset(quad)] = {frozenset((cyc[0], cyc[2])),
                                  frozenset((cyc[1], cyc[3]))}
    check(diags[frozenset(["m", "A", "B", "E"])]
          == {frozenset(("m", "E")), frozenset(("A", "B"))},
          "Part B: quad1 diagonals (m,E),(A,B)")
    check(diags[frozenset(["m", "C", "F", "D"])]
          == {frozenset(("m", "F")), frozenset(("C", "D"))},
          "Part B: quad2 diagonals (m,F),(C,D)")
    check(diags[frozenset(["A", "C", "E", "F"])]
          == {frozenset(("A", "F")), frozenset(("C", "E"))},
          "Part B: quad3 diagonals (A,F),(C,E)")
    check(diags[frozenset(["B", "D", "E", "F"])]
          == {frozenset(("B", "F")), frozenset(("D", "E"))},
          "Part B: quad4 diagonals (B,F),(D,E)")
    # algebra: relations (1),(3),(4) construct E,F,D; (2) iff A=C
    for _ in range(instances):
        m, A, B, C = rand_vec3(), rand_vec3(), rand_vec3(), rand_vec3()
        while A == C:
            C = rand_vec3()
        E = vsub(vadd(A, B), m)          # from (1): m+E = A+B
        F = vsub(vadd(B, C), m)          # from (2) as definition
        D = vsub(vadd(B, C), A)          # from (3)+(4) as derived
        # (1): m+E = A+B
        check(veq(vadd(m, E), vadd(A, B)), "Part B: relation (1)")
        # (3): A+F = C+E
        check(veq(vadd(A, F), vadd(C, E)), "Part B: relation (3)")
        # (4): B+F = D+E
        check(veq(vadd(B, F), vadd(D, E)), "Part B: relation (4)")
        # (2): m+F = C+D  reduces to A = C
        lhs = vsub(vadd(m, F), vadd(C, D))
        check(veq(lhs, vsub(A, C)), "Part B: (2) residual == A-C")
        check(not veq(lhs, (0, 0, 0)), "Part B: (2) fails when A != C")
    # degenerate closure: with A = C all four relations hold (vertices
    # coincide, the type collapses) -- confirming the equivalence
    for _ in range(20):
        m, A, B = rand_vec3(), rand_vec3(), rand_vec3()
        C = A
        E = vsub(vadd(A, B), m)
        F = vsub(vadd(B, C), m)
        D = vsub(vadd(B, C), A)
        check(veq(vadd(m, F), vadd(C, D)), "Part B: (2) holds iff A=C")
    return {"type": "contracted-cube (2,4)",
            "verdict": "impossible: (1)&(3)&(4) force (2) <=> A=C"}


# ------------------------------------------------------------- Part C

BMC_VERTS = ["a", "b", "g", "vab", "vac", "vbc", "phi"]
BMC_EDGES = [("a", "b"), ("a", "g"), ("b", "g"),
             ("a", "vab"), ("b", "vab"),
             ("a", "vac"), ("g", "vac"),
             ("b", "vbc"), ("g", "vbc"),
             ("vab", "phi"), ("vac", "phi"), ("vbc", "phi")]
BMC_TRIS = [["a", "b", "g"], ["b", "g", "vbc"],
            ["a", "g", "vac"], ["a", "b", "vab"]]
BMC_QUADS = [["a", "vab", "phi", "vac"], ["b", "vab", "phi", "vbc"],
             ["g", "vac", "phi", "vbc"]]


def circumcenter(p1, p2, p3, p4):
    """Exact circumcenter of 4 affinely independent integer points."""
    rows = [vsub(p2, p1), vsub(p3, p1), vsub(p4, p1)]
    M = [list(r) for r in rows]
    rhs = [F(norm2(p2) - norm2(p1), 2),
           F(norm2(p3) - norm2(p1), 2),
           F(norm2(p4) - norm2(p1), 2)]
    # solve M o = rhs with Fractions
    A = [[F(M[i][j]) for j in range(3)] + [F(rhs[i])] for i in range(3)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(3):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [x - f * y for x, y in zip(A[r], A[col])]
    o = tuple(A[i][3] for i in range(3))
    return o


def part_c(instances=200):
    """Box minus corner: rectangles force the full box (8 points)."""
    deg = check_face_lattice("box-minus-corner", BMC_VERTS, BMC_EDGES,
                             BMC_TRIS + BMC_QUADS)
    check((deg["a"], deg["b"], deg["g"], deg["vab"], deg["vac"],
           deg["vbc"], deg["phi"]) == (4, 4, 4, 3, 3, 3, 3),
          "Part C: degree sequence (4,4,4,3,3,3,3)")
    # forced diagonal pairings
    diags = {}
    for quad in BMC_QUADS:
        cyc = facet_cycle(quad, BMC_EDGES)
        diags[frozenset(quad)] = {frozenset((cyc[0], cyc[2])),
                                  frozenset((cyc[1], cyc[3]))}
    check(diags[frozenset(["a", "vab", "phi", "vac"])]
          == {frozenset(("a", "phi")), frozenset(("vab", "vac"))},
          "Part C: quad1 diagonals -> R1")
    check(diags[frozenset(["b", "vab", "phi", "vbc"])]
          == {frozenset(("b", "phi")), frozenset(("vab", "vbc"))},
          "Part C: quad2 diagonals -> R2")
    check(diags[frozenset(["g", "vac", "phi", "vbc"])]
          == {frozenset(("g", "phi")), frozenset(("vac", "vbc"))},
          "Part C: quad3 diagonals -> R3")

    # (i)-(vi): box model instances
    for _ in range(instances):
        # pairwise orthogonal integer triple via u, v=(b,-a,0), w=u x v
        while True:
            u = rand_vec3(-5, 5)
            if (u[0], u[1]) != (0, 0):
                break
        v = (u[1], -u[0], 0)
        w = cross(u, v)
        check(dot(u, v) == 0 and dot(u, w) == 0 and dot(v, w) == 0,
              "Part C: u,v,w pairwise orthogonal")
        check(norm2(w) > 0, "Part C: w != 0")
        x = rand_vec3(-6, 6)
        a = vadd(x, u)
        b = vadd(x, v)
        g = vadd(x, w)
        vab = vadd(x, vadd(u, v))
        vac = vadd(x, vadd(u, w))
        vbc = vadd(x, vadd(v, w))
        phi = vadd(x, vadd(u, vadd(v, w)))
        # (i) R1-R3
        check(veq(vadd(a, phi), vadd(vab, vac)), "Part C: R1")
        check(veq(vadd(b, phi), vadd(vab, vbc)), "Part C: R2")
        check(veq(vadd(g, phi), vadd(vac, vbc)), "Part C: R3")
        # (ii) recovery
        x1 = vsub(vadd(vab, vadd(vac, vbc)), vscal(2, phi))
        check(veq(x1, x), "Part C: x = vab+vac+vbc-2*phi")
        # (a+b+g-phi)/2:
        s = vsub(vadd(vadd(a, b), g), phi)
        check(s[0] % 2 == 0 and s[1] % 2 == 0 and s[2] % 2 == 0,
              "Part C: a+b+g-phi even")
        x2 = (s[0] // 2, s[1] // 2, s[2] // 2)
        check(veq(x2, x), "Part C: x = (a+b+g-phi)/2")
        # (iii) rectangle conditions and recovery of u,v,w
        check(veq(vsub(a, x), u), "Part C: u = a-x")
        check(veq(vsub(b, x), v), "Part C: v = b-x")
        check(veq(vsub(g, x), w), "Part C: w = g-x")
        check(veq(vsub(vab, a), v), "Part C: vab-a = v")
        check(veq(vsub(vac, a), w), "Part C: vac-a = w")
        check(dot(vsub(vab, a), vsub(vac, a)) == 0,
              "Part C: quad1 rectangle")
        check(dot(vsub(vab, b), vsub(vbc, b)) == 0,
              "Part C: quad2 rectangle")
        check(dot(vsub(vac, g), vsub(vbc, g)) == 0,
              "Part C: quad3 rectangle")
        # (v) distance-swap identities
        check(norm2(vsub(phi, a)) == norm2(vsub(b, g)),
              "Part C: |phi-a|^2 = |b-g|^2")
        check(norm2(vsub(phi, b)) == norm2(vsub(a, g)),
              "Part C: |phi-b|^2 = |a-g|^2")
        check(norm2(vsub(phi, g)) == norm2(vsub(a, b)),
              "Part C: |phi-g|^2 = |a-b|^2")
        # (vi) cosphericity of the 7 points and x
        o = circumcenter(a, b, g, vab)
        oexp = vadd(x, (F(u[0] + v[0] + w[0], 2),
                        F(u[1] + v[1] + w[1], 2),
                        F(u[2] + v[2] + w[2], 2)))
        check(o == oexp, "Part C: circumcenter = x+(u+v+w)/2")
        R2 = (F(norm2(u) + norm2(v) + norm2(w), 4))
        for p in (a, b, g, vab, vac, vbc, phi, x):
            d = (F(p[0]) - o[0], F(p[1]) - o[1], F(p[2]) - o[2])
            check(d[0] * d[0] + d[1] * d[1] + d[2] * d[2] == R2,
                  "Part C: point on sphere (8 corners incl. x)")
    # (vii) converse: generic a,b,g,phi with parity, R-relations define
    # the nu's; rectangle conditions == pairwise orthogonality identities
    for _ in range(instances):
        a, b, g, t = rand_vec3(), rand_vec3(), rand_vec3(), rand_vec3()
        phi = vsub(vadd(vadd(a, b), g), vscal(2, t))
        # vab = (a+b-g+phi)/2
        vab = vscal(F(1, 2), vadd(vadd(a, b), vsub(phi, g)))
        vac = vscal(F(1, 2), vadd(vadd(a, g), vsub(phi, b)))
        vbc = vscal(F(1, 2), vadd(vadd(b, g), vsub(phi, a)))
        for p in (vab, vac, vbc):
            check(p[0].denominator == 1 and p[1].denominator == 1
                  and p[2].denominator == 1,
                  "Part C: parity gives integral nu")
        vab = (int(vab[0]), int(vab[1]), int(vab[2]))
        vac = (int(vac[0]), int(vac[1]), int(vac[2]))
        vbc = (int(vbc[0]), int(vbc[1]), int(vbc[2]))
        # R1-R3 hold by construction
        check(veq(vadd(a, phi), vadd(vab, vac)), "Part C: conv R1")
        check(veq(vadd(b, phi), vadd(vab, vbc)), "Part C: conv R2")
        check(veq(vadd(g, phi), vadd(vac, vbc)), "Part C: conv R3")
        # x, u, v, w recovery
        x = t
        u = vsub(a, x)
        v = vsub(b, x)
        w = vsub(g, x)
        check(veq(vadd(x, vadd(u, v)), vab), "Part C: conv vab = x+u+v")
        check(veq(vadd(x, vadd(u, w)), vac), "Part C: conv vac = x+u+w")
        check(veq(vadd(x, vadd(v, w)), vbc), "Part C: conv vbc = x+v+w")
        check(veq(vadd(x, vadd(u, vadd(v, w))), phi),
              "Part C: conv phi = x+u+v+w")
        # rectangle conditions are exactly pairwise orthogonality
        c1 = dot(vsub(vab, a), vsub(vac, a))
        c2 = dot(vsub(vab, b), vsub(vbc, b))
        c3 = dot(vsub(vac, g), vsub(vbc, g))
        check(c1 == dot(v, w), "Part C: identity rect1 == <v,w>")
        check(c2 == dot(u, w), "Part C: identity rect2 == <u,w>")
        check(c3 == dot(u, v), "Part C: identity rect3 == <u,v>")
        # so: all three rectangles  <=>  u,v,w pairwise orthogonal
        check((c1 == 0 and c2 == 0 and c3 == 0)
              == (dot(u, v) == 0 and dot(u, w) == 0 and dot(v, w) == 0),
              "Part C: rectangles <=> box orthogonality")
    return {"type": "box-minus-corner (4,3)",
            "verdict": "forces the 8th box corner x on the sphere: "
                       "on-set would have >= 8 points"}


# ------------------------------------------------------- Gram machinery

def mat_inv(G):
    n = len(G)
    A = [[F(G[i][j]) for j in range(n)] + [F(int(i == j)) for j in range(n)]
         for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [x - f * y for x, y in zip(A[r], A[col])]
    return [row[n:] for row in A]


def floor_sqrt_frac(x):
    x = F(x)
    p, q = x.numerator, x.denominator
    return math.isqrt(p * q) // q


def qf(G, u, v):
    n = len(G)
    s = F(0)
    for i in range(n):
        if u[i] == 0:
            continue
        for j in range(n):
            if v[j] == 0 or G[i][j] == 0:
                continue
            s += F(u[i]) * F(G[i][j]) * F(v[j])
    return s


class Lat:
    def __init__(self, name, G):
        self.name = name
        self.G = [[F(x) for x in row] for row in G]
        self.n = len(self.G)
        self.Ginv = mat_inv(self.G)

    def dist2(self, alpha, c):
        d = [F(alpha[i]) - c[i] for i in range(self.n)]
        return qf(self.G, d, d)

    def certified_box(self, c, r2bound):
        tot = 2 * (qf(self.G, c, c) + F(r2bound))
        return [(-floor_sqrt_frac(self.Ginv[i][i] * tot),
                 floor_sqrt_frac(self.Ginv[i][i] * tot))
                for i in range(self.n)]


# ------------------------------------------------------------- Part D

def part_d():
    """Odd-r/2c0 lemma, point-minimality, chord identities."""
    Z3 = Lat("Z3", [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    FCC = Lat("FCC", [[2, 1, 1], [1, 2, 1], [1, 1, 2]])
    PYR = Lat("PYR111", [[1, 0, F(1, 2)], [0, 1, F(1, 2)],
                         [F(1, 2), F(1, 2), F(3, 2)]])
    cube_onset = list(itertools.product((0, 1), repeat=3))
    fcc_onset = [(0, 0, 0), (1, 1, -1), (1, 0, 0), (0, 1, -1),
                 (0, 1, 0), (1, 0, -1)]
    pyr_onset = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)]
    wit = [
        (Z3, [F(1, 2)] * 3, F(3, 4), cube_onset, 8, True),
        (FCC, [F(1, 2), F(1, 2), F(-1, 2)], F(1), fcc_onset, 6, True),
        (PYR, [F(3, 8), F(3, 8), F(1, 4)], F(9, 16), pyr_onset, 5, False),
    ]
    res = []
    for lat, c, R2, onset, r, two_c_in_L in wit:
        c = [F(x) for x in c]
        # on-set on sphere, empty, exact (certified box)
        onset_set = set(onset)
        check(len(onset) == r and len(onset_set) == r, "Part D: size")
        box = lat.certified_box(c, R2)
        for s in onset:
            check(lat.dist2(s, c) == R2, "Part D: on sphere")
        for alpha in itertools.product(*(range(lo, hi + 1)
                                          for lo, hi in box)):
            d2 = lat.dist2(alpha, c)
            check(d2 >= R2, "Part D: emptiness")
            if d2 == R2:
                check(alpha in onset_set, "Part D: exact on-set")
        # point-minimality of the cell (P inside closed ball)
        # [same enumeration: all lattice points with |p-c| <= R are the
        #  on-set, and P = conv(on-set) lies in the closed ball]
        # 2*c0 in L ?
        two_c = [2 * x for x in c]
        in_L = all(x.denominator == 1 for x in two_c)
        check(in_L == two_c_in_L, "Part D: 2c0 membership as expected")
        if in_L:
            # reflection p -> 2c0 - p preserves L and the on-set,
            # fixed-point-free (c0 not in L by emptiness) => r even
            refl = {}
            for s in onset:
                img = tuple(int(2 * c[i]) - s[i] for i in range(lat.n))
                check(img in onset_set, "Part D: reflection closes on-set")
                refl[s] = img
            for s, img in refl.items():
                check(img != s, "Part D: reflection fixed-point-free")
            check(r % 2 == 0, "Part D: 2c0 in L => r even")
        else:
            check(r % 2 == 1, "Part D: 2c0 not in L consistent with odd r")
        # mod-2 distinctness (chord argument: same class => midpoint of
        # the chord is a lattice point strictly inside the sphere)
        for p, q in itertools.combinations(onset, 2):
            d = [p[i] - q[i] for i in range(lat.n)]
            check(any(x % 2 != 0 for x in d),
                  "Part D: on-set distinct mod 2L")
        res.append({"witness": lat.name, "r": r,
                    "2c0_in_L": in_L, "r_even": (r % 2 == 0)})
    # chord-midpoint identity on random equal-norm pairs
    for _ in range(200):
        d = rand_vec3(-6, 6)
        while norm2(d) == 0:
            d = rand_vec3(-6, 6)
        # e: independent vector with the same norm (sign flips/permutation)
        perm = [(d[0], d[1], d[2]), (d[1], d[2], d[0]), (d[2], d[0], d[1])]
        sgn = [(x, -y, -z) for x, y, z in perm] + perm
        e = sgn[rng_next() % len(sgn)]
        check(norm2(e) == norm2(d), "Part D: |e| = |d|")
        c = rand_vec3(-9, 9)
        R2 = F(norm2(d))
        p = vadd(c, d)
        q = vadd(c, e)
        m = (F(p[0] + q[0], 2), F(p[1] + q[1], 2), F(p[2] + q[2], 2))
        lhs = ((m[0] - c[0]) ** 2 + (m[1] - c[1]) ** 2
               + (m[2] - c[2]) ** 2)
        rhs = R2 - F(norm2(vsub(p, q)), 4)
        check(lhs == rhs, "Part D: chord-midpoint identity")
    return res


# ------------------------------------------------------------------ main

def main():
    report = {"kit": "lat3-no7-partial", "date": "2026-12-15",
              "arithmetic": "Fraction-only, no floats",
              "determinism": "single fixed-seed 64-bit LCG"}
    report["part_a_euler_cases"] = part_a()
    report["part_b_contracted_cube"] = part_b()
    report["part_c_box_minus_corner"] = part_c()
    report["part_d_structural_lemmas"] = part_d()
    report["totals"] = {"checks": CHECKS, "failures": 0}
    print("NO7PARTIAL_OK checks=%d failures=0" % CHECKS)
    print(json.dumps(report, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
