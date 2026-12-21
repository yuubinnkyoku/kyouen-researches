"""Local-search construction of 2-ovoids of W(3,7) (used only if the exact ILP stalls).

Min-conflicts on cost = sum_L (|S cap L| - 2)^2 ; a zero-cost state is a 2-ovoid.
Each flip updates only the 8 lines through the flipped point, so this is fast.
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from w3q import W3Q  # noqa: E402


def search(q, target, forbid=(), iters=400000, seed=1, report_every=50000):
    W = W3Q(q)
    A = W.incidence_matrix().toarray().astype(np.int32)
    n = W.n
    allowed = np.ones(n, dtype=bool)
    for p in forbid:
        allowed[p] = False
    # column sparsity: lines through each point
    through = [np.nonzero(A[:, p])[0] for p in range(n)]
    rng = np.random.default_rng(seed)
    x = np.zeros(n, dtype=np.int32)
    # seed: for a random subset of allowed points
    start = rng.choice(np.nonzero(allowed)[0], size=target * (q ** 2 + 1) // (q + 1), replace=False)
    x[start] = 1
    counts = A @ x
    cost = int(((counts - target) ** 2).sum())
    best = cost
    t0 = time.time()
    for it in range(iters):
        if cost == 0:
            break
        bad = np.nonzero(counts != target)[0]
        L = int(rng.choice(bad))
        cand = np.nonzero(A[L] & allowed)[0]
        bestd = None
        bestp = None
        for p in cand:
            s = 1 if x[p] == 0 else -1
            idx = through[p]
            delta = ((counts[idx] + s - target) ** 2 - (counts[idx] - target) ** 2).sum()
            if bestd is None or delta < bestd:
                bestd, bestp = delta, p
        # occasional random walk to escape
        if bestd is not None and (bestd <= 0 or rng.random() < 0.05):
            p = bestp if rng.random() >= 0.05 else int(rng.choice(cand))
            s = 1 if x[p] == 0 else -1
            idx = through[p]
            counts[idx] += s
            x[p] += s
            cost = int(((counts - target) ** 2).sum())
        else:
            p = int(rng.choice(cand))
            s = 1 if x[p] == 0 else -1
            idx = through[p]
            counts[idx] += s
            x[p] += s
            cost = int(((counts - target) ** 2).sum())
        best = min(best, cost)
        if it % report_every == 0 and it:
            print(f"  it={it} cost={cost} best={best} |S|={int(x.sum())} {time.time()-t0:.1f}s",
                  flush=True)
    S = sorted(int(i) for i in np.nonzero(x)[0])
    ok = cost == 0
    return (S if ok else None), dict(cost=cost, best=best, iters=it, size=len(S), secs=time.time() - t0)


def main():
    out = {}
    for tag, target, forbid_key in (("S72", 2, None), ("S72b", 2, "S72"), ("S742", 4, None)):
        forbid = ()
        if forbid_key:
            forbid = tuple(out[forbid_key]["points"])
        S, info = search(7, target, forbid=forbid, iters=300000, seed=hash(tag) % 1000)
        print(tag, target, info, flush=True)
        if S is None:
            continue
        W = W3Q(7)
        assert W.is_movoid(S, target), (tag, "not an m-ovoid")
        out[tag] = dict(points=S, m=target, info=info, hist=W.hist(W.line_vec(S)))
        if tag == "S72":
            # a 4-ovoid as the union of two disjoint 2-ovoids
            S2_, info2 = search(7, 2, forbid=tuple(S), iters=300000, seed=7)
            if S2_ is not None:
                U = sorted(set(S) | set(S2_))
                assert W.is_movoid(U, 4)
                out["S74"] = dict(points=U, m=4, by="union of two disjoint 2-ovoids",
                                  info=dict(size=len(U)), hist=W.hist(W.line_vec(U)))
                print("S74 built", out["S74"]["hist"], flush=True)
    json.dump(out, open(os.path.join(HERE, "movoids_q7.json"), "w"))


if __name__ == "__main__":
    main()
