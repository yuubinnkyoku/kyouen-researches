"""Verify a witness (list of (t,u2,u3) chart coordinates) two ways.

 (1) coordinates: adjacency t - s + w(u,v) = 0 must fail on every pair
     (w(u,v) = u2 v3 - u3 v2), i.e. the set is independent in H'(q) / H(q);
 (2) board file: embed (t,u2,u3) -> projective (1, t, u3, u2) (the swap is the
     u -> (u3,u2) relabelling that turns our w into the board's B, see model.py)
     and check that every one of the 400 lines of w37_board.txt contains at
     most one witness point (equivalently: no two witness points are collinear
     in W(3,7), i.e. pairwise non-orthogonal).

Usage: python verify_witness.py <witnessfile> [q]
Witness file format: one "t u2 u3" or "(t,u2,u3)" per line; '#' comments ok.
"""
from __future__ import annotations
import itertools, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import board_points, board_lines, board_vec  # noqa: E402


def parse(path):
    pts = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#") or line[0].isalpha():
            continue
        t = line.strip("()").replace(",", " ").split()
        if len(t) < 3:
            continue
        pts.append(tuple(int(x) for x in t[:3]))
    return sorted(set(pts))


def main():
    path = Path(sys.argv[1])
    q = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    pts = parse(path)
    w = lambda u, v: (u[0] * v[1] - u[1] * v[0]) % q
    bad = [(x, y) for x, y in itertools.combinations(pts, 2)
           if (x[0] - y[0] + w(x[1:], y[1:])) % q == 0]
    hist = {}
    for p in pts:
        hist[p[0]] = hist.get(p[0], 0) + 1
    out = dict(file=str(path), q=q, n=len(pts), distinct=len(set(pts)),
               t_histogram={str(k): v for k, v in sorted(hist.items())},
               fibre_model_independent=(len(bad) == 0), bad_pairs=len(bad))
    if q == 7:
        bp = board_points()
        bidx = {p: i for i, p in enumerate(bp)}
        ids = [bidx[board_vec(*p)] for p in pts]
        S = set(ids)
        lines = board_lines()
        lh = {}
        badlines = 0
        for L in lines:
            c = len(S.intersection(L))
            lh[c] = lh.get(c, 0) + 1
            if c > 1:
                badlines += 1
        out.update(board_ids=len(set(ids)), lines=len(lines),
                   line_hit_histogram={str(k): v for k, v in sorted(lh.items())},
                   lines_with_two_or_more=badlines,
                   board_ok=(badlines == 0 and len(set(ids)) == len(pts)),
                   points_all_in_Hprime=all(p[0] != 0 for p in pts))
    print(json.dumps(out, indent=1))
    return 0 if out["fibre_model_independent"] and out.get("board_ok", True) else 1


if __name__ == "__main__":
    sys.exit(main())
