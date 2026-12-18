"""Addendum-4 shared library: COMPLETE in-zone enumeration + config attributes.

Why this exists (bug disclosure): the published threatzone.py / typee_census.py
full_enum anchor boxes at POINTS (x0, y0) in B only. A 5-subset S with
span <= Wl is found iff some point r in B satisfies
    x_r <= min_x(S)  and  y_r <= min_y(S).
Left-side edge configs (pairs at x = -r1, -r2 with the deeper pair bottom
-y1 as min_y and the leftmost rung -r2 as min_x) have no such anchor: on the
left arc x and y are comonotone, so points with x <= -r2 are shallower, not
deeper. Their x-mirrors are anchored (via (0, -m) etc.), but configs whose
mirror is also unanchored (e.g. left pairs + single at x = +r_s with
r_s > r1) are MISSED ENTIRELY. Witness (m=25, W=40, Wl=46): the published
logic finds 23 of 70 in-zone subsets; S = {(-24,+-7), (-20,+-15), (0, 25)}
(span 40 <= 46) is among the 47 missed.

complete_inzone below is complete: every in-zone S is enumerated under an
anchor i in S with x_i == min_x(S) (<= 2 anchors per S), using x-windows for
the pool and exact (min-y, max-y) pair decomposition inside the pool.
"""
import itertools


def subset_spans(S):
    """Return (span, span_rot, R_x, R_y) of a 5-subset (tuple of points)."""
    xs = [p[0] for p in S]
    ys = [p[1] for p in S]
    rx = max(xs) - min(xs)
    ry = max(ys) - min(ys)
    sp = rx if rx >= ry else ry
    us = [p[0] - p[1] for p in S]
    vs = [p[0] + p[1] for p in S]
    ru = max(us) - min(us)
    rv = max(vs) - min(vs)
    srot = ru if ru >= rv else rv
    return sp, srot, rx, ry


def complete_inzone(B, Wl):
    """ALL 5-subsets of B with span <= Wl. Complete (see module docstring)."""
    pts = sorted(B)
    n = len(pts)
    out = set()
    if n < 5:
        return out
    for i in range(n):
        xi = pts[i][0]
        pool = [p for p in pts if xi <= p[0] <= xi + Wl]
        if len(pool) < 5:
            continue
        pool.sort(key=lambda p: p[1])
        ys = [p[1] for p in pool]
        m = len(pool)
        try:
            pos = pool.index(pts[i])
        except ValueError:
            continue
        for a in range(m - 4):
            if a > pos:
                break
            ymax = ys[a] + Wl
            for b in range(a + 4, m):
                if ys[b] > ymax:
                    break
                if b < pos:
                    continue
                between = [pool[k] for k in range(a + 1, b)]
                pa, pb = pool[a], pool[b]
                if pos == a:
                    for c in itertools.combinations(between, 3):
                        out.add(tuple(sorted((pa, pb) + c)))
                elif pos == b:
                    for c in itertools.combinations(between, 3):
                        out.add(tuple(sorted((pa, pb) + c)))
                else:
                    bt = [pool[k] for k in range(a + 1, b) if k != pos]
                    for c in itertools.combinations(bt, 2):
                        out.add(tuple(sorted((pa, pb, pts[i]) + c)))
    return out


def structure(S, m):
    """Config type, identical to the published threatzone.py classifier."""
    pts = set((int(p[0]), int(p[1])) for p in S)
    byx = {}
    for (x, y) in pts:
        byx.setdefault(x, []).append(y)
    pairx = sorted([x for x, v in byx.items() if len(v) == 2 and v[0] == -v[1]])
    singx = [x for x, v in byx.items() if len(v) == 1]
    for axis in [(0, m), (0, -m)]:
        if axis in pts:
            rest = pts - {axis}
            if len(rest) == 4:
                xs = set(p[0] for p in rest)
                yy = set(p[1] for p in rest)
                if len(xs) == 2 and len(yy) == 2:
                    xs2 = sorted(xs)
                    yy2 = sorted(yy)
                    if xs2[0] == -xs2[1] and yy2[0] == -yy2[1] and 0 not in xs:
                        return "top"
    if len(pairx) == 2 and len(singx) == 1:
        return "edge"
    if len(pairx) == 0 and len(singx) == 5:
        return "arc"
    return "other"


def quadrant_of(S):
    """Return list of closed quadrants containing S (subset of
    ['UL','UR','LL','LR']), [] if none. Quadrants: UL: x<=0,y>=0 etc."""
    quads = []
    for name, xf, yf in (("UL", lambda x: x <= 0, lambda y: y >= 0),
                         ("UR", lambda x: x >= 0, lambda y: y >= 0),
                         ("LL", lambda x: x <= 0, lambda y: y <= 0),
                         ("LR", lambda x: x >= 0, lambda y: y <= 0)):
        if all(xf(p[0]) and yf(p[1]) for p in S):
            quads.append(name)
    return quads
