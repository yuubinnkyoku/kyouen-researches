#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
L-TYPE-ACH3 kit: conditional complete determination of rank-3 achievable
on-set sizes  ach(3) = {2,3,4,5,6,8}  via the classical 5-L-type
classification of rank-3 lattices.

EXTERNAL PREMISE (cited, NOT re-proved here):
  Voronoi's second classification (L-types): every rank-3 lattice's Delaunay
  subdivision is combinatorially isomorphic to that of one of exactly five
  model lattices; within one L-type the subdivision combinatorics - hence
  the multiset of on-set sizes of empty spheres - is constant.
  Classical references: G. F. Voronoi (1908/09); Fedorov's five 3-dimensional
  parallelohedra (1885). Modern reference: Dutour Sikiric, Garber,
  Schurmann, Waldmann, "The complete classification of five-dimensional
  Dirichlet-Voronoi polyhedra of translational lattices",
  arXiv:1507.00238, Acta Cryst. A72 (2016) 673-683 (L-types of Delaunay
  subdivisions; in every dimension the L-type determines and is determined
  by the combinatorial type of the Dirichlet-Voronoi polyhedron).

SELF-CONTAINED CONTENT verified by this kit (hand proofs in the item):
  (L1) ONSET-FACE reduction: for any point c, the on-set S(c) equals the set
       of owners of Voronoi cells containing c; S is constant on the
       relative interior of each tiling face; every tiling face is a
       translate of a face of the Voronoi cell P of 0; hence the census of
       on-set sizes over all faces of P is the complete ach(L).
  (L2) certification: candidate box |v|^2 <= 3*sum|b_i|^2 covers all
       relevant vectors (relevant |v| <= 2*rho <= sum|b_i| <= sqrt(3*sum));
       growth terminates when all vertices satisfy all candidates, at which
       point P = intersection of all candidate halfspaces = the true cell.
  (L3) on-set box |alpha_i|^2 <= 4*|x|^2*Ginv[i][i] covers all lattice
       points at distance <= |x| from x; emptiness is certified by the
       same sweep.

MACHINE-VERIFIED HERE, per lattice:
  * complete Voronoi cell (exact Fraction arithmetic, no floats),
  * complete face enumeration (facets / edges / vertices),
  * on-set at relative-interior points of EVERY face, with certificates
    (emptiness, owner-membership x-p in P, relint-constancy, PARITY
    mod 2L, r <= 8, NONNEG-PAIRS, parallelogram 4-faces),
  * f-vector + facet polygon signature (identifies the parallelohedron),
    facet central symmetry, Euler V-E+F=2,
  * Delaunay cells at each vertex of P: exact hull facets, (r, F3, F4),
    Euler of the cell, no 7-vertex cell,
  * edge/facet on-sets are faces of the adjacent cells (duality),
  * per-lattice ach(L) compared with the per-type table,
  * extra lattices (PYR family, rectangular, 8 deterministic pseudo-random
    rational lattices) classified by signature; ach checked per type.

stdlib only; no floats; deterministic (fixed LCG); no network; no timestamps.
"""
import json
import os
import sys
from fractions import Fraction as F

# ---------------------------------------------------------------- utilities

def fl(f):
    """floor of a Fraction"""
    return f.numerator // f.denominator

def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])

def scl(a, s):
    return (a[0] * s, a[1] * s, a[2] * s)

def n2(a):
    return dot(a, a)

def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])

def solve3(A, b):
    """Solve 3x3 system with Fraction entries; None if singular."""
    M = [list(A[i]) + [b[i]] for i in range(3)]
    piv = []
    r = 0
    for c in range(3):
        p = None
        for i in range(r, 3):
            if M[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(3):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [v - f * w for v, w in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    if r < 3:
        return None
    x = [F(0), F(0), F(0)]
    for i, c in enumerate(piv):
        x[c] = M[i][3]
    return tuple(x)

def rank_of(vecs):
    A = [list(v) for v in vecs]
    r = 0
    for c in range(3):
        p = None
        for i in range(r, len(A)):
            if A[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][c]
        A[r] = [v / pv for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [v - f * w for v, w in zip(A[i], A[r])]
        r += 1
    return r

def affine_rank(pts):
    if not pts:
        return -1
    if len(pts) == 1:
        return 0
    return rank_of([sub(p, pts[0]) for p in pts[1:]])

def inv3(G):
    det = (G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1])
           - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
           + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
    if det == 0:
        return None
    cof = [[F(0)] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows = [r for r in range(3) if r != i]
            cols = [c for c in range(3) if c != j]
            m = [[G[rows[0]][cols[0]], G[rows[0]][cols[1]]],
                 [G[rows[1]][cols[0]], G[rows[1]][cols[1]]]]
            cof[i][j] = ((-1) ** (i + j)) * (m[0][0] * m[1][1] - m[0][1] * m[1][0])
    # inverse = cof^T / det
    return [[cof[j][i] / det for j in range(3)] for i in range(3)]

class LCG:
    def __init__(self, seed):
        self.s = seed % (1 << 31)

    def next(self):
        self.s = (self.s * 1103515245 + 12345) % (1 << 31)
        return self.s >> 15  # top bits

# ---------------------------------------------------------------- checking

CHECK_N = [0]
CHECK_FAIL = [0]
FAILURES = []

def check(cond, label):
    CHECK_N[0] += 1
    if not cond:
        CHECK_FAIL[0] += 1
        FAILURES.append(label)
        print("FAIL: " + label)

# ---------------------------------------------------------------- lattice

class Lat:
    def __init__(self, name, B):
        self.name = name
        self.B = []
        den = 1
        for v in B:
            row = []
            for x in v:
                fx = F(x)
                row.append(fx)
                den = den * fx.denominator // _gcd(den, fx.denominator)
            self.B.append(tuple(row))
        self.D = den  # D*B integer
        self.SB = [tuple(x * den for x in v) for v in self.B]
        self.G = [[dot(self.B[i], self.B[j]) for j in range(3)] for i in range(3)]
        self.Ginv = inv3(self.G)
        if self.Ginv is None:
            raise ValueError("singular basis for " + name)

    def vec(self, alpha):
        return (alpha[0] * self.B[0][0] + alpha[1] * self.B[1][0] + alpha[2] * self.B[2][0],
                alpha[0] * self.B[0][1] + alpha[1] * self.B[1][1] + alpha[2] * self.B[2][1],
                alpha[0] * self.B[0][2] + alpha[1] * self.B[1][2] + alpha[2] * self.B[2][2])

    def vec_int(self, alpha):
        """alpha . SB (integer vector = D * alpha.B)"""
        return (alpha[0] * self.SB[0][0] + alpha[1] * self.SB[1][0] + alpha[2] * self.SB[2][0],
                alpha[0] * self.SB[0][1] + alpha[1] * self.SB[1][1] + alpha[2] * self.SB[2][1],
                alpha[0] * self.SB[0][2] + alpha[1] * self.SB[1][2] + alpha[2] * self.SB[2][2])

    def coeffs(self, p):
        rhs = [dot(p, self.B[i]) for i in range(3)]
        return solve3(self.G, rhs)

    def has(self, p):
        a = self.coeffs(p)
        return a is not None and all(c.denominator == 1 for c in a)

    # -------------------------------------------------- candidates & cell

    def candidates(self):
        """All lattice points v with |v|^2 <= 3*sum|b_i|^2 (certified to
        include every Voronoi-relevant vector)."""
        bound2 = F(3) * sum(n2(b) for b in self.B)
        # integer comparison target: |alpha.SB|^2 <= D^2 * bound2
        tgt = bound2 * (self.D * self.D)
        tnum, tden = tgt.numerator, tgt.denominator
        box = []
        for i in range(3):
            m = bound2 * self.Ginv[i][i]
            box.append(fl(m))
        cand = []
        for a0 in range(-box[0], box[0] + 1):
            for a1 in range(-box[1], box[1] + 1):
                for a2 in range(-box[2], box[2] + 1):
                    if a0 == 0 and a1 == 0 and a2 == 0:
                        continue
                    v = self.vec_int((a0, a1, a2))
                    if n2(v) * tden <= tnum:
                        cand.append(v)
        cand.sort(key=lambda v: (n2(v), v))
        return cand, bound2

    def vertices(self, active):
        out = {}
        n = len(active)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    A = [active[i][0], active[j][0], active[k][0]]
                    if rank_of(A) < 3:
                        continue
                    rhs = [active[i][1], active[j][1], active[k][1]]
                    x = solve3(A, rhs)
                    if x is None:
                        continue
                    ok = True
                    for (w, h) in active:
                        if dot(x, w) > h:
                            ok = False
                            break
                    if ok:
                        out[x] = True
        return sorted(out.keys())

    def cell(self):
        """Grow the Voronoi cell; returns (active, verts, cand, bound2).
        active: list of (v, h) with v integer-scaled lattice vector
        (coordinates in D-scaled space? no: v is a true-coordinate
        Fraction-free integer vector only if D=1... careful: vec_int
        returns D-scaled coords. We keep ALL halfspace data in TRUE
        coordinates as Fractions for solving; candidates are stored as
        true-coordinate Fraction tuples."""
        cand_int, bound2 = self.candidates()
        cand = [tuple(F(x, self.D) for x in v) for v in cand_int]
        hs = {}
        for v in cand:
            hs[v] = n2(v) / 2
        active = []

        def add(v):
            for (w, _h) in active:
                if w == v:
                    return
            active.append((v, hs[v]))

        for b in self.B:
            for s in (1, -1):
                add(tuple(s * x for x in b))
        guard = 0
        while True:
            guard += 1
            if guard > 10000:
                raise RuntimeError("growth did not terminate for " + self.name)
            verts = self.vertices(active)
            bad = None
            for v in cand:
                h = hs[v]
                for x in verts:
                    if dot(x, v) > h:
                        bad = v
                        break
                if bad is not None:
                    break
            if bad is None:
                break
            add(bad)
        verts = self.vertices(active)
        return active, verts, cand, bound2

    # -------------------------------------------------- on-set

    def onset(self, x, cand_hs):
        """On-set of the empty sphere centered at x (x in the cell of 0).
        Returns (sorted points, R2, min_d2). Integer fast path."""
        R2 = n2(x)
        check(R2 >= 0, "onset: R2>=0 (" + self.name + ")")
        # M = lcm of denominators of x coords and R2
        M = 1
        for c in x:
            M = M * c.denominator // _gcd(M, c.denominator)
        M = M * R2.denominator // _gcd(M, R2.denominator)
        K = self.D * M
        xK = (x[0] * K, x[1] * K, x[2] * K)
        if not all(c.denominator == 1 for c in xK):
            # K must clear denominators of x
            check(False, "onset: K clears x denominators (" + self.name + ")")
            return None, R2, None
        rhs = R2 * K * K
        SBM = [tuple(s * M for s in row) for row in self.SB]
        box = []
        for i in range(3):
            m = 4 * R2 * self.Ginv[i][i]
            box.append(fl(m))
        pts = []
        mn = None
        xK = tuple(int(c) for c in xK)
        rhs = int(rhs)
        for a0 in range(-box[0], box[0] + 1):
            for a1 in range(-box[1], box[1] + 1):
                for a2 in range(-box[2], box[2] + 1):
                    q0 = a0 * SBM[0][0] + a1 * SBM[1][0] + a2 * SBM[2][0] - xK[0]
                    q1 = a0 * SBM[0][1] + a1 * SBM[1][1] + a2 * SBM[2][1] - xK[1]
                    q2 = a0 * SBM[0][2] + a1 * SBM[1][2] + a2 * SBM[2][2] - xK[2]
                    d2 = q0 * q0 + q1 * q1 + q2 * q2
                    if mn is None or d2 < mn:
                        mn = d2
                    if d2 == rhs:
                        p = self.vec((a0, a1, a2))
                        pts.append(p)
        return sorted(pts), R2, F(mn, K * K)

    # -------------------------------------------------- census

    def census(self):
        active, verts, cand, bound2 = self.cell()
        cand_hs = [(v, n2(v) / 2) for v in cand]
        # certification: every vertex satisfies every candidate halfspace
        okall = True
        for x in verts:
            for (v, h) in cand_hs:
                if dot(x, v) > h:
                    okall = False
        check(okall, "cert: all vertices satisfy all candidates (" + self.name + ")")
        check(len(verts) >= 4 and affine_rank(verts) == 3,
              "P full-dimensional (" + self.name + ")")

        # facets
        facets = []
        for (v, h) in active:
            tight = [x for x in verts if dot(x, v) == h]
            if len(tight) >= 3 and affine_rank(tight) == 2:
                facets.append((v, h, tight))
        # edges
        edge_map = {}
        n = len(active)
        for i in range(n):
            for j in range(i + 1, n):
                v1, h1 = active[i]
                v2, h2 = active[j]
                if rank_of([v1, v2]) < 2:
                    continue
                both = [x for x in verts if dot(x, v1) == h1 and dot(x, v2) == h2]
                if len(both) >= 2:
                    check(len(both) == 2,
                          "edge has exactly 2 vertices (" + self.name + ")")
                    d = cross(v1, v2)
                    both.sort(key=lambda x: dot(x, d))
                    # canonicalize endpoint order: the direction d depends on
                    # (v1, v2), so the same edge can otherwise be inserted
                    # under both (u, w) and (w, u) and counted twice.
                    u, w = both[0], both[-1]
                    key = (u, w) if u <= w else (w, u)
                    edge_map[key] = True
        edges = sorted(edge_map.keys())

        # f-vector and Euler
        f0, f1, f2 = len(verts), len(edges), len(facets)
        check(f0 - f1 + f2 == 2, "Euler V-E+F=2 (" + self.name + ")")
        # facet polygon sizes + central symmetry
        fsig = []
        for (v, h, tight) in facets:
            fsig.append(len(tight))
            cen = scl(avg(tight), 2)
            tset = set(tight)
            sym = all(sub(cen, u) in tset for u in tight)
            check(sym, "facet centrally symmetric (" + self.name + ")")
        fsig.sort()

        # on-set census over all faces
        ach = set()
        sizes_by_kind = {"facet": [], "edge": [], "vertex": []}
        cell_types = {}
        witness = {}

        def process_face(kind, samples, min_k, exact_k, tag):
            sets = []
            R2s = []
            for x in samples:
                pts, R2, mn = self.onset(x, cand_hs)
                check(pts is not None and mn == R2,
                      "emptiness: min distance == R2 (" + self.name + " " + tag + ")")
                check(pts is not None,
                      "onset nonempty (" + self.name + " " + tag + ")")
                check((F(0), F(0), F(0)) in pts,
                      "0 in onset (" + self.name + " " + tag + ")")
                sets.append(tuple(pts))
                R2s.append(R2)
            same = all(s == sets[0] for s in sets[1:])
            check(same, "relint constancy (" + self.name + " " + tag + ")")
            S = list(sets[0])
            k = len(S)
            if exact_k is not None:
                check(k == exact_k,
                      "onset size == %d for %s (%s %s)" % (exact_k, kind, self.name, tag))
            else:
                check(k >= min_k,
                      "onset size >= %d for %s (%s %s)" % (min_k, kind, self.name, tag))
            check(k <= 8, "r <= 8 (PARITY-BOUND) (" + self.name + " " + tag + ")")
            # owner membership: x - p in P for all p in S
            x = samples[0]
            okm = True
            for p in S:
                y = sub(x, p)
                for (v, h) in cand_hs:
                    if dot(y, v) > h:
                        okm = False
                        break
                if not okm:
                    break
            check(okm, "owners: x-p in P for all on-points (" + self.name + " " + tag + ")")
            # PARITY: pairwise distinct mod 2L
            okp = True
            for i in range(len(S)):
                for j in range(i + 1, len(S)):
                    dif = sub(S[i], S[j])
                    a = self.coeffs(dif)
                    if a is None or any(c.denominator != 1 for c in a):
                        okp = False
                        break
                    if all(int(c) % 2 == 0 for c in a):
                        okp = False
                        break
                if not okp:
                    break
            check(okp, "PARITY mod 2L distinct (" + self.name + " " + tag + ")")
            # NONNEG-PAIRS: (q1-p).(q2-p) >= 0 for all distinct triples
            okn = True
            for i in range(len(S)):
                for j in range(len(S)):
                    for l in range(len(S)):
                        if i == j or i == l or j == l:
                            continue
                        if dot(sub(S[j], S[i]), sub(S[l], S[i])) < 0:
                            okn = False
            check(okn, "NONNEG-PAIRS (" + self.name + " " + tag + ")")
            if k == 4 and kind == "edge":
                # 2-face with 4 vertices is a rectangle (K2380 CODIM2-CLASSIFY)
                a, b, c, d = S
                okq = (add(a, c) == add(b, d)) or (add(a, b) == add(c, d)) \
                    or (add(a, d) == add(b, c))
                check(okq, "4-point 2-face is a parallelogram (" + self.name + " " + tag + ")")
            if k == 4 and kind == "vertex":
                # a 4-vertex Delaunay cell is a tetrahedron (3-dimensional)
                check(affine_rank(S) == 3,
                      "4-vertex cell is 3-dimensional (" + self.name + " " + tag + ")")
            if k >= 2:
                ach.add(k)
                sizes_by_kind[kind].append(k)
                if k not in witness:
                    witness[k] = {"kind": kind, "x": samples[0], "onset": S,
                                 "R2": R2s[0]}
            return S

        # interior of P
        x0 = avg(verts)
        pts, R2, mn = self.onset(x0, cand_hs)
        check(mn == R2, "interior emptiness (" + self.name + ")")
        check(len(pts) == 1 and pts[0] == (F(0), F(0), F(0)),
              "interior onset == {0} (" + self.name + ")")

        # facets (exactly 2 cells)
        for idx, (v, h, tight) in enumerate(facets):
            samples = [avg(tight), wavg(tight, list(range(1, len(tight) + 1))),
                      wavg(tight, list(range(len(tight), 0, -1)))]
            process_face("facet", samples, 2, 2, "f%d" % idx)

        # edges (>= 3 cells)
        for idx, (a, b) in enumerate(edges):
            m1 = scl(add(a, b), F(1, 2))
            m2 = add(scl(a, F(3, 4)), scl(b, F(1, 4)))
            m3 = add(scl(a, F(1, 4)), scl(b, F(3, 4)))
            process_face("edge", [m1, m2, m3], 3, None, "e%d" % idx)

        # vertices (>= 4 cells) -> Delaunay cells
        for idx, x in enumerate(verts):
            S = process_face("vertex", [x], 4, None, "v%d" % idx)
            # hull facets of the cell conv(S)
            hf = hull_facets(S)
            F3 = sum(1 for f in hf if len(f) == 3)
            F4 = sum(1 for f in hf if len(f) == 4)
            check(all(len(f) in (3, 4) for f in hf),
                  "cell faces are triangles/rectangles (" + self.name + " v%d)" % idx)
            check(len(hf) == F3 + F4, "cell face count (" + self.name + " v%d)" % idx)
            E = F(3 * F3 + 4 * F4, 2)
            check(E.denominator == 1, "cell 2E=3F3+4F4 integral (" + self.name + ")")
            check(len(S) - int(E) + F3 + F4 == 2,
                  "cell Euler (" + self.name + " v%d)" % idx)
            key = (len(S), F3, F4)
            cell_types[key] = cell_types.get(key, 0) + 1
            check(len(S) != 7, "no 7-vertex Delaunay cell (" + self.name + ")")
            # every on-point is a hull vertex (sphere strict convexity)
            vset = set()
            for f in hf:
                vset |= set(f)
            check(vset == set(S),
                  "all on-points are hull vertices (" + self.name + " v%d)" % idx)

        # duality: each edge on-set is a face of the adjacent cells
        for (a, b) in edges:
            m = scl(add(a, b), F(1, 2))
            pts, R2, mn = self.onset(m, cand_hs)
            Sa = self.onset(a, cand_hs)[0]
            Sb = self.onset(b, cand_hs)[0]
            check(set(pts) <= set(Sa) and set(pts) <= set(Sb),
                  "edge onset subset of adjacent cells (" + self.name + ")")
            fa = hull_facets(Sa)
            fb = hull_facets(Sb)
            check(frozenset(pts) in [frozenset(f) for f in fa] and
                  frozenset(pts) in [frozenset(f) for f in fb],
                  "edge onset is a cell face of both adjacent cells (" + self.name + ")")

        # facet on-sets {0,v} are inside adjacent vertex on-sets
        for (v, h, tight) in facets:
            for x in tight:
                pts, R2, mn = self.onset(x, cand_hs)
                check(v in pts,
                      "facet owner in adjacent cell onset (" + self.name + ")")

        return {
            "name": self.name,
            "basis": [[str(c) for c in row] for row in self.B],
            "f_vector": [f0, f1, f2],
            "facet_sizes": fsig,
            "relevant_count": len(facets),
            "ach": sorted(ach),
            "onset_size_hist": {k: sorted(sizes_by_kind[k]) for k in sizes_by_kind},
            "cell_types": sorted([[list(t), c] for t, c in cell_types.items()]),
            "witness": {str(k): fmt_w(w) for k, w in sorted(witness.items())},
        }


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def avg(pts):
    n = F(len(pts))
    return (sum(p[0] for p in pts) / n,
            sum(p[1] for p in pts) / n,
            sum(p[2] for p in pts) / n)

def wavg(pts, ws):
    tw = F(sum(ws))
    return (sum(F(w) * p[0] for w, p in zip(ws, pts)) / tw,
            sum(F(w) * p[1] for w, p in zip(ws, pts)) / tw,
            sum(F(w) * p[2] for w, p in zip(ws, pts)) / tw)

def hull_facets(S):
    """Facets (vertex sets) of the hull of <=8 points, exact."""
    m = len(S)
    facets = {}
    for i in range(m):
        for j in range(i + 1, m):
            for k in range(j + 1, m):
                p1, p2, p3 = S[i], S[j], S[k]
                if affine_rank([p1, p2, p3]) < 2:
                    continue
                nv = cross(sub(p2, p1), sub(p3, p1))
                rest = [dot(nv, sub(q, p1)) for q in S]
                if all(v <= 0 for v in rest) or all(v >= 0 for v in rest):
                    on = tuple(sorted(q for q in S if dot(nv, sub(q, p1)) == 0))
                    facets[on] = True
    return sorted(facets.keys())

def fmt_pt(p):
    return [str(c) for c in p]

def fmt_w(w):
    return {"kind": w["kind"], "x": fmt_pt(w["x"]),
            "onset": [fmt_pt(p) for p in w["onset"]], "R2": str(w["R2"])}

# ---------------------------------------------------------------- main

TYPE_SIG = {
    "A": ((8, 12, 6), [4, 4, 4, 4, 4, 4]),
    "B": ((12, 18, 8), [4, 4, 4, 4, 4, 4, 6, 6]),
    "C": ((14, 24, 12), [4] * 12),
    "D": ((18, 28, 12), [4] * 8 + [6] * 4),
    "E": ((24, 36, 14), [4] * 6 + [6] * 8),
}
TYPE_ACH = {
    "A": [2, 4, 8],
    "B": [2, 3, 4, 6],
    "C": [2, 3, 4, 6],
    "D": [2, 3, 4, 5],
    "E": [2, 3, 4],
}
TYPE_CELLS = {
    "A": [[8, 0, 6]],
    "B": [[6, 2, 3]],
    "C": [[4, 4, 0], [6, 8, 0]],
    "D": [[4, 4, 0], [5, 4, 1]],
    "E": [[4, 4, 0]],
}

def sig_of(res):
    return (tuple(res["f_vector"]), list(res["facet_sizes"]))

def main():
    out = {"kit": "L-TYPE-ACH3", "lattices": [], "notes": []}

    half = F(1, 2)
    reps = [
        ("Z3", "A", [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
        ("HEXR", "B", [[1, 0, 0], [half, 1, 0], [0, 0, 3]]),
        ("FCC", "C", [[1, 1, 0], [1, 0, 1], [0, 1, 1]]),
        ("PYR", "D", [[1, 0, 0], [0, 1, 0], [half, half, 1]]),
        ("BCC", "E", [[1, 0, 0], [0, 1, 0], [half, half, half]]),
    ]
    extras = [
        ("PYR(2,1,3/2)", "D", [[2, 0, 0], [0, 1, 0], [1, half, F(3, 2)]]),
        ("PYR(1,2,5/4)", "D", [[1, 0, 0], [0, 2, 0], [half, 1, F(5, 4)]]),
        ("RECT(2,1,3)", "A", [[2, 0, 0], [0, 1, 0], [0, 0, 3]]),
    ]

    def run_lat(name, typ, B):
        lat = Lat(name, B)
        res = lat.census()
        res["type"] = typ
        # signature identifies the classical parallelohedron type
        check(sig_of(res) == TYPE_SIG[typ],
              "signature == type %s (%s)" % (typ, name))
        check(res["ach"] == TYPE_ACH[typ],
              "ach == type table %s (%s)" % (typ, name))
        got_types = sorted(tuple(c[0]) for c in res["cell_types"])
        want_types = sorted(tuple(c) for c in TYPE_CELLS[typ])
        check(got_types == want_types,
              "cell types == %s (%s)" % (typ, name))
        total_cells = sum(c[1] for c in res["cell_types"])
        check(total_cells == res["f_vector"][0],
              "cell count == #vertices of P (%s)" % name)
        check(7 not in res["ach"], "7 not in ach (%s)" % name)
        print("%-14s type %s  f=%s  ach=%s  cells=%s" %
              (name, typ, res["f_vector"], res["ach"], res["cell_types"]))
        return res

    for (name, typ, B) in reps:
        out["lattices"].append(run_lat(name, typ, B))
    for (name, typ, B) in extras:
        out["lattices"].append(run_lat(name, typ, B))

    # deterministic pseudo-random rational lattices
    # guards (deterministic, disclosed): entries in {-2..2}/{1,2},
    # Ginv diagonal <= 16, candidate box product <= 200000 - skipped
    # samples are recorded in notes and do not weaken any claim (the
    # random section is an empirical test of the cited classification,
    # not part of the representative census).
    rng = LCG(202612150644)
    made = 0
    tries = 0
    while made < 8 and tries < 2000:
        tries += 1
        d = 1 + rng.next() % 2
        B = []
        for i in range(3):
            row = []
            for j in range(3):
                row.append(F((rng.next() % 5) - 2, d))
            B.append(row)
        if rank_of([tuple(r) for r in B]) < 3:
            continue
        lat = Lat("RND%d" % (made + 1), B)
        if max(lat.Ginv[i][i] for i in range(3)) > 16:
            out["notes"].append("RND try skipped: Ginv too large")
            continue
        bound2 = F(3) * sum(n2(b) for b in lat.B)
        boxprod = 1
        for i in range(3):
            b_i = fl(bound2 * lat.Ginv[i][i])
            boxprod *= 2 * b_i + 1
        if boxprod > 200000:
            out["notes"].append("RND try skipped: candidate box too large")
            continue
        res = lat.census()
        sig = sig_of(res)
        typ = None
        for t, s in TYPE_SIG.items():
            if sig == s:
                typ = t
                break
        check(typ is not None,
              "random lattice signature in the 5 classical types (RND%d)" % (made + 1))
        if typ is None:
            out["notes"].append("RND%d: signature %s NOT among the 5 types" %
                                (made + 1, sig))
            out["lattices"].append(res)
            made += 1
            continue
        check(res["ach"] == TYPE_ACH[typ],
              "random lattice ach == type table %s (RND%d)" % (typ, made + 1))
        check(7 not in res["ach"], "7 not in ach (RND%d)" % (made + 1))
        res["type"] = typ or "?"
        print("%-14s type %s  f=%s  ach=%s" %
              (res["name"], typ, res["f_vector"], res["ach"]))
        out["lattices"].append(res)
        made += 1
    check(made == 8, "8 random lattices censused")

    # global statements over the five representatives
    rep_ach = set()
    for res in out["lattices"]:
        if res["name"] in [r[0] for r in reps]:
            rep_ach |= set(res["ach"])
    check(rep_ach == {2, 3, 4, 5, 6, 8},
          "union of 5 representatives' ach == {2,3,4,5,6,8}")
    check(7 not in rep_ach, "7 not achievable in any of the 5 L-types")
    for res in out["lattices"]:
        check(set(res["ach"]) <= rep_ach,
              "ach of every censused lattice inside the 5-type union (%s)" % res["name"])

    # witnesses for each value
    wit = {}
    for res in out["lattices"]:
        for k, w in res["witness"].items():
            wit.setdefault(int(k), {"lattice": res["name"], **w})
    out["witnesses"] = {str(k): wit[k] for k in sorted(wit)}
    for k in sorted(wit):
        w = wit[k]
        print("witness r=%d: %s %s center=%s onset=%d points" %
              (k, w["lattice"], w["kind"], w["x"], len(w["onset"])))

    out["checks"] = CHECK_N[0]
    out["failures"] = CHECK_FAIL[0]
    out["failure_labels"] = FAILURES[:50]
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "ltype-ach3-log.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks=%d failures=%d" % (CHECK_N[0], CHECK_FAIL[0]))
    if CHECK_FAIL[0] == 0:
        print("LATTYPEACH_OK checks=%d failures=0" % CHECK_N[0])
    else:
        print("LATTYPEACH_FAIL")
        sys.exit(1)

if __name__ == "__main__":
    main()
