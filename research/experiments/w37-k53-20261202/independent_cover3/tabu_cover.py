"""Tabu search for a 3-cover of W(3,7): 150 lines, every point on exactly 3.

Cost  = sum_p (cov_p - 3)^2   (0 <=> every point on exactly 3 lines).
Move  = swap one chosen line for one unchosen line (|S| stays 150).
Delta = drem[L] + dadd[M] - 2*[L meets M], with
        drem[L] = sum_{p in L} (-2 cov_p + 7),   dadd[M] = sum_{p in M} (2 cov_p - 5).
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np


def build_arrays():
    from w37lib import build_space

    sp = build_space()
    line_pts = np.array(sp["lines"], dtype=np.int64)          # (400, 8)
    A = np.zeros((400, 400), dtype=np.int8)
    for l, ps in enumerate(sp["lines"]):
        A[l, ps] = 1
    B = np.zeros((400, 400), dtype=bool)
    for p in range(400):
        L = sp["point_lines"][p]
        B[np.ix_(L, L)] = True
    np.fill_diagonal(B, False)
    return line_pts, A, B


def tabu_run(seed, tenure, deadline, verbose=False):
    line_pts, A, B = build_arrays()
    rng = np.random.default_rng(seed)
    S = np.zeros(400, dtype=bool)
    S[rng.choice(400, 150, replace=False)] = True
    cov = A[S].sum(0).astype(np.int64)
    cost = int(((cov - 3) ** 2).sum())
    best = cost
    it = 0
    tabu_mask = np.zeros(400, dtype=np.int64)
    # restart bookkeeping
    last_best = 0
    BIG = 10 ** 6
    while time.time() < deadline:
        if cost == 0:
            return np.nonzero(S)[0], it, seed
        drem = A @ (-2 * cov + 7)
        dadd = A @ (2 * cov - 5)
        delta = drem[S][:, None] + dadd[None, :] - 2 * B[S]
        delta[:, S] = BIG
        tb = tabu_mask > it
        delta[tb[S], :] = BIG
        delta[:, tb] = BIG
        flat = delta.argmin()
        i, j = divmod(int(flat), 400)
        d = int(delta[i, j])
        if d >= BIG:
            # fully tabu: reset
            tabu_mask[:] = 0
            continue
        L = int(np.nonzero(S)[0][i])
        M = j
        S[L] = False
        S[M] = True
        cov[line_pts[L]] -= 1
        cov[line_pts[M]] += 1
        cost += d
        tabu_mask[L] = it + tenure
        tabu_mask[M] = it + tenure
        it += 1
        if cost < best:
            best = cost
            last_best = it
        # diversification: perturb if stuck
        if it - last_best > 4000:
            drop = rng.choice(np.nonzero(S)[0], 6, replace=False)
            add = rng.choice(np.nonzero(~S)[0], 6, replace=False)
            for a, b in zip(drop, add):
                S[a] = False
                S[b] = True
                cov[line_pts[a]] -= 1
                cov[line_pts[b]] += 1
            cost = int(((cov - 3) ** 2).sum())
            tabu_mask[:] = 0
            last_best = it
        if verbose and it % 20000 == 0:
            print(f"  seed={seed} it={it} best={best} cur={cost}", flush=True)
    return None, it, seed


def worker(args):
    seed, tenure, seconds = args
    try:
        sol, it, seed = tabu_run(seed, tenure, time.time() + seconds)
        if sol is not None:
            np.save(f"tabu_sol_{seed}.npy", sol)
            print(f"FOUND seed={seed} tenure={tenure} iters={it}", flush=True)
            return seed
        print(f"no solution seed={seed} tenure={tenure} iters={it}", flush=True)
    except Exception as e:  # noqa
        print(f"worker {seed} error {e!r}", flush=True)
    return None


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
    configs = [(101, 8), (202, 12), (303, 16), (404, 24), (505, 5), (606, 30)]
    nproc = min(6, len(configs))
    t0 = time.time()
    with mp.Pool(nproc) as pool:
        res = pool.map(worker, [(s, t, seconds) for s, t in configs[:nproc]])
    print("done", res, f"{time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
