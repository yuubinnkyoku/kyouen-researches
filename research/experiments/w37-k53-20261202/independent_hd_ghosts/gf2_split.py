"""PROOF14 extra: GF(2) splitting test for every 2-ovoid of the K1520 partition.

An ovoid O inside a 2-ovoid Y <=> for every line L the two points of L cap Y are
split one-one <=> the GF(2) system x_p + x_q = 1 (over the pairs) is solvable.
If it is, ANY solution is a 1-ovoid (each point is on q+1 lines, so
sum_L 1 = 400 = (q+1)|O| gives |O| = 50 automatically).
"""
import itertools
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "independent_m3_partitions"))
from gq import Board  # noqa: E402


def load_parts():
    path = os.path.join(HERE, "..", "independent_m3_partitions", "partition_2ovoids.txt")
    parts, cur = [], None
    for line in open(path):
        line = line.strip()
        if line.startswith("#"):
            if cur is not None:
                parts.append(cur)
            cur = []
        elif line:
            cur.extend(int(t) for t in line.split())
    if cur:
        parts.append(cur)
    return [set(P) for P in parts]


def gf2_solve(rows, rhs, n):
    M = np.array(rows, dtype=np.int8) % 2
    b = np.array(rhs, dtype=np.int8) % 2
    m = M.shape[0]
    piv, r = [], 0
    for c in range(n):
        sel = None
        for i in range(r, m):
            if M[i, c]:
                sel = i
                break
        if sel is None:
            continue
        M[[r, sel]] = M[[sel, r]]
        b[[r, sel]] = b[[sel, r]]
        for i in range(m):
            if i != r and M[i, c]:
                M[i] ^= M[r]
                b[i] ^= b[r]
        piv.append(c)
        r += 1
    consistent = not any(b[i] for i in range(r, m))
    return consistent, r, piv, M, b


def split_test(board, Y):
    """Can the m-ovoid Y be split into two m/2-ovoids (only m=2 tested here)?"""
    Ys = sorted(Y)
    pos = {p: i for i, p in enumerate(Ys)}
    rows, rhs = [], []
    for L in board.lines:
        inter = [p for p in L if p in pos]
        if len(inter) != 2:
            return {"error": f"line meets Y in {len(inter)} points, not 2"}
        row = np.zeros(len(Ys), dtype=np.int8)
        row[pos[inter[0]]] = 1
        row[pos[inter[1]]] = 1
        rows.append(row)
        rhs.append(1)
    consistent, rank, piv, M, b = gf2_solve(rows, rhs, len(Ys))
    out = {"consistent": bool(consistent), "rank": int(rank), "n_unknowns": len(Ys)}
    if consistent:
        sol = np.zeros(len(Ys), dtype=np.int8)
        for i, c in enumerate(piv):
            sol[c] = b[i]
        O1 = {Ys[i] for i in range(len(Ys)) if sol[i]}
        O2 = set(Ys) - O1
        out["sizes"] = [len(O1), len(O2)]
        out["O1_is_ovoid"] = bool(board.verify_movoid(O1, 1)[0])
        out["O2_is_ovoid"] = bool(board.verify_movoid(O2, 1)[0])
        return out, (O1, O2)
    return out, None


def main():
    board = Board(7)
    parts = load_parts()
    report = {}
    # every one of the four 2-ovoids
    for i, P in enumerate(parts):
        rep, _ = split_test(board, P)
        report[f"P{i+1}"] = rep
    # unions of two parts are 4-ovoids; try a *different* refinement:
    # P_i + P_j with 2-ovoids inside would be a (2,2,4) - already have it.
    # Also: is there an ovoid in the whole board?  that is A x = 1 over GF(2) with
    # weight 50 -- out of scope.  Instead check the mod-2 pseudo-ovoid system
    # restricted to a 2-ovoid: A_Y x = 1 mod 2 has 2^175 global solutions (K1520),
    # here we test the *exact* condition only.
    json.dump(report, open(os.path.join(HERE, "gf2_split_out.json"), "w"), indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
