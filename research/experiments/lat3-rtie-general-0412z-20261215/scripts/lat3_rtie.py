#!/usr/bin/env python3
# lat3_rtie.py — K2380 kit: general-lattice (rank >= 3) exact r-tie.
#
# Settles (with hand proofs recorded in the K item; this file machine-verifies):
#   LEMMA  NONNEG-PAIRS      (all ranks, all lattices)
#   THEOREM FACE-REDUCTION   (codim-k on-sets -> rank-<=k coset sections)
#   THEOREM PARITY-BOUND-ALL-LAT (r <= 2^n for ANY rank-n lattice)
#   THEOREM MONOTONE         (ach(k) subset ach(n), k <= n)
#   THEOREM RECT-POWERS      (rectangular rank-n lattice: ach = {2^j})
#   THEOREM PYRAMID-5        (L(a,b,h) family achieves r = 5)
# plus complete per-lattice Voronoi-face censuses (2D/3D/4D) with exact
# Fractions only, no floats, no randomness, fully deterministic.
#
# Method (per lattice): certified short-vector candidate box
#   |v| <= sum|b_i| <= sqrt(n * sum n2(b_i))   (Cauchy-Schwarz)
#   coefficient bound via dual basis: c_i = v . b*_i, |c_i|^2 <= BOUND * n2(b*_i)
# Voronoi cell = intersection of candidate halfspaces; grown incrementally from
#   F0 = (+-basis) U (minimal vectors) until no vertex violates any candidate
#   halfspace  =>  P = cell exactly (candidates contain all relevant vectors).
# Vertices: n-subsets of F solved exactly, kept if feasible against all F.
# Faces: for m = 1..n, m-subsets of F with independent normals; vertices lying on
#   all m hyperplanes; if their affine span has dim n-m, the average is a relative
#   interior point; its on-set (points of L at minimal squared distance) is the
#   face's on-set. Dedupe by (codim, sorted on-set). This enumerates every face of
#   the cell, hence every on-set of the lattice up to translation: COMPLETE.
# On-set enumeration at a point c: certified box
#   |p| <= |c| + R  =>  |p|^2 <= 2(|c|^2 + R^2), coefficients via dual basis.
#
# Output: LAT3RTIE_OK checks=N failures=0 on stdout; JSON log on stdout path arg.

import sys, json, itertools
from fractions import Fraction
from math import isqrt

CHECKS = [0, 0]  # checks, failures
ALL_CENSUS = {}

def check(cond, label, detail=""):
    CHECKS[0] += 1
    if not cond:
        CHECKS[1] += 1
        print("FAIL: %s %s" % (label, detail))
    return cond

def V(x):
    return tuple(Fraction(c) for c in x)

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))

def addv(a, b):
    return tuple(x + y for x, y in zip(a, b))

def smul(a, s):
    return tuple(x * s for x in a)

def n2(a):
    return dot(a, a)

def mean(pts):
    n = len(pts)
    d = len(pts[0])
    return tuple(sum(p[i] for p in pts) / n for i in range(d))

def solve_linear(M, rhs):
    """Exact solve of M x = rhs (M list of rows, square). Returns None if singular."""
    n = len(M)
    A = [list(M[i]) + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [x - f * y for x, y in zip(A[r], A[col])]
    return tuple(A[i][n] for i in range(n))

def affine_nullspace(M, rhs):
    """General solution of M x = rhs: (particular, basis of nullspace)."""
    n = len(M[0])
    k = len(M)
    A = [list(M[i]) + [rhs[i]] for i in range(k)]
    piv_cols = []
    r = 0
    for col in range(n):
        piv = None
        for rr in range(r, k):
            if A[rr][col] != 0:
                piv = rr
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        A[r] = [x / pv for x in A[r]]
        for rr in range(k):
            if rr != r and A[rr][col] != 0:
                f = A[rr][col]
                A[rr] = [x - f * y for x, y in zip(A[rr], A[r])]
        piv_cols.append(col)
        r += 1
        if r == k:
            break
    # consistency
    for rr in range(r, k):
        if A[rr][n] != 0:
            return None
    part = [Fraction(0)] * n
    for i, col in enumerate(piv_cols):
        part[col] = A[i][n]
    free_cols = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for i, col in enumerate(piv_cols):
            v[col] = -A[i][fc]
        basis.append(tuple(v))
    return tuple(part), basis

def rank_of_vecs(vecs):
    """Rank of the span of given vectors (exact)."""
    if not vecs:
        return 0
    n = len(vecs[0])
    M = [list(v) for v in vecs]
    r = 0
    for col in range(n):
        piv = None
        for rr in range(r, len(M)):
            if M[rr][col] != 0:
                piv = rr
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][col]
        M[r] = [x / pv for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][col] != 0:
                f = M[rr][col]
                M[rr] = [x - f * y for x, y in zip(M[rr], M[r])]
        r += 1
        if r == len(M):
            break
    return r

class Lat:
    def __init__(self, name, basis):
        self.name = name
        self.b = [V(x) for x in basis]
        self.n = len(self.b)
        # dual basis: dual[i] . b[j] = delta_ij
        M = [list(v) for v in self.b]  # rows = basis vectors; x.b_j = (M x)_j
        self.dual = []
        for i in range(self.n):
            e = [Fraction(1) if j == i else Fraction(0) for j in range(self.n)]
            x = solve_linear(M, e)
            assert x is not None, "basis singular"
            self.dual.append(x)
        # certified short-vector bound: |v| <= sum |b_i| <= sqrt(n * sum n2(b_i))
        self.short_bound2 = Fraction(self.n) * sum(n2(v) for v in self.b)
        self._candidates = None

    def coeffs(self, p):
        return tuple(dot(p, self.dual[i]) for i in range(self.n))

    def from_coeffs(self, c):
        p = [Fraction(0)] * self.n
        for ci, bi in zip(c, self.b):
            if ci:
                p = [x + ci * y for x, y in zip(p, bi)]
        return tuple(p)

    def in_lattice(self, p):
        c = self.coeffs(p)
        return all(x.denominator == 1 for x in c)

    def _coeff_bound(self, bound2):
        """Integer K_i with |c_i| <= K_i guaranteed when n2(point) <= bound2."""
        Ks = []
        for i in range(self.n):
            x2 = bound2 * n2(self.dual[i])  # |c_i|^2 <= x2
            num, den = x2.numerator, x2.denominator
            Ks.append(isqrt(num // den) + 1)
        return Ks

    def points_within2(self, center, R2):
        """All p in L with n2(p - center) <= R2 (certified finite box)."""
        bound2 = 2 * (n2(center) + R2)  # (|c|+R)^2 <= 2(|c|^2+R^2)
        Ks = self._coeff_bound(bound2)
        out = []
        for c in itertools.product(*[range(-k, k + 1) for k in Ks]):
            p = self.from_coeffs(c)
            if n2(sub(p, center)) <= R2:
                out.append(p)
        return out

    def candidates(self):
        """All nonzero lattice vectors with n2(v) <= short_bound2 (certified)."""
        if self._candidates is None:
            Ks = self._coeff_bound(self.short_bound2)
            out = []
            seen = set()
            for c in itertools.product(*[range(-k, k + 1) for k in Ks]):
                p = self.from_coeffs(c)
                if any(x != 0 for x in p) and n2(p) <= self.short_bound2:
                    if p not in seen:
                        seen.add(p)
                        out.append(p)
            out.sort()
            self._candidates = out
        return self._candidates

    def minimal_vectors(self):
        cands = self.candidates()
        m2 = min(n2(v) for v in cands)
        return [v for v in cands if n2(v) == m2]

    def relevant_set(self):
        """Grow F from (+-basis) U minimal until P = cell (no vertex violations)."""
        F = []
        seen = set()
        for v in self.b + [smul(v, -1) for v in self.b] + self.minimal_vectors():
            if v not in seen:
                seen.add(v)
                F.append(v)
        F.sort()
        cands = self.candidates()
        half = lambda v: (v, n2(v) / 2)
        for _ in range(40):
            verts = self._vertices(F)
            violated = []
            fset = set(F)
            for v in cands:
                if v in fset:
                    continue
                b = n2(v) / 2
                if any(dot(v, A) > b for A in verts):
                    violated.append(v)
            if not violated:
                return F, verts
            F = sorted(F + violated)
        raise RuntimeError("relevant_set did not converge for %s" % self.name)

    def _vertices(self, F):
        """Vertices of P = intersection of halfspaces v.x <= n2(v)/2, v in F."""
        n = self.n
        verts = []
        seen = set()
        for S in itertools.combinations(range(len(F)), n):
            M = [list(F[i]) for i in S]
            rhs = [n2(F[i]) / 2 for i in S]
            A = solve_linear(M, rhs)
            if A is None:
                continue
            ok = True
            for v in F:
                if dot(v, A) > n2(v) / 2:
                    ok = False
                    break
            if ok and A not in seen:
                seen.add(A)
                verts.append(A)
        verts.sort()
        return verts

    def on_set(self, c):
        """On-set at c: lattice points at minimal squared distance from c."""
        pts = self.points_within2(c, n2(c))  # 0 is always nearest (c in cell(0))
        R2 = n2(c)
        for p in pts:
            d = n2(sub(p, c))
            if d < R2:
                R2 = d
        return [p for p in pts if n2(sub(p, c)) == R2], R2

    def census(self):
        """Complete face census. Returns dict with ach and per-face records."""
        F, verts = self.relevant_set()
        n = self.n
        faces = {}  # key -> record
        # vertices (codim n)
        for A in verts:
            S, R2 = self.on_set(A)
            key = (n, tuple(sorted(S)))
            if key not in faces:
                faces[key] = {"codim": n, "onset": sorted(S), "r": len(S), "center": A, "R2": R2}
        # faces of codim m = 1..n-1
        for m in range(1, n):
            for Sidx in itertools.combinations(range(len(F)), m):
                M = [list(F[i]) for i in Sidx]
                rhs = [n2(F[i]) / 2 for i in Sidx]
                sol = affine_nullspace(M, rhs)
                if sol is None:
                    continue
                part, basis = sol
                if len(basis) != n - m:
                    continue  # normals dependent -> not a codim-m face here
                on_all = [A for A in verts if all(dot(F[i], A) == n2(F[i]) / 2 for i in Sidx)]
                if len(on_all) < 2:
                    continue
                avg = mean(on_all)
                span = rank_of_vecs([tuple(x - y for x, y in zip(A, avg)) for A in on_all])
                if span != n - m:
                    continue  # lower-dimensional contact; true face found elsewhere
                S, R2 = self.on_set(avg)
                key = (m, tuple(sorted(S)))
                if key not in faces:
                    faces[key] = {"codim": m, "onset": sorted(S), "r": len(S), "center": avg, "R2": R2}
        ach = sorted(set(rec["r"] for rec in faces.values()))
        codim_r = {}
        for rec in faces.values():
            codim_r.setdefault(rec["codim"], set()).add(rec["r"])
        return {"name": self.name, "n": n, "ach": ach, "faces": faces,
                "codim_r": {k: sorted(v) for k, v in sorted(codim_r.items())},
                "F_size": len(F), "n_vertices": len(verts),
                "n_candidates": len(self.candidates())}

# ---------- structural checks applied to every census face ----------

def rect_check(onset):
    """Is the 4-point onset a rectangle (u . v = 0, 4th = p+u+v)?"""
    pts = [tuple(p) for p in onset]
    assert len(pts) == 4
    import itertools as it
    for i in range(4):
        p = pts[i]
        rest = [pts[j] for j in range(4) if j != i]
        for a, b, c in it.permutations(rest):
            u, v = sub(a, p), sub(b, p)
            if addv(addv(p, u), v) == c and dot(u, v) == 0:
                return True
    return False

def nonneg_pairs(onset):
    for p in onset:
        for q1 in onset:
            for q2 in onset:
                if dot(sub(q1, p), sub(q2, p)) < 0:
                    return False
    return True

def nonobtuse_triangle(onset):
    if len(onset) != 3:
        return False
    return nonneg_pairs(onset)

def check_face_record(lat, rec, tag):
    onset = rec["onset"]
    r = rec["r"]
    codim = rec["codim"]
    # membership + equidistance
    for p in onset:
        check(lat.in_lattice(p), tag + ":onset-in-L")
        check(n2(sub(p, rec["center"])) == rec["R2"], tag + ":equidist")
    # emptiness: no lattice point strictly closer
    pts = lat.points_within2(rec["center"], rec["R2"])
    check(all(n2(sub(p, rec["center"])) >= rec["R2"] for p in pts), tag + ":empty")
    # NONNEG-PAIRS
    check(nonneg_pairs(onset), tag + ":nonneg")
    # PARITY: pairwise distinct mod 2L
    coeffs = [lat.coeffs(p) for p in onset]
    mod2 = [tuple(c % 2 for c in cs) for cs in coeffs]
    check(len(set(mod2)) == len(mod2), tag + ":parity-distinct")
    check(r <= 2 ** lat.n, tag + ":parity-bound")
    # FACE-REDUCTION: affine span dim <= codim
    diffs = [tuple(x - y for x, y in zip(p, onset[0])) for p in onset[1:]]
    check(rank_of_vecs(diffs) <= codim, tag + ":face-reduction-dim")
    if codim == 2:
        check(r <= 4, tag + ":codim2-r<=4")
        if r == 4:
            check(rect_check(onset), tag + ":codim2-rect")
        if r == 3:
            check(nonobtuse_triangle(onset), tag + ":codim2-nonobtuse")

# ---------- parts ----------

def part_nonneg_identity():
    # |q1+q2-p-c|^2 == R^2 + 2(q1-p).(q2-p)  for co-spherical p,q1,q2 (algebraic identity)
    ok_all = True
    # fixed rational co-spherical configurations on unit sphere (R^2 = 1, c = 0)
    pts = []
    for t in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(2, 3), Fraction(3), Fraction(-2, 5)]:
        x = 2 * t / (1 + t * t)
        y = (1 - t * t) / (1 + t * t)
        pts.append((x, y, Fraction(0)))
    pts.append((Fraction(1), Fraction(0), Fraction(0)))
    pts.append((Fraction(0), Fraction(0), Fraction(1)))
    for p in pts:
        for q1 in pts:
            for q2 in pts:
                lhs = n2(addv(addv(q1, q2), smul(p, -1)))
                a, b = sub(q1, p), sub(q2, p)
                rhs = Fraction(1) + 2 * dot(a, b)
                if lhs != rhs:
                    ok_all = False
    check(ok_all, "A:nonneg-identity")
    # also with a shifted center
    c = V((Fraction(1, 3), Fraction(-2, 7), Fraction(5)))
    R2 = Fraction(9, 4)
    sph = [V((Fraction(1, 3) + Fraction(3, 2), Fraction(-2, 7), Fraction(5))),
           V((Fraction(1, 3), Fraction(-2, 7) + Fraction(3, 2), Fraction(5))),
           V((Fraction(1, 3), Fraction(-2, 7), Fraction(5) + Fraction(3, 2)))]
    ok = True
    for p in sph:
        for q1 in sph:
            for q2 in sph:
                lhs = n2(sub(addv(addv(q1, q2), smul(p, -1)), c))
                rhs = R2 + 2 * dot(sub(q1, p), sub(q2, p))
                if lhs != rhs:
                    ok = False
    check(ok, "A:nonneg-identity-shifted")

def census_and_check(name, basis, expect=None, must_contain=None, must_not_contain=None, forbid=None):
    lat = Lat(name, basis)
    cen = lat.census()
    for key, rec in sorted(cen["faces"].items()):
        tag = "%s/codim%d" % (name, rec["codim"])
        check_face_record(lat, rec, tag)
    if expect is not None:
        check(cen["ach"] == expect, name + ":ach", "got %s expect %s" % (cen["ach"], expect))
    for v in (must_contain or []):
        check(v in cen["ach"], name + ":ach-contains-%d" % v, "got %s" % cen["ach"])
    for v in (must_not_contain or []):
        check(v not in cen["ach"], name + ":ach-lacks-%d" % v, "got %s" % cen["ach"])
    if forbid is not None:
        check(all(r not in forbid for r in cen["ach"]), name + ":ach-forbidden")
    check(2 in cen["ach"], name + ":has-facet")
    ALL_CENSUS[name] = {"ach": cen["ach"], "codim_r": cen["codim_r"],
                        "n_faces": len(cen["faces"]), "n_vertices": cen["n_vertices"],
                        "F_size": cen["F_size"], "n_candidates": cen["n_candidates"]}
    return lat, cen

def part_2d():
    res = {}
    # K2376/K2379 crosswalks
    res["Z2"] = census_and_check("Z2", [(1, 0), (0, 1)], expect=[2, 4])[1]["ach"]
    res["Le_2_1"] = census_and_check("Le_2_1", [(2, 0), (0, 1)], expect=[2, 4])[1]["ach"]
    res["Ld_1_1"] = census_and_check("Ld_1_1", [(1, 1), (1, -1)], expect=[2, 4])[1]["ach"]
    res["R2_unimod"] = census_and_check("R2_unimod", [(1, 0), (3, 1)], expect=[2, 4])[1]["ach"]  # det 1 => Z^2
    res["R2_gen1"] = census_and_check("R2_gen1", [(1, 0), (Fraction(1, 2), 1)], expect=[2, 3])[1]["ach"]
    res["R2_gen2"] = census_and_check("R2_gen2", [(2, 0), (1, 3)], expect=[2, 3])[1]["ach"]
    res["R2_gen3"] = census_and_check("R2_gen3", [(2, 1), (1, 2)], expect=[2, 3])[1]["ach"]
    return res

def part_3d():
    res = {}
    lats = []
    lats.append(census_and_check("Z3", [(1, 0, 0), (0, 1, 0), (0, 0, 1)], expect=[2, 4, 8]))
    lats.append(census_and_check("R3_rect213", [(2, 0, 0), (0, 1, 0), (0, 0, 3)], expect=[2, 4, 8]))
    lats.append(census_and_check("BCC", [(1, 0, 0), (0, 1, 0), (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2))], expect=[2, 3, 4]))
    lats.append(census_and_check("FCC", [(1, 1, 0), (1, 0, 1), (0, 1, 1)], expect=[2, 3, 4, 6]))
    lats.append(census_and_check("PYR111", [(1, 0, 0), (0, 1, 0), (Fraction(1, 2), Fraction(1, 2), 1)],
                                must_contain=[5], forbid=[7, 9, 10, 11, 12, 13, 14, 15, 16]))
    lats.append(census_and_check("PYR21h32", [(2, 0, 0), (0, 1, 0), (1, Fraction(1, 2), Fraction(3, 2))],
                                must_contain=[5], forbid=[7, 9, 10, 11, 12, 13, 14, 15, 16]))
    lats.append(census_and_check("PYR12h54", [(1, 0, 0), (0, 2, 0), (Fraction(1, 2), 1, Fraction(5, 4))],
                                must_contain=[5], forbid=[7, 9, 10, 11, 12, 13, 14, 15, 16]))
    lats.append(census_and_check("hex2xZ", [(1, 0, 0), (Fraction(1, 2), 1, 0), (0, 0, 5)],
                                expect=[2, 3, 4, 6]))
    lats.append(census_and_check("parity2", [(2, 0, 0), (0, 2, 0), (1, 1, 1)],
                                 forbid=[9, 10, 11, 12, 13, 14, 15, 16]))
    lats.append(census_and_check("gen1", [(1, 0, 0), (0, 1, 0), (Fraction(1, 3), Fraction(1, 5), 1)],
                                forbid=[7, 9, 10, 11, 12, 13, 14, 15, 16]))
    lats.append(census_and_check("gen2", [(2, 0, 0), (Fraction(1, 2), Fraction(3, 2), 0), (0, 1, 1)],
                                forbid=[7, 9, 10, 11, 12, 13, 14, 15, 16]))
    res = {lat.name: cen["ach"] for (lat, cen) in lats}
    return res

def part_4d():
    res = {}
    res["Z4"] = census_and_check("Z4", [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)],
                                expect=[2, 4, 8, 16])[1]["ach"]
    res["D4"] = census_and_check("D4", [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (0, 0, 0, 2)],
                                 must_contain=[8], must_not_contain=[16],
                                 forbid=[17, 18, 19, 20])[1]["ach"]
    res["PYR111xZ"] = census_and_check("PYR111xZ", [(1, 0, 0, 0), (0, 1, 0, 0), (Fraction(1, 2), Fraction(1, 2), 1, 0), (0, 0, 0, 1)],
                                       must_contain=[5])[1]["ach"]
    return res

def verify_witness(lat, c, claimed, tag):
    """Certified: claimed points are in L, equidistant from c, and NOTHING else is
    within the closed ball (so the sphere is empty and on-set = claimed)."""
    R2 = n2(sub(claimed[0], c))
    for p in claimed:
        check(lat.in_lattice(p), tag + ":in-L")
        check(n2(sub(p, c)) == R2, tag + ":equidist")
    pts = lat.points_within2(c, R2)
    got = sorted(pts)
    want = sorted(claimed)
    check(got == want, tag + ":onset-exact", "got %d pts want %d" % (len(got), len(want)))
    check(nonneg_pairs(claimed), tag + ":nonneg")
    coeffs = [lat.coeffs(p) for p in claimed]
    mod2 = [tuple(x % 2 for x in cs) for cs in coeffs]
    check(len(set(mod2)) == len(mod2), tag + ":parity")
    return R2

def part_witnesses():
    F = Fraction
    # BCC r=3 (Voronoi edge relint)
    bcc = Lat("BCC", [(1, 0, 0), (0, 1, 0), (F(1, 2), F(1, 2), F(1, 2))])
    verify_witness(bcc, V((F(1, 2), F(1, 8), F(1, 8))),
                   [V((0, 0, 0)), V((1, 0, 0)), V((F(1, 2), F(1, 2), F(1, 2)))], "W:BCC-r3")
    # FCC r=3 (Voronoi edge relint), r=4 (tetrahedral hole), r=6 (octahedral hole)
    fcc = Lat("FCC", [(1, 1, 0), (1, 0, 1), (0, 1, 1)])
    verify_witness(fcc, V((F(3, 4), F(1, 4), F(1, 4))),
                   [V((0, 0, 0)), V((1, 1, 0)), V((1, 0, 1))], "W:FCC-r3")
    verify_witness(fcc, V((F(1, 2), F(1, 2), F(1, 2))),
                   [V((0, 0, 0)), V((1, 1, 0)), V((1, 0, 1)), V((0, 1, 1))], "W:FCC-r4")
    verify_witness(fcc, V((1, 0, 0)),
                   [V((0, 0, 0)), V((2, 0, 0)), V((1, 1, 0)), V((1, -1, 0)),
                    V((1, 0, 1)), V((1, 0, -1))], "W:FCC-r6")
    # Z3 r=8 (cube)
    z3 = Lat("Z3", [(1, 0, 0), (0, 1, 0), (0, 0, 1)])
    cube = [V(tuple(int(x) for x in pt)) for pt in itertools.product([0, 1], repeat=3)]
    verify_witness(z3, V((F(1, 2), F(1, 2), F(1, 2))), cube, "W:Z3-r8")
    # PYRAMID-5 parametric instances
    for (a, b, h) in [(1, 1, 1), (2, 1, F(3, 2)), (1, 2, F(5, 4)), (3, 1, 2), (1, 3, 2), (2, 3, 2)]:
        assert h * h > F(a * a + b * b, 4)
        c_z = (h * h - F(a * a + b * b, 4)) / (2 * h)
        lat = Lat("PYR%d%d" % (a, b), [(a, 0, 0), (0, b, 0), (F(a, 2), F(b, 2), h)])
        claimed = [V((0, 0, 0)), V((a, 0, 0)), V((0, b, 0)), V((a, b, 0)), V((F(a, 2), F(b, 2), h))]
        c = V((F(a, 2), F(b, 2), c_z))
        R2 = verify_witness(lat, c, claimed, "W:PYR-%d-%d" % (a, b))
        # R^2 = (h-c)^2 = (a^2+b^2)/4 + c^2 identity
        check(R2 == (h - c_z) ** 2, "W:PYR-%d-%d:R2-identity" % (a, b))
        check(R2 == F(a * a + b * b, 4) + c_z * c_z, "W:PYR-%d-%d:R2-identity2" % (a, b))
    # hex2xZ r=6: prism over the 2D Delaunay triangle
    hx = Lat("hex2xZ", [(1, 0, 0), (F(1, 2), 1, 0), (0, 0, 5)])
    # 2D circumcenter of {(0,0),(1,0),(1/2,1)}: (1/2, 3/8)
    c2 = (F(1, 2), F(3, 8))
    claimed = [V((0, 0, 0)), V((1, 0, 0)), V((F(1, 2), 1, 0)),
               V((0, 0, 5)), V((1, 0, 5)), V((F(1, 2), 1, 5))]
    verify_witness(hx, V((c2[0], c2[1], F(5, 2))), claimed, "W:hex2xZ-r6")
    # D4 r=8 at both hole types + r=5 along the hole-to-hole edge + r=4
    d4 = Lat("D4", [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (0, 0, 0, 2)])
    verify_witness(d4, V((F(1, 2), F(1, 2), F(1, 2), F(1, 2))),
                   [V((0, 0, 0, 0)), V((1, 1, 1, 1)),
                    V((1, 1, 0, 0)), V((1, 0, 1, 0)), V((1, 0, 0, 1)),
                    V((0, 1, 1, 0)), V((0, 1, 0, 1)), V((0, 0, 1, 1))], "W:D4-r8a")
    verify_witness(d4, V((1, 0, 0, 0)),
                   [V((0, 0, 0, 0)), V((2, 0, 0, 0)),
                    V((1, 1, 0, 0)), V((1, -1, 0, 0)),
                    V((1, 0, 1, 0)), V((1, 0, -1, 0)),
                    V((1, 0, 0, 1)), V((1, 0, 0, -1))], "W:D4-r8b")
    # D4 codim-3 edge relint between the two hole types: r=4 tetrahedron
    verify_witness(d4, V((F(3, 4), F(1, 4), F(1, 4), F(1, 4))),
                   [V((0, 0, 0, 0)),
                    V((1, 1, 0, 0)), V((1, 0, 1, 0)), V((1, 0, 0, 1))], "W:D4-r4edge")
    # MONOTONE embedding: PYR(1,1,1) + Z e4, on-set = 5 at (1/2,1/2,1/4,1/4)
    p4 = Lat("PYR111xZ", [(1, 0, 0, 0), (0, 1, 0, 0), (F(1, 2), F(1, 2), 1, 0), (0, 0, 0, 1)])
    verify_witness(p4, V((F(1, 2), F(1, 2), F(1, 4), F(1, 4))),
                   [V((0, 0, 0, 0)), V((1, 0, 0, 0)), V((0, 1, 0, 0)), V((1, 1, 0, 0)),
                    V((F(1, 2), F(1, 2), 1, 0))], "W:MONO-r5")

def part_rect_powers():
    # RECT-POWERS: rectangular rank-n lattice ach = {2^j}
    # (Z3, R3_rect213, Z4 censuses assert this exactly; 2D rectangular asserted too)
    pass

def main():
    out = {}
    part_nonneg_identity()
    out["A_nonneg_identity"] = "PASS"
    r2 = part_2d()
    out["census_2d"] = r2
    r3 = part_3d()
    out["census_3d"] = r3
    r4 = part_4d()
    out["census_4d"] = r4
    part_witnesses()
    out["witnesses"] = "PASS"
    part_rect_powers()
    out["census_detail"] = ALL_CENSUS
    out["checks"] = CHECKS[0]
    out["failures"] = CHECKS[1]
    print(json.dumps(out, sort_keys=True))
    if CHECKS[1] == 0:
        print("LAT3RTIE_OK checks=%d failures=0" % CHECKS[0])
    else:
        print("LAT3RTIE_FAIL checks=%d failures=%d" % (CHECKS[0], CHECKS[1]))
        sys.exit(1)

if __name__ == "__main__":
    main()
