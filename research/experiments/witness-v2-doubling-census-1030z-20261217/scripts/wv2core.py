#!/usr/bin/env python3
"""Class machinery for the witness v2/type census (1030z session).

Conventions (published framework, K2554/K2561/K2575):
  - A "class" for denominator q0 and M is a residue class rho=(a mod q0, b mod q0)
    of representations w=(a,b), a^2+b^2=M. Reps of M in class rho.
  - primitive: gcd(rho_x, rho_y, q0) == 1  (center -w0/q0 has reduced denominator q0)
  - admissible: primitive and class size m >= 5 (circle lattice points incl. origin)
  - class point set: {(w - w0)/q0 : w in reps(rho)} for any fixed w0 in reps(rho)
    (integer translate-invariant; ncut5 well-defined)
  - ncut5(class) = minSpan5 + 1 over 5-subsets of the point set
  - first(q0) = min over admissible (M, rho) of ncut5 (K2554 identity theorem)
"""
import math
from math import isqrt, gcd


def reps_of(M):
    """All integer reps (a,b) with a^2+b^2=M, as a sorted tuple set."""
    out = set()
    r = isqrt(M)
    for a in range(0, r + 1):
        b2 = M - a * a
        if b2 < 0:
            break
        b = isqrt(b2)
        if b * b == b2:
            for sa in ((a,) if a == 0 else (a, -a)):
                for sb in ((b,) if b == 0 else (b, -b)):
                    out.add((sa, sb))
    return tuple(sorted(out))


def classes_of(M, q0, reps=None):
    """dict rho -> list of reps, restricted to reps in that class mod q0."""
    if reps is None:
        reps = reps_of(M)
    d = {}
    for w in reps:
        rho = (w[0] % q0, w[1] % q0)
        d.setdefault(rho, []).append(w)
    return d


def class_points(rho_reps, q0, w0=None):
    """Integer point set of the class; rho_reps = list of reps in one class."""
    if w0 is None:
        w0 = rho_reps[0]
    return [( (w[0] - w0[0]) // q0, (w[1] - w0[1]) // q0 ) for w in rho_reps]


def _min_span5_exact(pts):
    """Exact minimal max(span_x, span_y) over 5-subsets of pts (m >= 5).

    For each left x-value index ia, extend the slab right while its width is
    < current best; for each slab, min over 5 consecutive sorted-y windows of
    max(slab_width, y_height). Every candidate comes from 5 actual points in
    the slab (upper bound); the optimal 5-subset's slab is always reached
    (its width <= best at all times), so the minimum is attained. Exact.
    """
    m = len(pts)
    if m < 5:
        return None
    ys_by_x = {}
    for x, y in pts:
        ys_by_x.setdefault(x, []).append(y)
    xvals = sorted(ys_by_x)
    nx = len(xvals)
    best = None
    for ia in range(nx):
        xa = xvals[ia]
        slab_ys = list(ys_by_x[xa])
        xb = ia
        # evaluate slabs as we extend (each (ia, xb) pair once)
        def eval_slab(width, ys):
            nonlocal best
            if len(ys) < 5:
                return
            if best is not None and width >= best:
                return
            ss = sorted(ys)
            for k in range(len(ss) - 4):
                c = max(width, ss[k + 4] - ss[k])
                if best is None or c < best:
                    best = c
        eval_slab(0, slab_ys)
        xb = ia + 1
        while xb < nx and (best is None or xvals[xb] - xa < best):
            slab_ys.extend(ys_by_x[xvals[xb]])
            eval_slab(xvals[xb] - xa, slab_ys)
            xb += 1
    return best


def ncut5_of_class(M, q0, rho_reps, w0=None):
    pts = class_points(rho_reps, q0, w0)
    if len(pts) < 5:
        return None
    s = _min_span5_exact(pts)
    return None if s is None else s + 1


def primitive(rho, q0):
    return gcd(gcd(rho[0], rho[1]), q0) == 1


def admissible_classes(M, q0, reps=None):
    """List of (rho, reps) for primitive classes with size >= 5."""
    out = []
    for rho, rl in classes_of(M, q0, reps).items():
        if len(rl) >= 5 and primitive(rho, q0):
            out.append((rho, rl))
    return out


def ncut5_min_over_classes(M, q0, reps=None, restrict=None):
    """min ncut5 over admissible classes; restrict: optional filter (rho, rl)->bool."""
    best = None
    for rho, rl in admissible_classes(M, q0, reps):
        if restrict is not None and not restrict(rho, rl):
            continue
        n = ncut5_of_class(M, q0, rl)
        if n is not None and (best is None or n < best):
            best = n
    return best


def min_m(q0, mcap=None):
    """Smallest M with a primitive >=5 class mod q0 (published minM definition),
    verified against published anchors. Enumerates M = a^2+b^2 ascending."""
    # incremental enumeration: maintain candidate Ms by sum
    M = 1
    while True:
        reps = reps_of(M)
        if reps:
            for rho, rl in classes_of(M, q0, reps).items():
                if len(rl) >= 5 and primitive(rho, q0):
                    return M
        if mcap is not None and M >= mcap:
            return None
        M += 1


def min_m_fast(q0, mcap=None):
    """Faster: bucket by M over all (a,b) with a^2+b^2 <= cap, then walk M ascending.
    cap grows until hit."""
    cap = 100000
    while True:
        buckets = {}
        r = isqrt(cap)
        for a in range(0, r + 1):
            a2 = a * a
            if a2 > cap:
                break
            bmax = isqrt(cap - a2)
            for b in range(a, bmax + 1):  # a<=b covers each unordered pair once
                M = a2 + b * b
                if M < 1:
                    continue
                buckets.setdefault(M, []).append((a, b))
        # expand unordered pairs to full sign reps on demand
        Ms = sorted(buckets)
        for M in Ms:
            reps = set()
            for (a, b) in buckets[M]:
                for sa in ((a,) if a == 0 else (a, -a)):
                    for sb in ((b,) if b == 0 else (b, -b)):
                        reps.add((sa, sb))
                        if a != b:
                            reps.add((sb, sa))
            reps = tuple(sorted(reps))
            for rho, rl in classes_of(M, q0, reps).items():
                if len(rl) >= 5 and primitive(rho, q0):
                    return M
        if mcap is not None and cap >= mcap:
            return None
        cap *= 4


def v2(n):
    v = 0
    while n % 2 == 0:
        v += 1
        n //= 2
    return v


def symmetry_types(rho, q0):
    """Lattice-preserving reflections fixing the circle center w0/q0 class.
    Vertical axis x=a (a in 1/2 Z): 2*w0x = 0 mod q0  (w0 = center numerator mod q0)
    Horizontal: 2*w0y = 0 mod q0; Diagonal (x-y=a, a in Z): w0x = w0y mod q0;
    Antidiagonal (x+y=a): w0x + w0y = 0 mod q0.
    NOTE: rho here is the CENTER class: rho = w0 = g mod q0? We pass the class rho of
    the reps; the center numerator g = -w0 mod q0, so the center class is -rho.
    A reflection fixes the circle iff it fixes the center; conditions on the center
    class c=-rho are equivalent to conditions on rho up to sign:
      vertical: 2c_x=0 mod q0 <=> 2rho_x=0; horizontal likewise;
      diagonal: c_x=c_y <=> rho_x=rho_y; antidiagonal: c_x+c_y=0 <=> rho_x+rho_y=0.
    Returns list of type labels among ['V','H','D','A'] (V=vertical axis etc.).
    For odd q0 these reduce to K2569 types c,d,b,a respectively."""
    rx, ry = rho
    out = []
    if (2 * rx) % q0 == 0:
        out.append('V')
    if (2 * ry) % q0 == 0:
        out.append('H')
    if rx % q0 == ry % q0:
        out.append('D')
    if (rx + ry) % q0 == 0:
        out.append('A')
    return out
