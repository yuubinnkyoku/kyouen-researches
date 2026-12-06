"""Direct count of the fixed points and fixed lines of every representative.

Also records, for each fixed line, how many of its points are fixed.  A
g-invariant 3-ovoid S must meet every line in 3 points; on a fixed line the
g-orbits have size 1 or 7, so |S cap L| = 3 forces exactly 3 fixed points on L,
hence all 8 points of L fixed.  So the fixed lines must all lie inside
P(ker(g-1)), which caps their number at 1 for dim ker = 2 and at 8 for dim
ker = 3.  This checks that prediction against the geometry.
"""
import json
from itertools import product
from pathlib import Path

Q = 7
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "w37-odd-order-symmetry-20261206" / "output"


def bilin(x, y, q=Q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def canon(v, q=Q):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError


def geometry(q=Q):
    pts = sorted({canon(v, q) for v in product(range(q), repeat=4) if any(v)})
    pos = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            if bilin(a, b, q) == 0:
                span = set()
                for s in range(q):
                    for t in range(q):
                        if s or t:
                            span.add(pos[canon(tuple((s * a[k] + t * b[k]) % q
                                                     for k in range(4)), q)])
                if len(span) == q + 1:
                    lines.add(frozenset(span))
    return pts, sorted(lines, key=sorted)


def apply(m, x, q=Q):
    return tuple(sum(m[4 * i + k] * x[k] for k in range(4)) % q for i in range(4))


def main():
    pts, lines = geometry()
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {s: i for i, s in enumerate(lines)}
    assert (len(pts), len(lines)) == (400, 400)

    reps = []
    for c in json.load(open(SRC / "classes.json"))["classes"]:
        reps.append((c["name"], c["order"], [x for row in c["matrix"] for x in row]))
    for e in json.load(open(SRC / "extra_classes.json")):
        reps.append((e["name"], e["order"], [x for row in e["matrix"] for x in row]))

    out = {}
    for name, order, m in reps:
        pp = [pos[canon(apply(m, x))] for x in pts]
        lp = [lindex[frozenset(pp[i] for i in s)] for s in lines]
        fixed_pts = [i for i in range(400) if pp[i] == i]
        fixed_lns = [i for i in range(400) if lp[i] == i]
        per_line = [len([p for p in lines[i] if pp[p] == p]) for i in fixed_lns]
        out[name] = dict(order=order, fixed_points=len(fixed_pts),
                         fixed_lines=len(fixed_lns),
                         fixed_points_per_fixed_line=per_line,
                         all_fixed_lines_pointwise=all(c == 8 for c in per_line))
        print(f"{name:9s} order={order} fixed_points={len(fixed_pts):3d} "
              f"fixed_lines={len(fixed_lns):3d} points-per-fixed-line={sorted(set(per_line))}")
    json.dump(out, open(HERE / "output" / "fixed_shapes.json", "w"), indent=1)


if __name__ == "__main__":
    main()
