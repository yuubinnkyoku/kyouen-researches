"""Independent recheck of the fixed-shape table in K1736.

K1736 records, for each of K1734's twelve representatives, the number of fixed
points and fixed lines together with the number of fixed points carried by each
fixed line.  Those numbers are used there to exclude classes, so they must be
reproduced from scratch with a different implementation.

Two things are checked.

1. Every representative really has the stated order and really is a similitude
   (g^T J g = lambda J with lambda != 0), so the "order 3 / 5 / 7" labels are
   not taken from the filenames.

2. Fixed projective points are counted from the definition: a point of PG(3,7)
   is fixed iff some representative vector is an eigenvector with eigenvalue in
   F_7.  For a projective transformation of PG(3,7) the fixed point count must be
   one of 0, 1, 8, 57 (from eigenvalue multiplicities), so any other value means
   the recorded table is measuring something else.
"""
import json
from itertools import product
from pathlib import Path

Q = 7
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "w37-odd-order-symmetry-20261206" / "output"
TAB = HERE.parent / "w37-trivial-stabiliser-20261206" / "output"

J = [0, 0, 1, 0, 0, 0, 0, 1, (Q - 1), 0, 0, 0, 0, (Q - 1), 0, 0]
IDENT = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]


def bilin(x, y, q=Q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def canon(v, q=Q):
    """Normalise a nonzero vector to the unique representative with first
    nonzero coordinate equal to 1; this is the projective point."""
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError("zero vector")


def matmul(a, b, q=Q):
    return [sum(a[4 * i + k] * b[4 * k + j] for k in range(4)) % q
            for i in range(4) for j in range(4)]


def transpose(m, q=Q):
    return [m[4 * j + i] for i in range(4) for j in range(4)]


def apply(m, x, q=Q):
    return tuple(sum(m[4 * i + k] * x[k] for k in range(4)) % q for i in range(4))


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


def main():
    pts, lines = geometry()
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {s: i for i, s in enumerate(lines)}
    assert (len(pts), len(lines)) == (400, 400), (len(pts), len(lines))

    reps = []
    for c in json.load(open(SRC / "classes.json"))["classes"]:
        reps.append((c["name"], c["order"],
                     [x for row in c["matrix"] for x in row]))
    for e in json.load(open(SRC / "extra_classes.json")):
        reps.append((e["name"], e["order"], [x for row in e["matrix"] for x in row]))

    recorded = json.load(open(TAB / "fixed_shapes.json"))
    rows = []
    for name, order, m in reps:
        # true multiplicative order by repeated multiplication
        true_order = None
        cur = list(IDENT)
        for k in range(1, 25):
            cur = matmul(cur, m)
            if cur == IDENT:
                true_order = k
                break
        # similitude multiplier
        prod = matmul(matmul(transpose(m), J), m)
        mult, lam_ok = None, False
        for i in range(16):
            if J[i]:
                mult = (prod[i] * pow(J[i], Q - 2, Q)) % Q
                break
        lam_ok = all((prod[i] - mult * J[i]) % Q == 0 for i in range(16))

        pp = [pos[canon(apply(m, x))] for x in pts]
        lp = [lindex[frozenset(pp[i] for i in s)] for s in lines]
        assert all(len(set(pp[i] for i in s)) == Q + 1 for s in lines)
        fixed_pts = [i for i in range(400) if pp[i] == i]
        fixed_lns = [i for i in range(400) if lp[i] == i]
        per_line = [len([p for p in lines[i] if pp[p] == p]) for i in fixed_lns]
        rec = recorded[name]
        rows.append(dict(
            name=name, order=order, true_order=true_order,
            multiplier=mult, similitude=lam_ok,
            fixed_points=len(fixed_pts), fixed_lines=len(fixed_lns),
            points_per_fixed_line=sorted(set(per_line)),
            recorded_fixed_points=rec["fixed_points"],
            recorded_fixed_lines=rec["fixed_lines"],
            agrees=(len(fixed_pts) == rec["fixed_points"]
                    and len(fixed_lns) == rec["fixed_lines"]),
        ))
        r = rows[-1]
        print(f"{name:9s} order={order} true={true_order} mult={mult} "
              f"fixpts={r['fixed_points']:3d} (rec {r['recorded_fixed_points']:3d}) "
              f"fixlines={r['fixed_lines']:3d} (rec {r['recorded_fixed_lines']:3d}) "
              f"per-line={r['points_per_fixed_line']} agrees={r['agrees']}")

    # the only possible fixed-point counts for a projectivity of PG(3,7)
    allowed = {0, 1, 8, 57}
    bad = [r["name"] for r in rows if r["fixed_points"] not in allowed]
    print(f"\nfixed-point counts outside {sorted(allowed)}: {bad}")
    out = dict(rows=rows, allowed_fixed_point_counts=sorted(allowed),
               outside_allowed=bad,
               all_agree=all(r["agrees"] for r in rows))
    json.dump(out, open(HERE / "output" / "recheck.json", "w"), indent=1)


if __name__ == "__main__":
    (HERE / "output").mkdir(exist_ok=True)
    main()
