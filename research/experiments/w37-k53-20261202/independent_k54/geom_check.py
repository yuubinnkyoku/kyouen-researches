"""Independent rebuild of W(3,7) from coordinates + check of the two input files.

Read-only w.r.t. the inputs.  Nothing here imports any other experiment's code: the board
and the spread are rebuilt from F_7^4, then compared as sets with the saved files.

Usage:
    python geom_check.py                 # rebuild + verify inputs, print facts
    python geom_check.py FILE [FILE..]   # additionally verify candidate point sets
                                         # (one candidate per line: ids separated by space)
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

Q = 7

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
CENSUS = REPO / "research/experiments/tau-q7-and-w35-census-20261202"
BOARD_TXT = CENSUS / "w37_board.txt"
SPREAD_TXT = CENSUS / "independent_q7_machinery/spread_w37.txt"


# ---------------------------------------------------------------- geometry
def canon(v):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero vector")


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


PTS = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
IDX = {p: i for i, p in enumerate(PTS)}
NP = len(PTS)


def build_lines():
    """All totally isotropic 2-spaces, via: for every point p and every other point a with
    B(p, a) = 0, the projective line <p,a> is closed and kept iff all its points are pairwise
    B-orthogonal (that is the definition, checked literally)."""
    lines = set()
    for ip, p in enumerate(PTS):
        for a in PTS:
            if a == p or B(p, a) != 0:
                continue
            pl = set()
            for s in range(Q):
                for t in range(Q):
                    if s == 0 and t == 0:
                        continue
                    pl.add(IDX[canon(tuple((s * p[k] + t * a[k]) % Q for k in range(4)))])
            if len(pl) != Q + 1:
                raise AssertionError("projective line of wrong size")
            pl = sorted(pl)
            if all(B(PTS[u], PTS[v]) == 0 for u in pl for v in pl):
                lines.add(tuple(pl))
    return sorted(lines)


def load_board(path):
    toks = path.read_text().split()
    npts, nlin = int(toks[0]), int(toks[1])
    body = list(map(int, toks[2:]))
    assert len(body) == nlin * (Q + 1), (len(body), nlin)
    return npts, [tuple(body[i * (Q + 1):(i + 1) * (Q + 1)]) for i in range(nlin)]


def load_spread(path, lines):
    """spread_w37.txt holds 50 *line indices* (not point ids): it is a spread of lines."""
    ids = [int(x) for x in path.read_text().split()]
    assert len(ids) == 50, len(ids)
    assert len(set(ids)) == 50
    return [tuple(lines[i]) for i in ids]


def main(argv):
    LINES = build_lines()
    assert len(LINES) == 400, len(LINES)
    npts, board = load_board(BOARD_TXT)
    assert npts == NP == 400
    assert sorted(board) == LINES, "saved board != independent rebuild"
    spread = load_spread(SPREAD_TXT, board)
    assert len(spread) == 50 and all(len(s) == 8 for s in spread)
    cov = [p for s in spread for p in s]
    assert sorted(cov) == list(range(NP)), "spread does not partition the points"
    lset = set(LINES)
    assert all(tuple(sorted(s)) in lset for s in spread), "spread rows are not lines"

    # per point: incidence, perp
    onl = [set() for _ in range(NP)]
    for li, L in enumerate(LINES):
        for p in L:
            onl[p].add(li)
    assert {len(onl[p]) for p in range(NP)} == {8}
    perp = [sum(1 for q in range(NP) if q == p or B(PTS[p], PTS[q]) == 0) for p in range(NP)]
    assert set(perp) == {57}
    npairs = 0
    for p in range(NP):
        for q in range(p + 1, NP):
            if B(PTS[p], PTS[q]) == 0:
                npairs += 1
    print(f"points={NP} lines={len(LINES)} pts/line={len(LINES[0])} lines/pt=8 "
          f"perp={perp[0]} collinear_pairs={npairs}")
    print("board file == independent rebuild: OK;  spread file is a spread: OK")

    # the spread-line / non-spread-line split and the (transversal, extras) structure
    sp_lines = {tuple(sorted(s)) for s in spread}
    nonspread = [L for L in LINES if L not in sp_lines]
    print(f"non-spread lines = {len(nonspread)}")
    cls = {}
    for ci, s in enumerate(spread):
        for p in s:
            cls[p] = ci
    # each non-spread line meets each spread class at most once
    for L in nonspread:
        assert len({cls[p] for p in L}) == 8
    # two points of the same class are joined by the spread line -> never by a non-spread line
    onl_ns = [set() for _ in range(NP)]
    for L in nonspread:
        for p in L:
            onl_ns[p].add(tuple(L))
    for ci, s in enumerate(spread):
        for p, q in itertools.combinations(s, 2):
            assert not (onl_ns[p] & onl_ns[q]), "same-class pair on a non-spread line"

    # ------------------------------------------------------------ candidate check
    ok = True
    for f in argv:
        path = Path(f)
        n = 0
        for ln in path.read_text().splitlines():
            ids = [int(x) for x in ln.split()]
            if not ids:
                continue
            n += 1
            assert len(set(ids)) == len(ids), f"{f}: repeated id"
            S = set(ids)
            unc = [li for li, L in enumerate(LINES) if not (S & set(L))]
            hist = {}
            for L in LINES:
                c = len(S & set(L))
                hist[c] = hist.get(c, 0) + 1
            print(f"{f} cand#{n}: |S|={len(S)} distinct=OK uncovered={len(unc)} "
                  f"hist={dict(sorted(hist.items()))}"
                  + ("" if not unc else f" uncovered_ids={unc[:40]}"))
            ok = ok and (len(unc) == 0)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
