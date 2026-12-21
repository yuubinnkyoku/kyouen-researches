#!/usr/bin/env python3
"""Board construction / loading for W(3,q) (symplectic generalised quadrangle).

Points  : canonical representatives of the 1-spaces of F_q^4, canon = scale so that
          the first non-zero coordinate is 1 (so point indices are sorted tuples).
Lines   : {<v,w> : w in v^perp} for a hyperbolic pair (v,w), 8 points for q=7.

The construction is the same one used by
research/experiments/tau-q7-and-w35-census-20261202/build_w37.py, so the q=7 board
built here must be identical to the shared reference board w37_board.txt.
`load_board` reads a board file of the format

    <npoints> <nlines>
    <p1 p2 ... p8>          (one line per row)
"""
import itertools
import sys
from pathlib import Path


def canon(v, Q):
    """Scale a non-zero vector over F_Q so that its first non-zero entry is 1."""
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero vector")


def build_board(Q, verbose=False):
    """Return (points, lines) of W(3,Q) as sorted lists of tuples / tuples of ints."""
    points = sorted({canon(v, Q) for v in itertools.product(range(Q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(points)}
    n = len(points)

    def bform(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q

    lines = set()
    for i in range(n):
        pi = points[i]
        for j in range(i + 1, n):
            if bform(pi, points[j]) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * pi[k] + b * points[j][k]) % Q for k in range(4))
                    span.add(idx[canon(w, Q)])
            if len(span) == Q + 1:
                lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    if verbose:
        print(f"q={Q}: {n} points, {len(lines)} lines, {len(lines[0])} points/line", file=sys.stderr)
    return points, lines


def write_board(path, points, lines):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        f.write(f"{len(points)} {len(lines)}\n")
        for L in lines:
            f.write(" ".join(map(str, L)) + "\n")
    return path


def load_board(path):
    """Read a board file -> (npoints, lines) with lines a list of lists of ints."""
    with open(path) as f:
        first = f.readline().split()
        npoints, nlines = int(first[0]), int(first[1])
        lines = []
        for row in f:
            row = row.split()
            if not row:
                continue
            lines.append([int(x) for x in row])
    if len(lines) != nlines:
        raise ValueError(f"{path}: header says {nlines} lines, found {len(lines)}")
    return npoints, lines


def check_board(npoints, lines):
    """Basic sanity: every point on q+1 lines, every line of size q+1, srg params."""
    q = len(lines[0]) - 1
    assert npoints == (q ** 3 + q ** 2 + q + 1), (npoints, q)
    assert len(lines) == npoints
    per_point = [[] for _ in range(npoints)]
    for li, L in enumerate(lines):
        assert len(L) == q + 1, (li, len(L))
        assert len(set(L)) == q + 1, li
        for p in L:
            per_point[p].append(li)
    for p, ls in enumerate(per_point):
        assert len(ls) == q + 1, (p, len(ls))
    # pairwise point degrees: lambda = q+1, mu = q-1  (srg(q^3+q^2+q+1, q^2+q, q+1, q-1))
    sets = [set(L) for L in lines]
    lam = mu = None
    for a in range(min(npoints, 60)):
        for b in range(a + 1, min(npoints, 60)):
            c = sum(1 for s in sets if a in s and b in s)
            if c:
                lam = c if lam is None else lam
                assert c == q + 1, (a, b, c)
            else:
                mu = c if mu is None else mu
    return {"q": q, "points": npoints, "lines": len(lines), "line_size": q + 1,
            "lines_per_point": q + 1, "lambda_on_line": lam, "mu_off_line": mu}


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--compare", default=None, help="existing board file to compare against")
    args = ap.parse_args()
    pts, lns = build_board(args.q, verbose=True)
    write_board(args.out, pts, lns)
    print("wrote", args.out)
    if args.compare:
        n2, l2 = load_board(args.compare)
        same = (n2 == len(pts) and [list(x) for x in lns] == l2)
        print(f"compare with {args.compare}: identical = {same} "
              f"({n2} points, {len(l2)} lines)")
        if not same:
            sys.exit(1)
