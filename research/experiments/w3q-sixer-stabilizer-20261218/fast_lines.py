"""Fast counting of F_q-rational lines on a cubic surface (table-based).

lines_on_surface.count_lines evaluates the cubic at all q+1 points of each line using GF
method calls.  A cubic restricted to a line is a degree<=3 polynomial in the parameter, so
it vanishes identically iff it vanishes at 4 distinct parameter values.  We therefore test
t = 0, 1, 2, 3 (q>=5) with integer lookup tables (fast_count._tables).

Used to make the q=5 class-level test of bucket (1,3) (#F25-lines: 7 vs 3) feasible.
"""
import census
import fast_count
from lines_on_surface import rref_lines


def count_lines_fast(q, coeffs):
    """coeffs: dict exponent-tuple -> int coefficient (0..q-1)."""
    mul, add, powr = fast_count._tables(q)
    terms = [(e, c) for e, c in coeffs.items() if c]
    F = census.field(q)

    def ev(pt):
        acc = 0
        for e, c in terms:
            a, b, cc, d = e
            t = 1
            if a:
                t = mul[t][powr[pt[0]][a]]
            if b:
                t = mul[t][powr[pt[1]][b]]
            if cc:
                t = mul[t][powr[pt[2]][cc]]
            if d:
                t = mul[t][powr[pt[3]][d]]
            acc = add[acc][mul[c][t]]
        return acc

    count = 0
    for u, v in rref_lines(F):
        if ev(u) != 0:
            continue
        # t=1: u+v ; t=2 ; t=3  (add table)
        pts = []
        for tval in (1, 2, 3):
            pts.append(tuple(add[u[k]][mul[tval][v[k]]] for k in range(4)))
        if ev(pts[0]) != 0:
            continue
        if ev(pts[1]) != 0:
            continue
        if ev(pts[2]) != 0:
            continue
        count += 1
    return count
