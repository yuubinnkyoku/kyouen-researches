"""Board builder for W(3,5) = GQ(5,5).

Points: canonical representatives of 1-dimensional subspaces of F_5^4,
        first nonzero coordinate = 1.
Form:   B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 5).
Lines:  totally isotropic 2-spaces (6 points each).

The point ordering is configurable so we can identify which natural
lexicographic convention the stored ovoid JSON uses.
"""

import itertools
import json
from collections import Counter

P = 5
INV = {1: 1, 2: 3, 3: 2, 4: 4}


def canon(v):
    """Canonical representative of the 1-space of v (first nonzero -> 1)."""
    for x in v:
        if x % P:
            f = INV[x % P]
            return tuple((y * f) % P for y in v)
    raise ValueError("zero vector")


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def all_points(order):
    """All canonical 1-space representatives in the requested order."""
    vset = set()
    for v in itertools.product(range(P), repeat=4):
        if any(v):
            vset.add(canon(v))
    assert len(vset) == 156, len(vset)
    if order == "lex_asc":
        return sorted(vset)
    if order == "lex_desc":
        return sorted(vset, reverse=True)
    if order == "code_asc":
        return sorted(vset, key=lambda v: v[0] + 5 * v[1] + 25 * v[2] + 125 * v[3])
    if order == "code_desc":
        return sorted(vset, key=lambda v: -(v[0] + 5 * v[1] + 25 * v[2] + 125 * v[3]))
    raise ValueError(order)


def build_board(order="lex_asc"):
    pts = all_points(order)
    n = len(pts)
    idx = {v: i for i, v in enumerate(pts)}
    code = {}
    for i, v in enumerate(pts):
        code[v[0] + 5 * v[1] + 25 * v[2] + 125 * v[3]] = i

    def point_index(vec):
        v = canon(vec)
        return idx[v]

    lines = []
    seen = set()
    for i in range(n):
        u = pts[i]
        for j in range(i + 1, n):
            v = pts[j]
            if B(u, v) != 0:
                continue
            vecs = [u, v] + [tuple((u[k] + t * v[k]) % P for k in range(4)) for t in range(1, P)]
            line = frozenset(point_index(x) for x in vecs)
            assert len(line) == 6
            if line not in seen:
                seen.add(line)
                lines.append(sorted(line))
    lines.sort()

    pt_lines = [[] for _ in range(n)]
    for li, line in enumerate(lines):
        for q in line:
            pt_lines[q].append(li)

    neighbours = [set() for _ in range(n)]
    for line in lines:
        for a in line:
            neighbours[a].update(line)
    for a in range(n):
        neighbours[a].discard(a)

    return {
        "points": pts,
        "index": idx,
        "lines": lines,
        "pt_lines": pt_lines,
        "neighbours": neighbours,
    }


def validate(board):
    pts = board["points"]
    lines = board["lines"]
    pt_lines = board["pt_lines"]
    nb = board["neighbours"]
    assert len(pts) == 156
    assert len(lines) == 156
    assert all(len(L) == 6 for L in lines)
    assert all(len(pt_lines[p]) == 6 for p in range(156))
    assert all(len(nb[p]) == 30 for p in range(156))
    # each line pair determines the line uniquely
    pairs = set()
    for line in lines:
        for a, b in itertools.combinations(line, 2):
            assert (a, b) not in pairs
            pairs.add((a, b))
    assert len(pairs) == 156 * 15
    return {
        "points": 156,
        "lines": 156,
        "points_per_line": 6,
        "lines_per_point": 6,
        "degree": 30,
        "pairs_on_a_line": len(pairs),
    }


def line_counts(board, S):
    Sset = set(S)
    return [len(Sset.intersection(L)) for L in board["lines"]]


def is_2ovoid(board, S):
    return len(S) == 52 and all(c == 2 for c in line_counts(board, S))


def common_neighbour_histogram(board, S):
    """Multiset of |N_S(a) cap N_S(b)| over ALL unordered pairs of S.

    N_S(a) = points of S collinear with a (induced collinearity graph).
    Values should sum to C(52,2) = 1326.
    """
    Sset = set(S)
    NS = {a: board["neighbours"][a] & Sset for a in S}
    hist = Counter()
    for a, b in itertools.combinations(sorted(S), 2):
        hist[len(NS[a] & NS[b])] += 1
    return dict(sorted(hist.items()))


def four_cycles_from_hist(hist):
    """Number of 4-cycles = (1/2) * sum_pairs C(c,2)."""
    total = 0
    for c, n in hist.items():
        if c >= 2:
            total += n * (c * (c - 1) // 2)
    assert total % 2 == 0, total
    return total // 2


def hist_key(hist):
    return ",".join(f"{k}:{v}" for k, v in sorted(hist.items()))


def main():
    stored = json.load(open(
        r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments"
        r"\cis-constant-intersection-20261201\output\w35_ovoid.json"))["points"]
    print("stored size:", len(stored), "contains 0:", 0 in stored)
    for order in ["lex_asc", "lex_desc", "code_asc", "code_desc"]:
        b = build_board(order)
        info = validate(b)
        counts = line_counts(b, stored)
        ok = len(set(counts)) == 1 and counts[0] == 2
        print("order", order, "valid board", info["lines"], "stored is 2-ovoid:", ok,
              "min/max line count:", min(counts), max(counts))
        if ok:
            h = common_neighbour_histogram(b, stored)
            print("   histogram:", h, "sum:", sum(h.values()),
                  "4cycles:", four_cycles_from_hist(h))
            print("   point0 coords:", b["points"][0])


if __name__ == "__main__":
    main()
