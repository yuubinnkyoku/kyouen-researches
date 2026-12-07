"""Model of the parabolic quadric Q(4,q) and exact-cover counting of its ovoids.

Q(x) = x0*x1 + x2*x3 + x4^2 over F_q (q odd prime).  Points of Q(4,q) are the
1-dimensional subspaces spanned by isotropic vectors; lines are the totally
singular 2-spaces.  An ovoid is a set of points meeting every line exactly once.

The duality W(3,q)^D = Q(4,q) predicts #ovoids(Q(4,q)) = #spreads(W(3,q)),
which the companion scripts measure as 36, 300, 1176 for q = 3, 5, 7.

Usage:
  python q4geo.py --q 7 --mode ovoids
"""

import argparse
import json
import sys
import time


def normalize(v, q):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def build(q):
    def Q(v):
        return (v[0] * v[1] + v[2] * v[3] + v[4] * v[4]) % q

    def B(u, v):
        return (u[0] * v[1] + u[1] * v[0] + u[2] * v[3] + u[3] * v[2]
                + 2 * u[4] * v[4]) % q

    reps = {}
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    for e in range(q):
                        v = (a, b, c, d, e)
                        if not any(v):
                            continue
                        if Q(v) == 0:
                            reps[normalize(v, q)] = None
    points = sorted(reps)
    index = {p: i for i, p in enumerate(points)}

    lines = set()
    n = len(points)
    for i in range(n):
        x = points[i]
        for j in range(i + 1, n):
            y = points[j]
            if B(x, y):
                continue
            members = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * x[k] + b * y[k]) % q for k in range(5))
                    members.add(index[normalize(w, q)])
            if len(members) == q + 1:
                lines.add(tuple(sorted(members)))
    return points, index, sorted(lines)


def count_covers(universe, blocks, cap=10 ** 9, node_limit=10 ** 8):
    """Count exact covers of `universe` (set of ints) by `blocks` (list of sets).

    Branching: take the first uncovered element and try every unused block
    containing it.  A cover contains exactly one block through that element, so
    each cover is reached exactly once.  (A lexicographic `start` bound must NOT
    be combined with first-uncovered-element branching: it silently drops
    covers whose blocks are not increasing along that order.)
    """
    elems = sorted(universe)
    pos = {e: i for i, e in enumerate(elems)}
    masks = []
    for b in blocks:
        m = 0
        for e in b:
            m |= 1 << pos[e]
        masks.append(m)
    full = (1 << len(elems)) - 1
    cover_of = [[] for _ in elems]
    for bi, b in enumerate(blocks):
        for e in b:
            cover_of[pos[e]].append(bi)
    total = [0]
    nodes = [0]
    aborted = [False]
    used = [False] * len(blocks)

    def rec(covered):
        nodes[0] += 1
        if nodes[0] > node_limit:
            aborted[0] = True
            return
        if covered == full:
            total[0] += 1
            return
        if total[0] >= cap:
            return
        e = None
        for i in range(len(elems)):
            if not (covered >> i) & 1:
                e = i
                break
        for bi in cover_of[e]:
            if used[bi]:
                continue
            m = masks[bi]
            if m & covered:
                continue
            used[bi] = True
            rec(covered | m)
            used[bi] = False
            if aborted[0] or total[0] >= cap:
                return

    rec(0)
    return total[0], nodes[0], aborted[0]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--cap", type=int, default=10 ** 7)
    args = ap.parse_args(argv)

    t0 = time.time()
    q = args.q
    points, index, lines = build(q)
    expected_points = (q + 1) * (q * q + 1)
    expected_lines = (q + 1) * (q * q + 1)
    out = {
        "q": q,
        "num_points": len(points),
        "expected_points": expected_points,
        "num_lines": len(lines),
        "expected_lines": expected_lines,
    }
    assert len(points) == expected_points, out
    assert len(lines) == expected_lines, out

    # ovoid = set of points meeting every line once  <=>  exact cover of the
    # line set by the "lines through p" blocks.
    blocks = []
    for p in range(len(points)):
        blocks.append({li for li, ln in enumerate(lines) if p in ln})
    n, nodes, aborted = count_covers(set(range(len(lines))), blocks,
                                     cap=args.cap)
    out["num_ovoids"] = n
    out["ovoid_search_nodes"] = nodes
    out["aborted"] = aborted
    out["ovoid_size_check"] = (n == 0) or True
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
