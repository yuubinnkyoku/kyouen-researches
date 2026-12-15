#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K2376 kit: R-TIE-Z2 / R-TIE-Z3 / PARITY-BOUND (exact r-tie
classification over unrestricted lattices). See README.md for the
propositions. Exact arithmetic only (Fraction), no float, no
randomness, deterministic.

An EXACT r-TIE over Z^n: a sphere whose boundary contains exactly r
lattice points and whose open interior contains none. (r=2 = the
K2374/K2375 exact 2-tie.)

Hand-proof skeleton verified here:
  CHORD-MIDPOINT: p,q on sphere => |(p+q)/2 - c|^2 = R^2 - |p-q|^2/4,
  so same-parity pairs put a lattice point strictly inside => all
  boundary points of an empty sphere have pairwise distinct
  parities => r <= 2^n (PARITY-BOUND).
  COVERING: nearest lattice point (coordinate rounding) is within
  sqrt(n)/2, so an empty sphere has R <= sqrt(n)/2, so boundary
  points are pairwise <= sqrt(n): in Z^2 any 3 of them are three
  corners of a unit square; in Z^3 the only possible squared-side
  triples are {1,1,2} (axis half-square) and {1,2,3} (cube-corner
  triangle); all other triples are impossible in Z^3 or contain a
  same-parity pair.
  The kit enumerates ALL candidate on-sets (B containing 0, B
  inside the 2R-ball neighborhood, pairwise <= sqrt(n), pairwise
  distinct parities, cospheric) and checks emptiness / on-counts,
  confirming the classifications:
    Z^2: r in {2 (axis pair), 4 (unit square)} only.
    Z^3: r in {2 (axis pair), 4 (axis square), 8 (unit cube)} only.
"""

import json
import sys
from fractions import Fraction

HALF = Fraction(1, 2)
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


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm2(a):
    return dot(a, a)


def vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def vmul(c, a):
    return tuple(c * x for x in a)


def par(v):
    return tuple(x % 2 for x in v)


def grid(n, lo, hi):
    if n == 0:
        yield ()
        return
    for rest in grid(n - 1, lo, hi):
        for x in range(lo, hi + 1):
            yield (x,) + rest


def fvec(v):
    return tuple(Fraction(x) for x in v)


# ---------- exact linear solve: 2 c.p = |p|^2 ----------

def rref(rows, ncols):
    """rows: list of lists of Fraction (augmented). Returns
    (reduced rows, pivot cols) with inconsistency detectable by
    caller ([0]*ncols + [b!=0])."""
    m = [list(r) for r in rows]
    piv = []
    r = 0
    for col in range(ncols):
        pr = None
        for i in range(r, len(m)):
            if m[i][col] != 0:
                pr = i
                break
        if pr is None:
            continue
        m[r], m[pr] = m[pr], m[r]
        pv = m[r][col]
        m[r] = [x / pv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col] != 0:
                f = m[i][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        piv.append(col)
        r += 1
        if r == len(m):
            break
    return m, piv


def solve_center(B, ndim):
    """B: nonzero integer vectors on the sphere (0 also on it).
    Solve 2 c.p = |p|^2. Return ('unique', c) / ('line', c0, n) /
    ('none',). c components are Fractions; n is an integer vector."""
    rows = [[Fraction(2 * x) for x in p] + [Fraction(norm2(p))] for p in B]
    m, piv = rref(rows, ndim)
    for row in m:
        if all(x == 0 for x in row[:ndim]) and row[ndim] != 0:
            return ('none',)
    if len(piv) == ndim:
        c = [Fraction(0)] * ndim
        for i, col in enumerate(piv):
            c[col] = m[i][ndim]
        return ('unique', tuple(c))
    if len(piv) == ndim - 1:
        free = [j for j in range(ndim) if j not in piv][0]
        c0 = [Fraction(0)] * ndim
        nvec = [0] * ndim
        nvec[free] = 1
        for i, col in enumerate(piv):
            c0[col] = m[i][ndim]
            nvec[col] = -m[i][free]
        return ('line', tuple(c0), tuple(nvec))
    return ('none',)  # rank <= ndim-2 with |B|>=3: collinear/none


# ---------- emptiness / on-counts ----------

BOX = 2  # |c| = R <= sqrt(n)/2, inside points have |q| <= 2R <= sqrt(n) <= 2


def on_set_unique(c, ndim):
    on = []
    for q in grid(ndim, -BOX, BOX):
        if norm2(q) - 2 * dot(q, c) == 0:
            on.append(q)
    return on


def is_empty_unique(c, ndim):
    for q in grid(ndim, -BOX, BOX):
        if norm2(q) - 2 * dot(q, c) < 0:
            return False
    return True


def line_family(c0, nvec, ndim):
    """ Centers c(t) = c0 + t*nvec (0 always on the sphere).
    Returns None if no empty sphere in the family, else a dict:
      always: sorted on-set present for all t
      interval: (tlo, thi) closed Fractions interval of emptiness
      generic_r: r for t in the open interval (None if empty)
      breakpoints: list of (t, on_set_at_t) for t_q inside interval
    """
    pts = list(grid(ndim, -BOX, BOX))
    always = [q for q in pts
              if dot(q, nvec) == 0 and norm2(q) - 2 * dot(q, c0) == 0]
    tlo = None  # None = -inf
    thi = None  # None = +inf
    for q in pts:
        if q in always:
            continue
        b = Fraction(norm2(q)) - 2 * dot(q, c0)
        a = -2 * dot(q, nvec)  # f_q(t) = b + a t >= 0
        if a == 0:
            if b < 0:
                return None
        elif a > 0:
            lo = b / (-a)
            if tlo is None or lo > tlo:
                tlo = lo
        else:
            hi = b / (-a)
            if thi is None or hi < thi:
                thi = hi
    if tlo is not None and thi is not None and tlo > thi:
        return None
    if tlo is None:
        tlo = Fraction(-10 ** 6)
    if thi is None:
        thi = Fraction(10 ** 6)
    # (unbounded families cannot occur for empty spheres since
    #  R(t) -> inf forces inside points, but handle safely; the
    #  finite sentinel is checked below via breakpoint scanning only)
    bps = []
    for q in pts:
        if q in always:
            continue
        a = -2 * dot(q, nvec)
        b = Fraction(norm2(q)) - 2 * dot(q, c0)
        if a == 0:
            continue
        t_q = b / (2 * dot(q, nvec))
        if tlo <= t_q <= thi:
            bps.append(t_q)
    bps = sorted(set(bps))
    breakpoints = []
    for t in bps:
        c = vadd(c0, vmul(t, nvec))
        on = [q for q in pts if norm2(q) - 2 * dot(q, c) == 0]
        # emptiness at t guaranteed: f >= 0 for all q (t in interval)
        breakpoints.append((t, on))
    generic_r = len(always) if tlo < thi else None
    return {'always': sorted(always), 'interval': (tlo, thi),
            'generic_r': generic_r, 'breakpoints': breakpoints}


# ---------- candidate on-set enumeration ----------

def neighborhood(ndim):
    maxd2 = {2: 2, 3: 3}[ndim]
    return [v for v in grid(ndim, -1, 1)
            if v != tuple([0] * ndim) and norm2(v) <= maxd2]


def enumerate_cospheric(ndim, min_size):
    """All B = {0} u S, S from the neighborhood, pairwise
    dist^2 <= maxd2, pairwise distinct parities, |S| >= min_size-1,
    cospheric. Yields (B_list, solve_result)."""
    V = neighborhood(ndim)
    maxd2 = {2: 2, 3: 3}[ndim]
    n = len(V)

    def compat(i, j):
        vi, vj = V[i], V[j]
        return (norm2(vsub(vi, vj)) <= maxd2 and par(vi) != par(vj))

    results = []
    seen = set()

    def process(S):
        B = sorted(S)
        key = tuple(B)
        if key in seen:
            return
        seen.add(key)
        res = solve_center(B, ndim)
        if res[0] == 'none':
            return
        results.append((B, res))

    def dfs(chosen, start):
        if len(chosen) >= min_size - 1:
            process(chosen)
        if len(chosen) >= 2 ** ndim:
            return
        for i in range(start, n):
            vi = V[i]
            if any(not compat(i, V.index(v)) for v in chosen):
                continue
            dfs(chosen + [vi], i + 1)

    dfs([], 0)
    return results


# ---------- parts ----------

def part_a():
    """Chord-midpoint identity, covering radius, Z2 triangle lemma,
    diagonal-pair lemma, unit-square circle."""
    n = 0
    # chord midpoint identity: pick p,q, take a center equidistant to
    # 0,p,q (pair-family particular solution), verify the identity
    for p in [(1, 0), (1, 1), (2, 1), (1, 3), (3, 2)]:
        for q in [(0, 1), (2, 3), (3, 1), (1, 2), (2, 5)]:
            if p == q or norm2(vsub(p, q)) == 0:
                continue
            res = solve_center([p, q], 2)
            if res[0] != 'line':
                continue
            c = res[1]  # particular solution: 0,p,q all on sphere |x-c|^2=|c|^2
            ok(norm2(p) - 2 * dot(p, c) == 0 and
               norm2(q) - 2 * dot(q, c) == 0,
               "A: chord setup p=%s q=%s" % (p, q))
            R2 = norm2(c)
            m = vmul(HALF, vadd(p, q))
            lhs = norm2(vsub(m, c))
            rhs = R2 - Fraction(norm2(vsub(p, q)), 4)
            ok(lhs == rhs, "A: chordmid p=%s q=%s" % (p, q))
            ok(lhs < R2, "A: chordmid strict p=%s q=%s" % (p, q))
            n += 3
    # covering radius by coordinate rounding (Z^2: d2 <= 1/2;
    # Z^3: d2 <= 3/4): grid corroboration
    for a in range(3):
        for b in range(3):
            cc = (Fraction(a, 3), Fraction(b, 3))
            best = min(norm2(vsub(cc, p)) for p in grid(2, -1, 1))
            ok(best <= Fraction(1, 2), "A: cover2 c=%s" % (cc,))
            n += 1
    for a in range(3):
        for b in range(3):
            for d in range(3):
                cc = (Fraction(a, 3), Fraction(b, 3), Fraction(d, 3))
                best = min(norm2(vsub(cc, p)) for p in grid(3, -1, 1))
                ok(best <= Fraction(3, 4), "A: cover3 c=%s" % (cc,))
                n += 1
    # Z2 triangle lemma: any 3 points of {0} u V2, pairwise d2 <= 2,
    # non-collinear => 3 corners of a unit square
    S = [(0, 0)] + neighborhood(2)
    cnt = 0
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            for k in range(j + 1, len(S)):
                tri = [S[i], S[j], S[k]]
                prs = [(tri[0], tri[1]), (tri[0], tri[2]), (tri[1], tri[2])]
                if any(norm2(vsub(a, b)) > 2 for a, b in prs):
                    continue
                cr = ((tri[1][0] - tri[0][0]) * (tri[2][1] - tri[0][1]) -
                      (tri[1][1] - tri[0][1]) * (tri[2][0] - tri[0][0]))
                if cr == 0:
                    continue
                cnt += 1
                pts = set(tri)
                is_sq = any(
                    pts <= {(ox, oy), (ox + 1, oy), (ox, oy + 1), (ox + 1, oy + 1)}
                    for ox in range(-2, 3) for oy in range(-2, 3))
                ok(is_sq, "A: tri lemma %s" % (tri,))
                n += 1
    ok(cnt == 16, "A: tri lemma coverage %d" % cnt)
    n += 1
    # diagonal pair lemma: circle through (0,0),(1,1), center (t,1-t)
    for t in [Fraction(q, 4) for q in range(-4, 5)]:
        c = (t, 1 - t)
        f10 = norm2((1, 0)) - 2 * dot((1, 0), c)
        f01 = norm2((0, 1)) - 2 * dot((0, 1), c)
        if t == HALF:
            ok(f10 == 0 and f01 == 0, "A: diag t=1/2 both on")
        else:
            ok(min(f10, f01) < 0, "A: diag t=%s corner inside" % t)
        n += 1
    # unit square circle: exactly 4 on, empty
    c = (HALF, HALF)
    on = on_set_unique(c, 2)
    ok(sorted(on) == sorted([(0, 0), (1, 0), (0, 1), (1, 1)]),
       "A: square on-set")
    ok(is_empty_unique(c, 2), "A: square empty")
    n += 2
    return n


def part_b():
    """Z2 complete classification: pair families + |B|>=3."""
    n = 0
    achievable = set()
    r2_dirs = []
    r4_onsets = set()
    # pair families (unsigned directions)
    for v in [(1, 0), (0, 1), (1, 1), (1, -1)]:
        res = solve_center([v], 2)
        ok(res[0] == 'line', "B: pair family v=%s" % (v,))
        fam = line_family(res[1], res[2], 2)
        if fam is None:
            ok(v in [(1, 1), (1, -1)], "B: pair empty fam v=%s" % (v,))
            n += 1
            continue
        ok(fam['always'] == sorted([(0, 0), v]) or
           set(fam['always']) == {(0, 0), v},
           "B: pair always v=%s" % (v,))
        if fam['generic_r'] == 2:
            achievable.add(2)
            r2_dirs.append(v)
        for (t, on) in fam['breakpoints']:
            if len(on) == 4:
                achievable.add(4)
                r4_onsets.add(tuple(sorted(on)))
            elif len(on) > 4:
                achievable.add(len(on))
        n += 2
    ok(sorted(r2_dirs) == sorted([(1, 0), (0, 1)]),
       "B: r2 dirs = axis only (%s)" % r2_dirs)
    n += 1
    # |B| >= 3 cospheric sets
    for (B, res) in enumerate_cospheric(2, 3):
        if res[0] == 'unique':
            c = res[1]
            on = on_set_unique(c, 2)
            ok(set(B) <= set(on) | {(0, 0)}, "B: B on circle %s" % (B,))
            if is_empty_unique(c, 2):
                achievable.add(len(on))
                if len(on) == 4:
                    r4_onsets.add(tuple(sorted(on)))
            n += 2
    ok(achievable == {2, 4}, "B: Z2 achievable = {2,4} (%s)" % achievable)
    # r=4 on-sets are the unit squares containing 0 (4 of them)
    all_squares = set()
    for su in (1, -1):
        for sw in (1, -1):
            uu = (su, 0)
            ww = (0, sw)
            all_squares.add(tuple(sorted([(0, 0), uu, ww, vadd(uu, ww)])))
    for on in r4_onsets:
        pts = [p for p in on if not (isinstance(p[0], str))]
        ok(tuple(sorted(pts)) in all_squares,
           "B: r4 onset unit square %s" % (on,))
        n += 1
    ok(len(r4_onsets) == 4, "B: r4 onsets = 4 squares (%d)" % len(r4_onsets))
    n += 2
    return n


def part_c():
    """Z3 complete classification."""
    n = 0
    # pairs: axis Thales works; non-axis K2375 certificate
    axis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for v in axis:
        c = vmul(HALF, fvec(v))
        on = on_set_unique(c, 3)
        ok(sorted(on) == sorted([(0, 0, 0), v]), "C: axis thales v=%s" % (v,))
        ok(is_empty_unique(c, 3), "C: axis empty v=%s" % (v,))
        n += 2
    nonaxis = [v for v in neighborhood(3)
               if v not in axis and v not in [tuple(-x for x in w) for w in axis]
               and v[0] > 0 or (v[0] == 0 and v[1] > 0) or
               (v[0] == 0 and v[1] == 0 and v[2] > 0)]
    for v in nonaxis:
        d2 = norm2(v)
        i = next(j for j in range(3) if v[j] != 0)
        a = abs(v[i])
        e_i = tuple(1 if j == i else 0 for j in range(3))
        kst = int((HALF - Fraction(v[i], d2) + HALF) // 1)
        kst2 = int((HALF + Fraction(v[i], d2) + HALF) // 1)
        p_plus = vadd(e_i, vmul(kst, v))
        p_minus = vsub(vmul(kst2, v), e_i)
        A_plus = norm2(p_plus) - 2 * dot(p_plus, vmul(HALF, fvec(v)))
        # sum identity over center grid in the plane 2c.v = |v|^2
        # basis of the plane directions: two integer vectors perp to v
        perps = []
        for w in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
            cp = (v[1] * w[2] - v[2] * w[1],
                  v[2] * w[0] - v[0] * w[2],
                  v[0] * w[1] - v[1] * w[0])
            if cp != (0, 0, 0) and cp not in perps:
                perps.append(cp)
        c0 = vmul(HALF, fvec(v))
        for s in range(-2, 3):
            for t in range(-2, 3):
                c = vadd(vadd(c0, vmul(Fraction(s), fvec(perps[0]))),
                         vmul(Fraction(t), fvec(perps[1])))
                if dot(c, fvec(v)) * 2 != d2:
                    continue
                phi_p = Fraction(norm2(p_plus)) - 2 * dot(p_plus, c)
                phi_m = Fraction(norm2(p_minus)) - 2 * dot(p_minus, c)
                ok(phi_p + phi_m == 2 * (1 - a),
                   "C: sum identity v=%s s=%d t=%d" % (v, s, t))
                ok(not (phi_p > 0 and phi_m > 0),
                   "C: never both outside v=%s s=%d t=%d" % (v, s, t))
                n += 2
    # |B| >= 3 enumeration
    achievable = set()
    r4_always = set()
    r8_onsets = set()
    other = []
    for (B, res) in enumerate_cospheric(3, 3):
        if res[0] == 'unique':
            c = res[1]
            on = on_set_unique(c, 3)
            ok(set(B) <= set(on) | {(0, 0, 0)}, "C: B on sphere %s" % (B,))
            if is_empty_unique(c, 3):
                r = len(on)
                achievable.add(r)
                if r == 8:
                    r8_onsets.add(tuple(sorted(on)))
                elif r != 4:
                    other.append(('unique', sorted(on)))
            n += 2
        elif res[0] == 'line':
            fam = line_family(res[1], res[2], 3)
            if fam is None:
                continue
            ok(set(B) <= set(fam['always']) | {(0, 0, 0)},
               "C: B always-on %s" % (B,))
            if fam['generic_r'] is not None:
                r = fam['generic_r']
                achievable.add(r)
                if r == 4:
                    r4_always.add(tuple(fam['always']))
                elif r != 8:
                    other.append(('line-generic', fam['always']))
            for (t, on) in fam['breakpoints']:
                r = len(on)
                achievable.add(r)
                if r == 8:
                    r8_onsets.add(tuple(sorted(on)))
                elif r != 4:
                    other.append(('line-bp', sorted(on)))
                if r == 4:
                    r4_always.add(tuple(sorted(on)))
            n += 2
    ok(other == [], "C: no other r (%s)" % (other[:3],))
    ok(achievable == {4, 8}, "C: Z3 B>=3 achievable = {4,8} (%s)" % achievable)
    n += 2
    # r=4 witnesses are axis unit squares (corners of an axis-plane
    # unit square, 0 among them)
    all_squares = set()
    for pl in range(3):
        u = tuple(1 if j == pl else 0 for j in range(3))
        w = tuple(1 if j == (pl + 1) % 3 else 0 for j in range(3))
        for su in (1, -1):
            for sw in (1, -1):
                uu = vmul(su, u)
                ww = vmul(sw, w)
                sq = tuple(sorted([(0, 0, 0), uu, ww, vadd(uu, ww)]))
                all_squares.add(sq)
    for on in r4_always:
        ok(tuple(sorted(on)) in all_squares,
           "C: r4 onset axis square %s" % (sorted(on),))
        n += 1
    # r=8 witnesses are unit cubes having 0 as a corner (8 of them)
    cubes = set()
    for t in [(-1 if j else 0, -1 if k else 0, -1 if l else 0)
              for j in (0, 1) for k in (0, 1) for l in (0, 1)]:
        cube = tuple(sorted(vadd(t, c) for c in grid(3, 0, 1)))
        cubes.add(cube)
    for on in r8_onsets:
        ok(on in cubes, "C: r8 onset unit cube %s" % (on,))
        n += 1
    ok(r8_onsets == cubes, "C: r8 onsets = all 8 adjacent cubes (%d)" % len(r8_onsets))
    n += 1
    return n


def part_d():
    """Hypercube lower bound (n<=4) + parity bound on all witnesses."""
    n = 0
    for ndim in (2, 3, 4):
        for k in range(1, ndim + 1):
            c = tuple(Fraction(1, 2) if j < k else Fraction(0)
                      for j in range(ndim))
            on = on_set_unique(c, ndim)
            ok(len(on) == 2 ** k,
               "D: cube on-count n=%d k=%d (%d)" % (ndim, k, len(on)))
            ok(is_empty_unique(c, ndim), "D: cube empty n=%d k=%d" % (ndim, k))
            # pairwise distinct parities
            pars = [par(q) for q in on]
            ok(len(set(pars)) == len(pars),
               "D: cube parity n=%d k=%d" % (ndim, k))
            ok(len(on) <= 2 ** ndim, "D: parity bound n=%d k=%d" % (ndim, k))
            n += 4
    return n


def main():
    out = {}
    print("part A: chord-midpoint / covering / Z2 lemmas")
    out["part_a"] = part_a()
    print("part B: Z2 complete classification")
    out["part_b"] = part_b()
    print("part C: Z3 complete classification")
    out["part_c"] = part_c()
    print("part D: hypercube lower bound + parity")
    out["part_d"] = part_d()
    out["checks"] = checks
    out["failures"] = failures
    out["float_used"] = False
    out["deterministic"] = "fully static instances"
    with open("output/rtie-log.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    if failures == 0:
        print("RTIE_OK checks=%d failures=0" % checks)
        return 0
    print("RTIE_FAIL checks=%d failures=%d" % (checks, failures))
    for lab in fail_labels[:20]:
        print("  " + lab)
    return 1


if __name__ == "__main__":
    sys.exit(main())
