"""Self-contained model of W(3,q) and spread / cover searches.

Points of W(3,q) are the 1-dimensional subspaces of F_q^4 (so all points of
PG(3,q)); lines are the totally isotropic 2-dimensional subspaces for the
symplectic form

    B(x, y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 .

Everything is exact integer arithmetic mod q (q prime).

Terminology used here:
  k-cover  : a set of lines such that every point lies on exactly k of them.
  spread   : a 1-cover  (equivalently a set of q^2+1 pairwise skew lines
             meeting every point once).
  m-ovoid  : a set of points meeting every line in exactly m points.
  The dual generalized quadrangle of W(3,q) is Q(4,q), so a k-cover of
  W(3,q) is a k-ovoid of Q(4,q).

Usage:
  python w37geo.py --q 7 --mode search
"""

import argparse
import json
import sys
import time


# ---------------------------------------------------------------- finite field

def normalize(v, q):
    """Normalise a nonzero vector so that its first nonzero entry is 1."""
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q) if q > 2 else 1
            return tuple((x * inv) % q for x in v)
    raise ValueError("zero vector")


def build(q):
    """Return (points, point_index, lines) with lines as sorted tuples of indices."""
    pts = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    v = (a, b, c, d)
                    if any(v):
                        pts.append(v)
    # keep one representative per projective class, in a canonical order
    seen = {}
    for v in pts:
        n = normalize(v, q)
        if n not in seen:
            seen[n] = None
    points = sorted(seen)
    index = {p: i for i, p in enumerate(points)}

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    # for each point, the other points joined to it by an isotropic line
    lines = set()
    n = len(points)
    for i in range(n):
        x = points[i]
        for j in range(i + 1, n):
            y = points[j]
            if B(x, y):
                continue
            # the totally isotropic 2-space spanned by x, y
            members = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * x[k] + b * y[k]) % q for k in range(4))
                    members.add(index[normalize(w, q)])
            if len(members) == q + 1:
                lines.add(tuple(sorted(members)))
    return points, index, sorted(lines)


def incidence(q):
    points, index, lines = build(q)
    point_lines = [[] for _ in points]
    for li, ln in enumerate(lines):
        for p in ln:
            point_lines[p].append(li)
    return points, lines, point_lines


# ---------------------------------------------------------------- exact cover

class CoverSearch:
    """Exact-cover search for k-covers with k = 1 (DLX-style, MRV branching)."""

    def __init__(self, points, lines, point_lines):
        self.n = len(points)
        self.lines = lines
        self.point_lines = point_lines
        self.nodes = 0

    def one_cover(self, allowed, forbidden_used=()):
        """Find one k=1 cover using only `allowed` line indices."""
        n = self.n
        masks = {}
        for li in allowed:
            m = 0
            for p in self.lines[li]:
                m |= 1 << p
            masks[li] = m
        full = (1 << n) - 1
        counted = [0] * n
        chosen = []
        best = [None]

        def rec(covered, cnt):
            self.nodes += 1
            if self.nodes % 200000 == 0:
                best[0] = None
            if covered == full:
                return True
            # pick the uncovered point with the fewest available lines
            pick = -1
            pickc = None
            for p in range(n):
                if (covered >> p) & 1:
                    continue
                cand = [li for li in self.point_lines[p]
                        if li in masks and not (masks[li] & covered) and used[li] == 0]
                if not cand:
                    return False
                if pickc is None or len(cand) < len(pickc):
                    pick, pickc = p, cand
                    if len(cand) == 1:
                        break
            for li in pickc:
                used[li] = 1
                chosen.append(li)
                if rec(covered | masks[li], cnt + 1):
                    return True
                chosen.pop()
                used[li] = 0
            return False

        used = {li: 0 for li in masks}
        ok = rec(0, 0)
        return (list(chosen) if ok else None)

    def count_covers(self, allowed, cap=10 ** 9):
        """Count k=1 covers using only `allowed` lines (up to `cap`)."""
        n = self.n
        masks = {}
        for li in allowed:
            m = 0
            for p in self.lines[li]:
                m |= 1 << p
            masks[li] = m
        full = (1 << n) - 1
        total = [0]

        def rec(covered):
            self.nodes += 1
            if covered == full:
                total[0] += 1
                return
            if total[0] >= cap:
                return
            pick = -1
            pickc = None
            for p in range(n):
                if (covered >> p) & 1:
                    continue
                cand = [li for li in self.point_lines[p]
                        if li in masks and not (masks[li] & covered) and used[li] == 0]
                if not cand:
                    return
                if pickc is None or len(cand) < len(pickc):
                    pick, pickc = p, cand
                    if len(cand) == 1:
                        break
            for li in pickc:
                used[li] = 1
                rec(covered | masks[li])
                used[li] = 0
                if total[0] >= cap:
                    return

        used = {li: 0 for li in masks}
        rec(0)
        return total[0]


def verify_cover(lines, chosen, k):
    counts = [0] * sum(1 for _ in set(p for li in chosen for p in lines[li]))
    npts = 1 + max(p for li in chosen for p in lines[li])
    counts = [0] * npts
    for li in chosen:
        if len(set(lines[li])) != len(lines[li]):
            return False
        for p in lines[li]:
            counts[p] += 1
    return all(c == k for c in counts)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--mode", default="search")
    ap.add_argument("--cap", type=int, default=10 ** 9)
    args = ap.parse_args(argv)

    t0 = time.time()
    points, lines, point_lines = incidence(args.q)
    q = args.q
    out = {
        "q": q,
        "num_points": len(points),
        "num_lines": len(lines),
        "expected_points": (q ** 3 + q ** 2 + q + 1),
        "expected_lines": (q + 1) * (q ** 2 + 1),
        "degree_check": all(len(pl) == q + 1 for pl in point_lines),
        "line_size_check": all(len(ln) == q + 1 for ln in lines),
    }
    assert out["num_points"] == out["expected_points"], out
    assert out["num_lines"] == out["expected_lines"], out
    assert out["degree_check"] and out["line_size_check"], out

    search = CoverSearch(points, lines, point_lines)

    if args.mode == "search":
        first = search.one_cover(range(len(lines)))
        out["spread_found"] = first is not None
        out["search_nodes_1"] = search.nodes
        if first is not None:
            out["spread_size"] = len(first)
            out["spread_is_cover"] = verify_cover(lines, first, 1)
            allowed = [li for li in range(len(lines)) if li not in set(first)]
            sn = search.nodes
            second = search.one_cover(allowed)
            out["disjoint_spread_found"] = second is not None
            out["search_nodes_2"] = search.nodes - sn
            if second is not None:
                out["disjoint_spread_is_cover"] = verify_cover(lines, second, 1)
                union = sorted(set(first) | set(second))
                out["union_size"] = len(union)
                out["union_is_2cover"] = verify_cover(lines, union, 2)
                allowed3 = [li for li in range(len(lines))
                            if li not in set(union)]
                sn = search.nodes
                third = search.one_cover(allowed3)
                out["third_disjoint_spread_in_this_branch"] = third is not None
                out["search_nodes_3"] = search.nodes - sn
                out["spreads"] = [sorted(first), sorted(second)]
    elif args.mode == "count":
        n = search.count_covers(range(len(lines)), cap=args.cap)
        out["spread_count_capped"] = n
        out["capped"] = n >= args.cap
        out["nodes"] = search.nodes

    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
