"""Core geometry and exact forbidden-4-set enumeration for Kyouen (q=4).

Board B_n = {(x,y) : 0 <= x < n, 0 <= y < n}; point index p = x + n*y.
A 4-subset is forbidden iff its four points are collinear or cocircular,
equivalently the exact integer determinant of rows [x*x+y*y, x, y, 1] is zero.
"""
from itertools import combinations


def point_index(n, x, y):
    return x + n * y


def point_coord(n, p):
    return (p % n, p // n)


def all_points(n):
    return [(x, y) for y in range(n) for x in range(n)]


def det4(n, pts):
    """Exact determinant test for a 4-tuple of point indices on B_n.

    Translate the first point to the origin: subtracting its row from the
    other three leaves the 4x4 determinant equal (up to sign) to the 3x3
    determinant of [dq, dx, dy] for the other three points.
    """
    a, b, c, d = pts
    xa = a % n
    ya = a // n
    qa = xa * xa + ya * ya
    x1 = b % n - xa
    y1 = b // n - ya
    q1 = (x1 + xa) * (x1 + xa) + (y1 + ya) * (y1 + ya) - qa
    x2 = c % n - xa
    y2 = c // n - ya
    q2 = (x2 + xa) * (x2 + xa) + (y2 + ya) * (y2 + ya) - qa
    x3 = d % n - xa
    y3 = d // n - ya
    q3 = (x3 + xa) * (x3 + xa) + (y3 + ya) * (y3 + ya) - qa
    return (q1 * (x2 * y3 - y2 * x3)
            - x1 * (q2 * y3 - y2 * q3)
            + y1 * (q2 * x3 - x2 * q3))


def forbidden_sets(n):
    """Return sorted list of 4-point bitmasks of all forbidden 4-sets on B_n."""
    N = n * n
    xs = [p % n for p in range(N)]
    ys = [p // n for p in range(N)]
    qs = [xs[p] * xs[p] + ys[p] * ys[p] for p in range(N)]
    out = []
    app = out.append
    rng = range(N)
    for a in rng:
        xa = xs[a]
        ya = ys[a]
        qa = qs[a]
        for b in range(a + 1, N):
            dx1 = xs[b] - xa
            dy1 = ys[b] - ya
            dq1 = qs[b] - qa
            ab = (1 << a) | (1 << b)
            for c in range(b + 1, N):
                dx2 = xs[c] - xa
                dy2 = ys[c] - ya
                dq2 = qs[c] - qa
                abc = ab | (1 << c)
                # det rows v1,v2,v3 = A*dy3 + B*dx3 + C*dq3
                A = dq1 * dx2 - dx1 * dq2
                B = -dq1 * dy2 + dy1 * dq2
                C = dx1 * dy2 - dy1 * dx2
                for d in range(c + 1, N):
                    dq3 = qs[d] - qa
                    dx3 = xs[d] - xa
                    dy3 = ys[d] - ya
                    if A * dy3 + B * dx3 + C * dq3 == 0:
                        app(abc | (1 << d))
    return out


def mask_to_tuple(mask):
    pts = []
    mm = mask
    while mm:
        lb = mm & -mm
        pts.append(lb.bit_length() - 1)
        mm ^= lb
    return tuple(pts)


def forbidden_tuples(n, masks=None):
    """Return forbidden 4-sets as sorted tuples of point indices."""
    if masks is None:
        masks = forbidden_sets(n)
    return [mask_to_tuple(m) for m in masks]


def mask_to_points(n, mask):
    return [point_coord(n, p) for p in mask_to_tuple(mask)]
