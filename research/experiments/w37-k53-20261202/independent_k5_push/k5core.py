"""Core board machinery for the W(3,7) K(5) push.

Board: 400 points, 400 lines, 8 points per line, 8 lines per point.
A "5-safe" set S has |S cap L| <= 5 for every line L.

WARNING (from the task): count |S cap L| via the point->lines table INC (derived from
the raw line lists), NOT by transposing LINES.
"""
import json
import numpy as np

BOARD = ("C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/"
         "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")
WITNESSES = ("C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/"
             "research/experiments/w37-k53-20261202/independent_ladder37/witnesses.json")


def load_board(path=BOARD):
    lines = []
    with open(path, "r", encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            vals = [int(x) for x in ln.split()]
            if len(vals) != 8:  # header line "400 400"
                continue
            lines.append(vals)
    L = np.array(lines, dtype=np.int32)
    nlines, width = L.shape
    npoints = int(L.max()) + 1
    INC = -np.ones((npoints, width), dtype=np.int32)
    deg = np.zeros(npoints, dtype=np.int64)
    for lid in range(nlines):
        for p in L[lid]:
            INC[p, deg[p]] = lid
            deg[p] += 1
    assert (deg == width).all(), ("point degrees", np.unique(deg))
    return L, INC


def counts(S, INC, nlines=400):
    return np.bincount(INC[np.asarray(S, dtype=np.int32)].ravel(), minlength=nlines)


def stats(S, INC):
    c = counts(S, INC)
    hist = {}
    for v in np.bincount(c):
        pass
    uniq, cnts = np.unique(c, return_counts=True)
    hist = {int(u): int(n) for u, n in zip(uniq, cnts)}
    return dict(
        size=len(S),
        line_hist=hist,
        min_line_count=int(c.min()),
        max_line_count=int(c.max()),
        excess=int(np.maximum(c - 5, 0).sum()),
        deficit=int(np.maximum(5 - c, 0).sum()),
        is_5_safe=bool((c <= 5).all()),
        sumcheck=int(2000 - 8 * len(S)),
    )


def load_witness_243(key="s5_set_run", path=WITNESSES):
    with open(path, "r", encoding="utf-8") as f:
        d = json.load(f)
    pts = sorted(int(x) for x in d["witnesses"][key]["points"])
    return pts
