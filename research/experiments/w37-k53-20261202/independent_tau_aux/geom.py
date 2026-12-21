"""Build W(3,q) from B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 over F_q.

Points  = canonical representatives of non-zero vectors (first non-zero coord = 1).
Lines   = totally isotropic 2-spaces = spans of orthogonal isotropic point pairs.

Verifies the q=7 board against
research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt
and derives the 11200 collinear pairs.

Writes geom_q{q}.json  (n, q, lines, pairs, perp, stats).
"""
import json
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF_BOARD = (HERE.parent.parent / "tau-q7-and-w35-census-20261202" / "w37_board.txt")


def inv(a, q):
    return pow(a, q - 2, q)


def canonical(v, q):
    """v a 4-tuple over F_q; return canonical tuple or None if zero."""
    for c in v:
        if c % q:
            s = inv(c % q, q)
            return tuple((x * s) % q for x in v)
    return None


def bilin(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build(q):
    pts = []
    seen = set()
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if (a, b, c, d) == (0, 0, 0, 0):
                        continue
                    p = canonical((a, b, c, d), q)
                    if p not in seen:
                        seen.add(p)
                        pts.append(p)
    pts.sort()
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    assert n == q ** 3 + q ** 2 + q + 1, (n, q)
    iso = [p for p in pts if bilin(p, p, q) == 0]
    iso_set = set(iso)

    lines = set()
    for u, v in combinations(iso, 2):
        if bilin(u, v, q) != 0:
            continue
        span = set()
        for a in range(q):
            for b in range(q):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * u[i] + b * v[i]) % q for i in range(4))
                span.add(idx[canonical(w, q)])
        if len(span) == q + 1:
            lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    return pts, idx, lines, iso_set, n


def collinear_pairs(lines):
    P = set()
    for L in lines:
        for a, b in combinations(L, 2):
            P.add((a, b))
    return sorted(P)


def perp_sets(n, lines):
    P = [set() for _ in range(n)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    P[a].add(b)
    return [sorted(s) for s in P]


def main():
    for q in (3, 5, 7):
        pts, idx, lines, iso, n = build(q)
        # sanity: regularity
        per_pt = [0] * n
        for L in lines:
            for p in L:
                per_pt[p] += 1
        pairs = collinear_pairs(lines)
        stats = {
            "q": q, "n": n, "num_lines": len(lines), "pts_per_line": len(lines[0]),
            "lines_per_pt": sorted(set(per_pt)),
            "num_pairs": len(pairs),
            "pairs_per_pt": 2 * len(pairs) // n,
        }
        out = {"q": q, "n": n, "lines": [list(L) for L in lines],
               "pairs": [list(p) for p in pairs],
               "perp": perp_sets(n, lines), "stats": stats}
        if q == 7:
            ref = REF_BOARD.read_text().split()
            ref_n, ref_m = int(ref[0]), int(ref[1])
            body = [int(x) for x in ref[2:]]
            ref_lines = [tuple(sorted(body[i * 8:(i + 1) * 8])) for i in range(ref_m)]
            stats["ref_header"] = [ref_n, ref_m]
            stats["identical_in_order"] = ref_lines == [tuple(L) for L in lines]
            stats["identical_as_set"] = set(ref_lines) == set(tuple(L) for L in lines)
        (HERE / f"geom_q{q}.json").write_text(
            json.dumps(out) + "\n")
        print(json.dumps(stats))
        if q == 7:
            assert stats["identical_in_order"], "BOARD MISMATCH"
            assert stats["num_pairs"] == 11200, stats["num_pairs"]
            assert stats["pairs_per_pt"] == 56
    print("OK")


if __name__ == "__main__":
    sys.exit(main())
