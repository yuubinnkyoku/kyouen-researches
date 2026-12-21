"""Census of line types relative to a double plane: the (|M^L|,|M^U|,|M^W|) table.

Supports Lemma N1(vi) of PROOF.md: the only lines meeting D in more than 2 points
are the 2q+1 GQ lines through x or through y, the only lines meeting D in exactly
2 points are the q^3 edge lines (one point in U, one in W), and the only lines
meeting D in exactly 1 point are the q(q-1) lines through P = L \\ {x,y}.

Usage: python probe_lines.py [q ...]
"""
from __future__ import annotations
import sys, json
from collections import Counter
from gq import Board


def census(q):
    B = Board(q)
    x = B.idx[(1, 0, 0, 0)]; y = B.idx[(0, 0, 1, 0)]
    Px, Py = B.plane_pts(x), B.plane_pts(y)
    L = Px & Py; U, W = Px - L, Py - L; D = Px | Py; P = L - {x, y}
    cnt = Counter()
    for M in B.lines:
        s = set(M)
        cnt[(len(s & L), len(s & U), len(s & W), len(s & D))] += 1
    rows = [{"n_L": k[0], "n_U": k[1], "n_W": k[2], "n_D": k[3], "count": v}
            for k, v in sorted(cnt.items())]
    pred = {(1, 0, 0, 1): q * (q - 1),          # through p in P
            (0, 1, 1, 2): q ** 3,              # edge lines
            (1, q, 0, q + 1): q,               # through x
            (1, 0, q, q + 1): q,               # through y
            (q + 1, 0, 0, q + 1): 1}           # L
    got = {(r["n_L"], r["n_U"], r["n_W"], r["n_D"]): r["count"] for r in rows}
    return {"q": q, "n_lines": B.nl, "census": rows,
            "predicted": {str(k): v for k, v in pred.items()},
            "matches_prediction": got == pred}


if __name__ == "__main__":
    qs = [int(a) for a in sys.argv[1:]] or [3, 5]
    OUT = {}
    for q in qs:
        R = census(q)
        OUT[f"q{q}"] = R
        print(f"=== q = {q} : {R['n_lines']} lines, matches_prediction={R['matches_prediction']}")
        for r in R["census"]:
            print("   (|M^L|,|M^U|,|M^W|,|M^D|) = "
                  f"({r['n_L']},{r['n_U']},{r['n_W']},{r['n_D']}) : {r['count']}")
    json.dump(OUT, open("probe_lines.json", "w", encoding="utf-8"), indent=1)
    print("wrote probe_lines.json")
