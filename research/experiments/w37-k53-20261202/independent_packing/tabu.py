"""Targeted tabu search: find a blocking set of size k (=> tau <= k) in W(3,7).

Objective: minimise the number of uncovered lines, with |C| = k fixed, using
1-swap moves (drop y in C, add x not in C).  All move values are O(1):

  gain(x)  = #{uncovered lines through x}
  loss(y)  = #{lines whose only C-point is y}
  delta(x,y) = gain(x) - loss(y) + [x,y collinear and their line had count 1]

(the last term: that line stays covered when y is replaced by x).
"""
import argparse
import json
import os
import time

import numpy as np

import board as B

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=54)
    ap.add_argument("--seconds", type=float, default=420)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="tabu_out.json")
    ap.add_argument("--tenure", type=int, default=12)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)

    pts, lines = B.load(os.path.join(HERE, "board_w37.json"))
    n, m = len(pts), len(lines)
    Inc = np.zeros((m, n), dtype=np.float32)
    for i, L in enumerate(lines):
        for p in L:
            Inc[i, p] = 1.0
    pair2line = {}
    for i, L in enumerate(lines):
        s = sorted(L)
        for u in range(len(s)):
            for v in range(u + 1, len(s)):
                pair2line[(s[u], s[v])] = i

    def line_of(x, y):
        return pair2line[(x, y) if x < y else (y, x)]

    best_overall = None
    gbest, gbestset = None, None
    log = []
    t0 = time.time()
    restarts = 0
    while time.time() - t0 < a.seconds:
        restarts += 1
        # greedy randomised start
        order = rng.permutation(n)
        C = list(order[:a.k])
        cnt = Inc[:, C].sum(axis=1)
        for _ in range(50):
            if (cnt == 0).sum() == 0:
                break
            g = Inc @ (cnt == 0).astype(np.float32)
            outside = [v for v in range(n) if v not in set(C)]
            # swap the least useful member for the best outside point
            l = Inc @ (cnt == 1).astype(np.float32)
            y = min(C, key=lambda v: l[v])
            xs = np.array(outside)
            x = xs[int(np.argmax(g[xs]))]
            if g[x] == 0:
                break
            C.remove(y)
            C.append(int(x))
            cnt = Inc[:, C].sum(axis=1)
        tabu = np.zeros(n)
        cur = int((cnt == 0).sum())
        best = cur
        bestset = list(C)
        it = 0
        while time.time() - t0 < a.seconds:
            it += 1
            unc = (cnt == 0).astype(np.float32)
            sing = (cnt == 1).astype(np.float32)
            g = Inc @ unc
            l = Inc @ sing
            Carr = np.array(C)
            mask = np.ones(n, dtype=bool)
            mask[Carr] = False
            cand = np.nonzero(mask)[0]
            delta = g[cand][None, :] - l[Carr][:, None]           # |C| x |cand|
            # correction: collinear pairs whose line is currently covered once
            single_lines = np.nonzero(cnt == 1)[0]
            for li in single_lines:
                # the unique C-point on this line and the 7 other points
                mem = lines[li]
                inC = [p for p in mem if mask[p] == False]
                if len(inC) != 1:
                    continue
                y = inC[0]
                iy = C.index(y)
                for x in mem:
                    if x == y:
                        continue
                    jx = np.searchsorted(cand, x)
                    if jx < len(cand) and cand[jx] == x:
                        delta[iy, jx] += 1.0
            # tabu on the added point / removed point
            dt = delta.copy()
            dt -= 1e6 * (tabu[Carr] > it)[:, None]                # removed point tabu
            dt -= 1e6 * (tabu[cand] > it)[None, :]                # added point tabu
            flat = int(np.argmax(dt))
            iy, jx = divmod(flat, len(cand))
            if dt[iy, jx] < -1e5:
                flat = int(np.argmax(delta))
                iy, jx = divmod(flat, len(cand))
            y, x = int(Carr[iy]), int(cand[jx])
            # apply
            C[iy] = x
            cnt = Inc[:, C].sum(axis=1)
            cur = int((cnt == 0).sum())
            tabu[y] = it + a.tenure + int(rng.integers(0, 5))
            if cur < best:
                best = cur
                bestset = list(C)
                log.append({"t": round(time.time() - t0, 1), "restart": restarts,
                            "it": it, "uncovered": best})
                if cur == 0:
                    best_overall = list(C)
                    break
        if best_overall is not None:
            break
        if gbest is None or best < gbest:
            gbest, gbestset = best, list(bestset)
        if gbest == 0:
            best_overall = gbestset
            break
    out = {"k": a.k, "seed": a.seed, "seconds": a.seconds, "restarts": restarts,
           "found": best_overall is not None,
           "best_uncovered": gbest, "best_set": sorted(gbestset or []),
           "log": log[-20:]}
    if best_overall is not None:
        C = set(best_overall)
        out["verified_blocks"] = all(len(C & set(L)) >= 1 for L in lines)
        out["size"] = len(C)
        out["max_line_free"] = n - len(C)
    else:
        C = set(gbestset or [])
        out["verified_best_uncovered"] = sum(1 for L in lines if not (C & set(L)))
    with open(os.path.join(HERE, a.out), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "best_set"}))
    if best_overall is not None:
        print("FOUND blocking set of size", len(best_overall), "-> tau <=", len(best_overall))


if __name__ == "__main__":
    main()
