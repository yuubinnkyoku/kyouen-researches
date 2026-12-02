"""Task 2: CSP + tabu search for m-ovoids of W(3,7), m=4 target (m=2 for calibration).

Parametrisation: fix a spread (50 lines of 8 points).  A state picks exactly m
points from each spread line (so all spread lines have count m).  The energy is
the fixed-n residual  E = sum over ALL lines L of |c_L - m|; E = 0 iff the set is
an m-ovoid.  Moves swap one chosen point of a class for an unchosen one, so all
counts on the spread line are preserved (correction for the shared line is exact).

Usage: python task2_search.py <seed> <seconds> [m]
"""
import json
import random
import sys
import time

import numpy as np

sys.path.insert(0, '.')
from hemi_lib import Board


def run(seed, seconds, m=4, outdir='.'):
    rng = random.Random(seed * 100003 + m)
    board = Board(7, cache='board_cache.json')
    sp = board.spread
    q1 = board.q + 1
    classes = [list(board.lines[li]) for li in sp]
    through = board.through
    cls_of = [0] * board.np
    idx_in = [0] * board.np
    for k, cls in enumerate(classes):
        for i, p in enumerate(cls):
            cls_of[p] = k
            idx_in[p] = i
    # tables
    Tm1 = [abs(c - 1 - m) - abs(c - m) for c in range(q1 + 2)]
    Tp1 = [abs(c + 1 - m) - abs(c - m) for c in range(q1 + 2)]
    corr = Tm1[m] + Tp1[m]          # both swapped points share the spread line

    c = [0] * board.nl
    chosen = [[] for _ in classes]
    unchosen = [[] for _ in classes]
    for k, cls in enumerate(classes):
        pick = rng.sample(range(q1), m)
        for i, p in enumerate(cls):
            if i in pick:
                chosen[k].append(p)
            else:
                unchosen[k].append(p)
    c = [0] * board.nl
    for k in range(len(classes)):
        for p in chosen[k]:
            for L in through[p]:
                c[L] += 1
    E = sum(abs(v - m) for v in c)

    def delta(a, b):
        s = -corr
        for L in through[a]:
            s += Tm1[c[L]]
        for L in through[b]:
            s += Tp1[c[L]]
        return s

    def apply_move(a, b):
        for L in through[a]:
            c[L] -= 1
        for L in through[b]:
            c[L] += 1
        k = cls_of[a]
        chosen[k].remove(a)
        unchosen[k].remove(b)
        chosen[k].append(b)
        unchosen[k].append(a)

    found = {}
    tabu = {}
    it = 0
    t0 = time.time()
    best_E = E
    while time.time() - t0 < seconds:
        it += 1
        if E == 0:
            sol = tuple(sorted(p for k in range(len(classes)) for p in chosen[k]))
            if sol not in found:
                found[sol] = it
            # perturb: two random swaps
            for _ in range(2):
                k = rng.randrange(len(classes))
                a = chosen[k][rng.randrange(m)]
                b = unchosen[k][rng.randrange(q1 - m)]
                d = delta(a, b)
                apply_move(a, b)
                E += d
            continue
        bad = [L for L in range(board.nl) if c[L] != m]
        if not bad:
            continue
        mv = None
        if rng.random() < 0.75:
            L = bad[rng.randrange(len(bad))]
            cands = []
            if c[L] > m:
                outs = [p for p in board.lines[L] if p in chosen[cls_of[p]]]
                for a in outs:
                    k = cls_of[a]
                    for b in unchosen[k]:
                        cands.append((a, b))
            else:
                ins = [p for p in board.lines[L] if p in unchosen[cls_of[p]]]
                for b in ins:
                    k = cls_of[b]
                    for a in chosen[k]:
                        cands.append((a, b))
            if cands:
                rng.shuffle(cands)
                best = None
                bestd = 10 ** 9
                for a, b in cands:
                    d = delta(a, b)
                    if tabu.get((b, a), -1) > it and E + d >= best_E:
                        continue
                    if d < bestd:
                        bestd, best = d, (a, b)
                        if d <= -2:
                            break
                mv = best if best is not None else cands[0]
        else:
            k = rng.randrange(len(classes))
            a = chosen[k][rng.randrange(m)]
            b = unchosen[k][rng.randrange(q1 - m)]
            mv = (a, b)
        if mv is None:
            continue
        a, b = mv
        d = delta(a, b)
        apply_move(a, b)
        E += d
        if E < best_E:
            best_E = E
        tabu[(a, b)] = it + rng.randrange(4, 12)
        if it % 500 == 0:
            E = sum(abs(v - m) for v in c)
            if len(tabu) > 5000:
                tabu = {k: v for k, v in tabu.items() if v > it}

    # final verification of everything found
    good = []
    for sol, when in found.items():
        x = np.zeros(board.np, dtype=np.int64)
        x[list(sol)] = 1
        cnt = board.inc @ x
        if (cnt == m).all():
            good.append(list(sol))
    with open(f'{outdir}/search_m{m}_seed{seed}.json', 'w') as f:
        json.dump({"seed": seed, "m": m, "seconds": seconds, "iterations": it,
                   "distinct_candidates": len(found), "verified": len(good),
                   "best_E": best_E, "found": good}, f)
    print(json.dumps({"seed": seed, "m": m, "iterations": it,
                      "distinct": len(found), "verified": len(good),
                      "best_E": best_E, "secs": round(time.time() - t0, 1)}))
    return len(good)


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    m = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    run(seed, seconds, m)
