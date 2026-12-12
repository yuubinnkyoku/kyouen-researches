"""Self-contained model of W(3,q), prime q.

Points of W(3,q) are the 1-dimensional subspaces of F_q^4 (so every point of
PG(3,q)); lines are the totally isotropic 2-dimensional subspaces for

    B(x, y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 .

Everything is exact integer arithmetic mod q.  Points are stored as the
canonical representative whose first nonzero coordinate is 1; lines are stored
as sorted tuples of point indices, and bitmasks are provided for fast counting.

Terminology:
  m-ovoid : a set of points meeting every line in exactly m points.
  m-cover : a set of lines covering every point exactly m times.
Because W(3,q) and Q(4,q) are mutually dual generalized quadrangles, an
m-cover of W(3,q) is the same object as an m-ovoid of Q(4,q).
"""


def normalize(v, q):
    """Canonical representative of the projective point spanned by v."""
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def B(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build(q):
    """Return a dict describing W(3,q): points, lines, incidences, bitmasks."""
    reps = {}
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    v = (a, b, c, d)
                    if any(v):
                        reps.setdefault(normalize(v, q), None)
    points = sorted(reps)
    pindex = {p: i for i, p in enumerate(points)}
    n = len(points)

    # Lines through a point p are the q+1 two-spaces <p, w> with w in p^perp.
    # The quotient p^perp/<p> is two-dimensional, so if u, v is a basis of it
    # the q+1 lines through p are <p, u + t v> (t in F_q) and <p, v>.
    lines = set()
    for i in range(n):
        p = points[i]
        perp = [points[j] for j in range(n) if j != i and B(p, points[j], q) == 0]
        u = perp[0]
        v = None
        for cand in perp[1:]:
            # independent mod p iff <p, u, cand> is the whole plane p^perp
            plane = set()
            for a in range(q):
                for b in range(q):
                    for c in range(q):
                        if a == 0 and b == 0 and c == 0:
                            continue
                        w = tuple(
                            (a * p[k] + b * u[k] + c * cand[k]) % q for k in range(4)
                        )
                        if not any(w):
                            continue
                        plane.add(pindex[normalize(w, q)])
            if len(plane) == q * q + q + 1:
                v = cand
                break
        if v is None:
            continue
        directions = [u]
        for t in range(1, q):
            directions.append(tuple((u[k] + t * v[k]) % q for k in range(4)))
        directions.append(v)
        for w in directions:
            members = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    x = tuple((a * p[k] + b * w[k]) % q for k in range(4))
                    members.add(pindex[normalize(x, q)])
            if len(members) == q + 1:
                lines.add(tuple(sorted(members)))
    lines = sorted(lines)
    lindex = {L: i for i, L in enumerate(lines)}

    line_mask = []
    for L in lines:
        m = 0
        for p in L:
            m |= 1 << p
        line_mask.append(m)
    point_mask = []
    for i in range(n):
        m = 0
        for j, L in enumerate(lines):
            if i in L:
                m |= 1 << j
        point_mask.append(m)
    point_lines = [tuple(j for j, L in enumerate(lines) if i in L) for i in range(n)]

    return {
        "q": q,
        "points": points,
        "lines": lines,
        "point_index": pindex,
        "line_index": lindex,
        "line_mask": line_mask,
        "point_mask": point_mask,
        "point_lines": point_lines,
        "num_points": n,
        "num_lines": len(lines),
    }


def check_ovoid(geo, chosen):
    """True iff the point set `chosen` meets every line in one constant number."""
    q = geo["q"]
    counts = set()
    sel = set(chosen)
    for L in geo["lines"]:
        counts.add(sum(1 for p in L if p in sel))
        if len(counts) > 1:
            return None
    return counts.pop() if counts else 0


def check_cover(geo, chosen):
    """True iff the line set `chosen` covers every point a constant number of times."""
    counts = set()
    sel = set(chosen)
    for i in range(geo["num_points"]):
        counts.add(sum(1 for L in geo["point_lines"][i] if L in sel))
        if len(counts) > 1:
            return None
    return counts.pop() if counts else 0


def main(argv):
    import json
    import sys

    q = int(argv[1]) if len(argv) > 1 else 7
    geo = build(q)
    print(json.dumps({
        "q": q,
        "num_points": geo["num_points"],
        "num_lines": geo["num_lines"],
        "expected": (q + 1) * (q * q + 1),
    }))
    return 0


if __name__ == "__main__":
    import sys

    sys.exit(main(sys.argv))
