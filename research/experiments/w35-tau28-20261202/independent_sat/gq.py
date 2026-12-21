"""GQ(5,5)=W(3,5) incidence model + spread construction + verification.

Board format: first two tokens np, nl; then nl*6 point indices (0-based).
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOARD = ROOT / "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt"


def read_board(p=BOARD):
    toks = Path(p).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return np_, [vals[i * 6:(i + 1) * 6] for i in range(nl)]


NP, LINES = read_board()
NL = len(LINES)
assert NP == 156 and NL == 156, (NP, NL)

LINE_SETS = [frozenset(L) for L in LINES]
# lines_through[p] = list of line indices
LINES_THROUGH = [[] for _ in range(NP)]
for li, L in enumerate(LINE_SETS):
    for p in L:
        LINES_THROUGH[p].append(li)
POINTS_THROUGH = None  # unused

# incidence matrix as sets
PT = [set() for _ in range(NP)]
for li, L in enumerate(LINE_SETS):
    for p in L:
        PT[p].add(li)


def collinear(p, q):
    return bool(PT[p] & PT[q])


def check_srg():
    """Basic structural sanity: 6 pts/line, 6 lines/pt, unique line per pair, srg params."""
    assert all(len(L) == 6 for L in LINE_SETS)
    assert all(len(LINES_THROUGH[p]) == 6 for p in range(NP))
    # GQ(5,5): two points lie on AT MOST one line (0 if non-collinear)
    for p in range(NP):
        for q in range(p + 1, NP):
            common = PT[p] & PT[q]
            assert len(common) <= 1, (p, q, common)
    ncol = sum(1 for L in LINE_SETS for _ in range(0))
    ncoll = sum(len(PT[p] & PT[q]) for p in range(NP) for q in range(p + 1, NP))
    assert ncoll == 156 * 15, ncoll
    # srg(156,30,4,6): every point has 30 neighbours, adjacent pairs have 4 common, non-adj 6
    nb = [set() for _ in range(NP)]
    for L in LINE_SETS:
        for p in L:
            nb[p] |= (L - {p})
    assert all(len(nb[p]) == 30 for p in range(NP))
    for p in range(NP):
        for q in range(p + 1, NP):
            c = len(nb[p] & nb[q])
            assert c == (4 if q in nb[p] else 6), (p, q, c)
    return True


def build_spread():
    """Greedy exact cover: repeatedly take lowest uncovered point, pick the lowest
    line through it that is disjoint from all chosen lines."""
    covered = set()
    spread = []
    for p in range(NP):
        if p in covered:
            continue
        chosen = None
        for li in LINES_THROUGH[p]:
            L = LINE_SETS[li]
            if L & covered:
                continue
            chosen = li
            break
        assert chosen is not None, ("no disjoint line for point", p)
        spread.append(chosen)
        covered |= LINE_SETS[chosen]
    assert len(covered) == NP, len(covered)
    assert len(spread) == 26, len(spread)
    # pairwise disjoint by construction, re-verify
    for a in range(len(spread)):
        for b in range(a + 1, len(spread)):
            assert not (LINE_SETS[spread[a]] & LINE_SETS[spread[b]]), (a, b)
    return spread


def verify_blocking(C):
    C = set(C)
    miss = [li for li, L in enumerate(LINE_SETS) if not (L & C)]
    return (len(miss) == 0), miss


def line_counts(C):
    return [len(L & set(C)) for L in LINE_SETS]


if __name__ == "__main__":
    print("board ok:", NP, NL)
    print("check_srg:", check_srg())
    S = build_spread()
    print("spread lines:", S)
    print("num classes:", len(S))
    allp = set()
    for li in S:
        allp |= LINE_SETS[li]
    print("coverage:", len(allp))
    W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
           90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
    ok, miss = verify_blocking(W29)
    print("W29 blocking:", ok, "|W29| =", len(W29), "miss:", miss)
    lc = line_counts(W29)
    print("W29 line count distribution:", {k: lc.count(k) for k in sorted(set(lc))})
    print("W29 points per spread class:", [len(LINE_SETS[li] & set(W29)) for li in S])
