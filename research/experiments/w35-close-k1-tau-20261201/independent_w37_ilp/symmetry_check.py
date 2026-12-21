"""Rigorous extra symmetry break for the W(3,7) 3-ovoid problem.

If S is a 3-ovoid and p0 in S, then M1 = <e0,e2> is one of the 8 lines through p0
and S meets M1 in p0 plus exactly two points.  We exhibit explicit symplectic
matrices that fix p0 and M1 and whose induced permutation group on M1 \\ {p0}
is 2-transitive.  Hence we may WLOG move those two points to any chosen pair
{q1,q2} of M1 \\ {p0}; consequently the whole line M1 is fixed to
{p0,q1,q2} and the other 5 points of M1 are excluded.
"""

import random
import time

import numpy as np

from board_w37 import build_board, canon

J = np.array([[0, 1, 0, 0],
              [-1, 0, 0, 0],
              [0, 0, 0, 1],
              [0, 0, -1, 0]], dtype=int) % 7
I4 = np.eye(4, dtype=int)


def mm(A, B):
    return (A @ B) % 7


def is_symplectic(A):
    return np.array_equal((A.T @ J @ A) % 7, J)


def transvection(v):
    v = np.array(v, dtype=int) % 7
    return (I4 + np.outer(v, (J @ v) % 7)) % 7


def apply(A, x):
    return tuple((A @ np.array(x, dtype=int)) % 7)


def perm_of_matrix(A, points, index):
    return tuple(index[canon(apply(A, p))] for p in points)


def main():
    t0 = time.time()
    pts, lines, idx = build_board()
    n = len(pts)
    p0 = idx[(1, 0, 0, 0)]
    e2 = idx[(0, 0, 1, 0)]
    line_of = {}
    for li, L in enumerate(lines):
        line_of[frozenset(L)] = li
    # M1 = unique line through p0 and e2
    M1 = next(L for L in lines if p0 in L and e2 in L)
    M1set = frozenset(M1)
    m1_id = line_of[M1set]
    # lines through p0
    through = [li for li, L in enumerate(lines) if p0 in L]
    assert len(through) == 8

    # ---- flag stabilizer elements via a random walk inside Stab(p0)
    gen = [transvection(pts[i]) for i in range(n) if (pts[i][1] % 7) == 0]  # v in p0^perp
    for v in gen:
        assert is_symplectic(v)
    scal = []
    for c in range(2, 7):
        A = np.diag([1, 1, c, pow(c, 5, 7)]) % 7
        assert is_symplectic(A)
        scal.append(A)
    gen = gen + scal
    assert len(gen) == 57 + 5

    # line images for the generators, to check transitivity on the 8 lines through p0
    img_line = []
    for A in gen:
        pm = perm_of_matrix(A, pts, idx)
        row = []
        for li in through:
            im = frozenset(pm[p] for p in lines[li])
            row.append(line_of[im])
        img_line.append(row)
    # BFS on the 8 lines
    start = m1_id
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for row in img_line:
            w = row[through.index(u)] if u in through else None
            if w is not None and w not in seen:
                seen.add(w)
                stack.append(w)
    line_transitive = len(seen) == 8

    # random walk, collect elements fixing p0 and M1
    random.seed(20261201)
    perms = []
    mats = []
    C = I4.copy()
    hits = 0
    for step in range(4000):
        C = mm(gen[random.randrange(len(gen))], C)
        if (step % 2) == 0:
            im = [idx[canon(apply(C, pts[p]))] for p in M1]
            if frozenset(im) == M1set:
                hits += 1
                assert is_symplectic(C)
                # permutation of M1's 8 points (p0 must be fixed)
                pm = perm_of_matrix(C, pts, idx)
                pmap = tuple(pm[p] for p in M1)   # positions in M1 order
                # check p0 fixed and it is a permutation of M1
                assert len(set(pmap)) == 8
                mats.append(C.copy())
                # represent permutation on the 7 non-p0 points in a fixed order
                order = [p for p in M1 if p != p0]
                pos = {p: i for i, p in enumerate(order)}
                perms.append(tuple(pos[pm[p]] for p in order))

    # permutation group closure on 7 points, check 2-transitivity
    ident = tuple(range(7))
    group = {ident}
    frontier = [ident]
    gens_p = list({p for p in perms})
    while frontier:
        nf = []
        for g in frontier:
            for h in gens_p:
                c = tuple(g[h[i]] for i in range(7))
                if c not in group:
                    group.add(c)
                    nf.append(c)
        frontier = nf
        if len(group) > 5040:
            break
    two_transitive = False
    if len(group) <= 5040:
        orb = {(0, 1)}
        front = [(0, 1)]
        while front:
            nf = []
            for a, b in front:
                for h in group:
                    c = (h[a], h[b])
                    if c[0] == c[1]:
                        continue
                    if c not in orb:
                        orb.add(c)
                        nf.append(c)
            front = nf
        two_transitive = len(orb) == 42

    order = [p for p in M1 if p != p0]
    print({
        "seconds": round(time.time() - t0, 2),
        "p0": p0, "M1": M1, "m1_id": m1_id,
        "line_transitive_on_8": line_transitive,
        "flag_stabilizer_hits": hits,
        "perm_group_order": len(group),
        "two_transitive_on_7": two_transitive,
        "chosen_pair": [order[0], order[1]],
        "other_five": order[2:],
    })

    # emit data for the stronger-break solver run
    import json
    data = {"p0": p0, "M1": M1, "q_in": order[:2], "q_out": order[2:],
            "two_transitive": two_transitive, "line_transitive": line_transitive,
            "perm_group_order": len(group)}
    with open("symmetry_break.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)


if __name__ == "__main__":
    main()
