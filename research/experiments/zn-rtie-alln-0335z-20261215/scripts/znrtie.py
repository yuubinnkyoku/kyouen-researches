#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K2377 kit: R-TIE-ZN-ALLN -- exact r-tie classification over Z^n for
ALL n >= 1 (universal theorem, hand proof; this kit machine-checks
the instances n<=4 exhaustively on rational center grids, n=5 on
strata representatives + full on-set census, and k-cube circumsphere
witnesses up to n=6).

THEOREM (hand proof; see K item K2377):
  CELL-NEC: an empty sphere through 0 with center c satisfies
  |c_j| <= 1/2 for every j (if c_j > 1/2 then e_j is strictly
  inside; if c_j < -1/2 then -e_j is strictly inside).
  DECOMP: if |c_j| <= 1/2 for all j then for every p in Z^n:
      |p-c|^2 - |c|^2 = sum_j (p_j^2 - 2 p_j c_j) >= 0,
  and the j-th term vanishes iff p_j = 0 (when |c_j| < 1/2) or
  p_j in {0, eps_j} (when c_j = eps_j/2).  Hence the sphere is
  EMPTY and its on-set is exactly the vertex set of the axis unit
  k-cube {p: p_j in {0,eps_j} for j in S, p_j = 0 else}, where
  S = {j: |c_j| = 1/2}, k = |S|, r = 2^k.
  R-TIE-ZN-ALLN: achievable r over Z^n (r >= 2) = {2^k: 1<=k<=n};
  every exact r-tie on-set is an axis unit k-cube; the center family
  of a fixed on-set is the open (n-k)-cube
  {c: c_j = eps_j/2 (j in S), |c_j| < 1/2 (j not in S)}.
  COROLLARIES: r=2 iff axis unit pair (FOURTH independent proof of
  the K2374/K2375 main theorem, TIEDIR(Z^n) = 2n); r = 2^n iff unit
  n-cube (PARITY-BOUND equality case characterized); K2376(a)
  conjecture proven for all n; K2374's admissible band (-1/2,1/2)
  is the free-coordinate range; the circumsphere (free coords 0) is
  the minimal-R witness with R^2 = k/4 (K2375 COR-THALES-ONLY
  consistency).

Exact integer arithmetic only (centers on a 1/6 grid, per-
coordinate term table, scale 6), no float, no randomness,
deterministic.
"""

import json
import sys
from fractions import Fraction

checks = 0
failures = 0
fail_labels = []


def ok(cond, label):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        fail_labels.append(label)
        print("FAIL: " + label)


# ---------- scaled exact arithmetic ----------
# centers c_j = k_j / 6 with k_j in [-3, 3]  (so |c_j| <= 1/2).
# |p - c|^2 - |c|^2 = sum_j (p_j^2 - 2 p_j c_j)
#                  = (1/3) * sum_j p_j * (3 p_j - k_j).
# TERM[pj+3][kj+3] = pj*(3*pj-kj)  for pj in [-3,3], kj in [-3,3].

TERM = [[p * (3 * p - k) for k in range(-3, 4)] for p in range(-3, 4)]


def term(pj, kj):
    return TERM[pj + 3][kj + 3]


def gridvals():
    return range(-3, 4)


def box(n):
    """all lattice points p with coords in [-2,2]^n (on-points and
    inside points of any empty sphere through 0 satisfy |p| <=
    2R <= sqrt(n) <= sqrt(6) < 3, so |p_j| <= 2)."""
    if n == 0:
        yield ()
        return
    for rest in box(n - 1):
        for x in (-2, -1, 0, 1, 2):
            yield (x,) + rest


def F(p, k):
    return sum(term(pj, kj) for pj, kj in zip(p, k))


def predicted_on(k):
    """vertex set of the axis unit cube: p_j in {0, eps_j} where
    k_j = eps_j*3, else p_j = 0."""
    n = len(k)
    S = [j for j in range(n) if abs(k[j]) == 3]
    verts = [tuple(0 for _ in range(n))]
    for j in S:
        eps = 1 if k[j] > 0 else -1
        verts = [v + (0,) if False else v for v in verts]
        newv = []
        for v in verts:
            w = list(v)
            w[j] = 0
            newv.append(tuple(w))
            w[j] = eps
            newv.append(tuple(w))
        verts = newv
    return sorted(verts), len(S)


def sweep(nd, kvals):
    """all centers k in kvals^nd: verify on-set == predicted cube
    vertices, sphere empty (F >= 0 on the box), r = 2^|S|, and
    0 in the on-set.  Returns (census: dict r -> set of on-sets,
    rset: set of observed r, cnt: local check count)."""
    census = {}
    rset = set()
    cnt = 0
    allp = list(box(nd))
    for k in centers(kvals, nd):
        on = sorted(p for p in allp if F(p, k) == 0)
        pred, ks = predicted_on(k)
        ok(on == pred, "sweep n=%d k=%s onset" % (nd, k))
        ok(all(F(p, k) > 0 for p in allp if F(p, k) != 0),
           "sweep n=%d k=%s empty" % (nd, k))
        ok((0,) * nd in set(on), "sweep n=%d k=%s zero-on" % (nd, k))
        r = len(on)
        ok(r == 2 ** ks, "sweep n=%d k=%s r=2^|S|" % (nd, k))
        rset.add(r)
        census.setdefault(r, set()).add(tuple(on))
        cnt += 4
    return census, rset, cnt


def centers(kvals, n):
    if n == 0:
        yield ()
        return
    for rest in centers(kvals, n - 1):
        for x in kvals:
            yield (x,) + rest


# ---------- parts ----------

def part_a():
    """Term lemma (per-coordinate nonnegativity + equality mask),
    on two independent scales (1/6 and 1/12)."""
    n = 0
    # scale 1/6: T(p,k) = p*(3p-k) >= 0 for |k| <= 3, equality iff
    # p == 0, or (k == 3 and p == 1), or (k == -3 and p == -1).
    for p in range(-3, 4):
        for k in gridvals():
            t = term(p, k)
            eq = (p == 0) or (k == 3 and p == 1) or (k == -3 and p == -1)
            ok(t >= 0, "A: term nonneg p=%d k=%d (%d)" % (p, k, t))
            ok((t == 0) == eq, "A: term zero-mask p=%d k=%d" % (p, k))
            n += 2
    # scale 1/12 corroboration: c = k/12, |k| <= 6:
    # p^2 - 2 p c = (6p^2 - p k)/6 = U/6, U = p*(6p-k) >= 0,
    # equality iff p == 0 or (k == 6 and p == 1) or (k == -6 and p == -1).
    for p in range(-3, 4):
        for k in range(-6, 7):
            u = p * (6 * p - k)
            eq = (p == 0) or (k == 6 and p == 1) or (k == -6 and p == -1)
            ok(u >= 0, "A: term12 nonneg p=%d k=%d (%d)" % (p, k, u))
            ok((u == 0) == eq, "A: term12 zero-mask p=%d k=%d" % (p, k))
            n += 2
    return n


def part_b():
    """CELL-NEC: |c_j| > 1/2 forces sign(c_j) e_j strictly inside."""
    n = 0
    # exact: |e_j - c|^2 - |c|^2 = 1 - 2 c_j < 0 iff c_j > 1/2.
    for kj4 in (3, 4):  # c_j = kj4/4 in {3/4, 1}
        ok(4 - 2 * kj4 < 0, "B: e_inside kj4=%d" % kj4)
        ok(-4 + 2 * kj4 > 0, "B: -e_inside kj4=%d" % kj4)
        n += 2
    # full-center instances (Fractions): min over box < 0
    for ndim in (2, 3, 4):
        for pos in range(ndim):
            c = [Fraction(0)] * ndim
            c[pos] = Fraction(3, 4)
            c[(pos + 1) % ndim] = Fraction(1, 3)
            best = None
            for p in box(ndim):
                d = sum((Fraction(p[j]) - c[j]) ** 2 for j in range(ndim))
                if best is None or d < best:
                    best = d
            R2 = sum(x * x for x in c)
            ok(best < R2, "B: inside point n=%d pos=%d" % (ndim, pos))
            n += 1
    return n


def expected_census(n):
    """distinct on-sets per r, over ALL centers in the closed
    Voronoi cube: r = 2^k on-sets = axis unit k-cubes having 0 as
    a vertex: choose S (k coords) * signs."""
    cens = {}
    for S in range(0, n + 1):
        r = 2 ** S
        s = set()
        import itertools
        for coords in itertools.combinations(range(n), S):
            for signs in itertools.product((1, -1), repeat=S):
                k = [0] * n
                for j, sg in zip(coords, signs):
                    k[j] = 3 * sg
                on, _ = predicted_on(tuple(k))
                s.add(tuple(on))
        cens[r] = s
    return cens


def part_c():
    """Full-grid classification sweeps n=1..4 (1/6 grid over the
    closed Voronoi cube) + n=5 strata representatives (coords in
    {-1/2, 0, 1/2}: every face stratum hit exactly once)."""
    n = 0
    for ndim, kvals, tag in ((1, gridvals(), "full"),
                             (2, gridvals(), "full"),
                             (3, gridvals(), "full"),
                             (4, gridvals(), "full"),
                             (5, (-3, 0, 3), "strata")):
        cens, rset, ns = sweep(ndim, kvals)
        n += ns
        exp = expected_census(ndim)
        ok(rset == set(2 ** k for k in range(0, ndim + 1)),
           "C: n=%d %s rset = {1,2,...,2^n} (%s)" % (ndim, tag, sorted(rset)))
        ok(set(r for r in rset if r >= 2) ==
           set(2 ** k for k in range(1, ndim + 1)),
           "C: n=%d %s tie-rset = {2,...,2^n}" % (ndim, tag))
        n += 2
        for r, s in cens.items():
            ok(s == exp[r],
               "C: n=%d %s census r=%d (%d vs %d)" %
               (ndim, tag, r, len(s), len(exp[r])))
            n += 1
        # census sizes: r=2^k -> C(n,k)*2^k
        import itertools  # noqa
        import math
        for k in range(0, ndim + 1):
            want = math.comb(ndim, k) * (2 ** k)
            got = len(cens.get(2 ** k, set()))
            ok(got == want, "C: n=%d %s |census r=2^k| k=%d (%d vs %d)"
               % (ndim, tag, k, got, want))
            n += 1
    return n


def part_d():
    """k-cube circumsphere witnesses up to n=6 (empty, exact on-count
    2^k, on-set = cube vertices) + COR-THALES-MIN (R^2 = k/4 +
    sum free c_j^2, minimized at the circumsphere) + K2374 band
    crosswalk (axis-pair family, endpoints = squares)."""
    n = 0
    # witnesses: c = (1/2 on first k coords, 0 elsewhere)
    for ndim in (5, 6):
        for k in range(1, ndim + 1):
            kk = tuple(3 if j < k else 0 for j in range(ndim))
            allp = list(box(ndim))
            on = sorted(p for p in allp if F(p, kk) == 0)
            pred, ks = predicted_on(kk)
            ok(on == pred, "D: witness n=%d k=%d onset" % (ndim, k))
            ok(all(F(p, kk) > 0 for p in allp if F(p, kk) != 0),
               "D: witness n=%d k=%d empty" % (ndim, k))
            ok(len(on) == 2 ** k and ks == k,
               "D: witness n=%d k=%d count" % (ndim, k))
            n += 3
    # COR-THALES-MIN: family of the k=2 square on-set in n=4,
    # S = coords {0,1}, eps = +: R^2 = 1/2 + t^2 + u^2.
    for t6 in range(-2, 3):
        for u6 in range(-2, 3):
            c = (Fraction(1, 2), Fraction(1, 2),
                 Fraction(t6, 6), Fraction(u6, 6))
            R2 = sum(x * x for x in c)
            ok(R2 >= Fraction(1, 2), "D: thetasmin R2 t=%d u=%d" % (t6, u6))
            ok((R2 == Fraction(1, 2)) == (t6 == 0 and u6 == 0),
               "D: thetasmin eq t=%d u=%d" % (t6, u6))
            # on-set stability across the open family
            allp = list(box(4))
            kk = (3, 3, t6, u6)
            on = sorted(p for p in allp if F(p, kk) == 0)
            ok(on == [(0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0)],
               "D: square family onset t=%d u=%d" % (t6, u6))
            n += 3
    # K2374 band crosswalk: pair {0, e1} in Z^2, centers (1/2, t):
    # on-set == {0,e1} for |t| < 1/2, squares at t = +-1/2.
    for t6 in range(-3, 4):
        kk = (3, t6)
        allp = list(box(2))
        on = sorted(p for p in allp if F(p, kk) == 0)
        if abs(t6) < 3:
            ok(on == [(0, 0), (1, 0)],
               "D: band interior t=%d" % t6)
        else:
            want = sorted([(0, 0), (1, 0), (0, t6 // 3), (1, t6 // 3)])
            ok(on == want, "D: band endpoint t=%d" % t6)
        n += 1
    # TIEDIR: r=2 on-sets over the full sweeps are axis unit pairs
    # (re-derived from expected_census: directions +-e_j, 2n of them)
    for ndim in (2, 3, 4):
        exp = expected_census(ndim)
        pairs = exp[2]
        dirs = set()
        for on in pairs:
            pts = [p for p in on if p != (0,) * ndim]
            ok(len(pts) == 1, "D: pair singleton n=%d" % ndim)
            dirs.add(pts[0])
        ok(dirs == set(tuple(1 if j == i else 0 for j in range(ndim))
                       for i in range(ndim)) |
           set(tuple(-1 if j == i else 0 for j in range(ndim))
               for i in range(ndim)),
           "D: TIEDIR axis n=%d (%d)" % (ndim, len(dirs)))
        ok(len(dirs) == 2 * ndim, "D: TIEDIR count n=%d" % ndim)
        n += 1 + len(pairs)
    # PARITY-EQ: r = 2^n on-sets = all 2^n hypercubes with 0 as a
    # vertex (n=2,3,4): re-assert census equality explicitly.
    for ndim in (2, 3, 4):
        exp = expected_census(ndim)
        hy = exp[2 ** ndim]
        ok(len(hy) == 2 ** ndim, "D: parity-eq n=%d (%d)" % (ndim, len(hy)))
        import itertools
        want = set()
        for signs in itertools.product((1, -1), repeat=ndim):
            verts = sorted(tuple(signs[j] * a[j] for j in range(ndim))
                           for a in itertools.product((0, 1), repeat=ndim))
            want.add(tuple(verts))
        ok(hy == want, "D: parity-eq cubes n=%d" % ndim)
        n += 2
    return n


def part_e():
    """Independence cross-check: the scaled-integer F(p,k) against
    direct Fraction arithmetic |p-c|^2 - |c|^2 for sample centers
    (sign equality + on-set equality), n=2..4."""
    n = 0
    for ndim in (2, 3, 4):
        samples = [(3, 3, 0, 0), (3, -3, 3, 0), (3, 0, -3, 3),
                   (2, -1, 3, -3), (0, 0, 0, 0), (1, -2, 2, -3),
                   (-3, -3, -3, -3), (3, 2, 1, 0)]
        for ks in samples:
            kk = tuple(ks[j] for j in range(ndim))
            c = tuple(Fraction(kk[j], 6) for j in range(ndim))
            R2 = sum(x * x for x in c)
            allp = list(box(ndim))
            for p in allp:
                d = sum((Fraction(p[j]) - c[j]) ** 2 for j in range(ndim))
                diff = d - R2
                fs = 0 if diff == 0 else (1 if diff > 0 else -1)
                fi = 0 if F(p, kk) == 0 else (1 if F(p, kk) > 0 else -1)
                ok(fs == fi, "E: sign n=%d k=%s p=%s" % (ndim, kk, p))
                n += 1
            on_direct = sorted(p for p in allp
                                if sum((Fraction(p[j]) - c[j]) ** 2
                                       for j in range(ndim)) == R2)
            on_scaled = sorted(p for p in allp if F(p, kk) == 0)
            ok(on_direct == on_scaled, "E: onset n=%d k=%s" % (ndim, kk))
            n += 1
    return n


def main():
    out = {}
    print("part A: term lemma (scales 1/6 and 1/12)")
    out["part_a"] = part_a()
    print("part B: CELL-NEC necessity")
    out["part_b"] = part_b()
    print("part C: full-grid sweeps n=1..4 + n=5 strata")
    out["part_c"] = part_c()
    print("part D: witnesses n<=6 + thetas-min + K2374 band crosswalk")
    out["part_d"] = part_d()
    print("part E: Fraction direct cross-check")
    out["part_e"] = part_e()
    out["checks"] = checks
    out["failures"] = failures
    out["float_used"] = False
    out["deterministic"] = "fully static instances"
    with open("output/znrtie-log.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    if failures == 0:
        print("ZNRTIE_OK checks=%d failures=0" % checks)
        return 0
    print("ZNRTIE_FAIL checks=%d failures=%d" % (checks, failures))
    for lab in fail_labels[:20]:
        print("  " + lab)
    return 1


if __name__ == "__main__":
    sys.exit(main())
