"""Complete a transversal to a blocking set, and verify witnesses, independently of the
C search.

Geometry comes from `geom_check.py` (which rebuilds W(3,7) from coordinates and checks the
two saved input files); nothing here uses the C program's arrays or its output beyond the
list of point ids it claims.

Usage:
    python complete.py best FILE [--m 3 4 5 6]
        FILE is a k54_search `.best` file: a header line, then 50 transversal ids, then the
        extra ids (possibly empty).  For every m it reports the exact minimum number of extra
        points needed to cover the lines still uncovered, and prints the full witness when it
        is <= m.

    python complete.py verify FILE
        FILE holds one candidate point set per line (ids separated by whitespace); every
        candidate is checked against all 400 lines and against the independent rebuild.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

import geom_check as G

LINES = G.build_lines()
LINE_SETS = [frozenset(L) for L in LINES]
NL = len(LINES)
assert NL == 400


def uncovered(points):
    S = set(points)
    return [li for li, L in enumerate(LINE_SETS) if not (S & L)]


def is_transversal(ids):
    """Exactly one point in each class of the saved spread (or: all ids distinct, 50 of them)."""
    return len(set(ids)) == len(ids) == G.NP // G.Q  # 400/7 is not 50; placeholder, unused


def cover_exact(unc, m, chosen=()):
    """Exact search: can the uncovered line list `unc` be covered by <= m points?
    Returns a tuple of points or None."""
    if not unc:
        return chosen
    if m == 0:
        return None
    if len(unc) > 7 * m:
        return None
    # branch on the line of `unc` whose points leave the fewest lines uncovered
    best = None
    for cand_line in unc[:1]:
        for p in sorted(LINE_SETS[cand_line]):
            rest = [li for li in unc if p not in LINE_SETS[li]]
            r = cover_exact(rest, m - 1, chosen + (p,))
            if r is not None:
                return r
            if best is None:
                best = rest
    return None


def min_cover(unc, mmax):
    """Smallest m <= mmax for which an exact cover exists, plus the witness."""
    for m in range(0, mmax + 1):
        r = cover_exact(unc, m)
        if r is not None:
            return m, r
    return None, None


def verify(points):
    S = set(points)
    unc = uncovered(S)
    hist = {}
    for Ls in LINE_SETS:
        c = len(S & Ls)
        hist[c] = hist.get(c, 0) + 1
    return len(S), unc, dict(sorted(hist.items()))


def read_best(path):
    rows = [ln for ln in Path(path).read_text().splitlines() if ln.strip() and not ln.startswith("#")]
    T = [int(x) for x in rows[0].split()]
    E = [int(x) for x in rows[1].split()] if len(rows) > 1 else []
    return T, E


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    cmd = argv[0]
    if cmd == "best":
        path = argv[1]
        mmax = 6
        if "--m" in argv:
            mmax = max(int(x) for x in argv[argv.index("--m") + 1:])
        T, E = read_best(path)
        assert len(T) == 50 and len(set(T)) == 50, ("bad transversal", len(T))
        print(f"{path}: |T|={len(T)} extras={E}")
        # transversal wrt the saved spread?
        spread = G.load_spread(G.SPREAD_TXT, G.load_board(G.BOARD_TXT)[1])
        cls = {p: i for i, s in enumerate(spread) for p in s}
        assert len({cls[p] for p in T}) == 50, "T is not a transversal"
        unc = uncovered(T)
        print(f"uncovered(T) = {len(unc)}")
        m, sol = min_cover(unc, mmax)
        print(f"minimum extra points needed = {m}" + ("" if sol is None else f"  {sorted(sol)}"))
        if sol is not None:
            W = sorted(set(T) | set(sol))
            n, u, hist = verify(W)
            print(f"WITNESS |W|={n} uncovered={len(u)} hist={hist}")
            print("WITNESS_IDS " + " ".join(map(str, W)))
            if u:
                print("WARNING: witness does not block")
                return 1
            return 0
        return 0
    if cmd == "verify":
        rc = 0
        for f in argv[1:]:
            n = 0
            for ln in Path(f).read_text().splitlines():
                ids = [int(x) for x in ln.split()]
                if not ids:
                    continue
                n += 1
                if len(set(ids)) != len(ids):
                    print(f"{f} cand#{n}: REPEATED IDS")
                    rc = 1
                    continue
                size, unc, hist = verify(ids)
                print(f"{f} cand#{n}: |S|={size} uncovered={len(unc)} hist={hist}"
                      + ("" if not unc else f" first_uncovered={unc[:20]}"))
                if unc:
                    rc = 1
        return rc
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
