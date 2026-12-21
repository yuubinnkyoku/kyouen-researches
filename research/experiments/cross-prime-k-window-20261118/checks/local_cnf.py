#!/usr/bin/env python3
"""W47: local (window-anchored) reconstruction of the audited equality CNF.

The audited CNFs come from
``parabola_half_bound.clauses_for_pair(p, edges, d)`` where ``edges`` is the
exact-integer concyclicity list of ``forbidden(p)``: all quadruples
i<j<k<l (l = (-i-j-k) mod p) of parabola points (t, t*t mod p) whose 4x4
integer determinant with columns [1,x,y,x*x+y*y] is exactly zero.

A clause over the variables of a quadruple is emitted, dropping t=0 and the
pair +-d; a quadruple whose remaining variables conflict in side sign emits
nothing.

For a *local* study we only need clauses all of whose variables lie in a
window.  Such a clause can only come from a quadruple drawn from

    T = {t != 0 : min(t, p-t) in window}  u  {0, d, p-d}

because any other quadruple carries a variable outside the window.
The enumeration below therefore rebuilds the window-restricted clause set in
O(|T|^3) instead of O(p^3).

Usage (import):
    from local_cnf import local_clauses, w_star_local
"""
from itertools import combinations


def det4(points):
    """Integer determinant with columns [1,x,y,x*x+y*y] (same as audited code)."""
    x0, y0 = points[0]
    q0 = x0 * x0 + y0 * y0
    rows = [(x - x0, y - y0, x * x + y * y - q0) for x, y in points[1:]]
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def edge_quadruples(p, tset):
    """Concyclic quadruples (exact integer det == 0) drawn from tset."""
    pts = {t: (t, t * t % p) for t in tset}
    ts = sorted(tset)
    out = []
    for i, j, k in combinations(ts, 3):
        l = (-i - j - k) % p
        if l <= k or l not in pts:
            continue
        if det4([pts[i], pts[j], pts[k], pts[l]]) == 0:
            out.append((i, j, k, l))
    return out


def clause_of(p, edge, d):
    requirements = {}
    for t in edge:
        if t == 0 or min(t, p - t) == d:
            continue
        v = min(t, p - t)
        sign = t > p // 2
        if v in requirements and requirements[v] != sign:
            return None
        requirements[v] = sign
    return tuple(-v if sign else v for v, sign in requirements.items())


def window_vars(h, W, anchor="top"):
    """Variables of the local window.  top: {h-W..h}; bottom: {1..W}."""
    if anchor == "top":
        lo = h - W
        return set(range(lo, h + 1))
    return set(range(1, W + 1))


def local_clauses(p, k, W, anchor="top"):
    """Window-restricted clause set of the audited CNF for d = h-k."""
    h = (p - 1) // 2
    d = h - k
    V = window_vars(h, W, anchor)
    if d in V:
        V = V - {d}
    tset = set()
    for v in window_vars(h, W, anchor):
        tset.add(v)
        tset.add(p - v)
    if d != 0:
        tset.add(d)
        tset.add(p - d)
    tset.add(0)
    out = set()
    for e in edge_quadruples(p, tset):
        c = clause_of(p, e, d)
        if c is not None and c and all(abs(x) in V for x in c):
            out.add(c)
    return out


def is_unsat(clauses):
    """Tiny DPLL (no external solver needed for these small clause sets)."""
    clauses = [tuple(c) for c in clauses if c]
    assignment = {}

    def rec(cls, asg):
        while True:
            rem = []
            unit = None
            for c in cls:
                if any(asg.get(abs(x)) == (x > 0) for x in c):
                    continue
                r = tuple(x for x in c if abs(x) not in asg)
                if not r:
                    return True  # conflict under this assignment
                rem.append(r)
                if len(r) == 1:
                    unit = r[0]
            if not rem:
                return False  # all clauses satisfied -> model found
            if unit is None:
                break
            asg = dict(asg)
            asg[abs(unit)] = unit > 0
            cls = rem
        counts = {}
        for c in rem:
            for x in c:
                counts[abs(x)] = counts.get(abs(x), 0) + 1.0 / (2 ** len(c))
        v = max(counts, key=counts.get)
        # UNSAT only if BOTH branches are UNSAT (conjunction, not disjunction)
        for sign in (False, True):
            a = dict(asg)
            a[v] = sign
            if not rec(rem, a):
                return False  # a model exists
        return True

    return rec(clauses, assignment)


def w_star_local(p, k, anchor="top", wmax=30):
    """min W with UNSAT window-CNF, or None if none up to wmax."""
    for W in range(1, wmax + 1):
        S = local_clauses(p, k, W, anchor)
        if S and is_unsat(S):
            return W, len(S)
    return None, None
