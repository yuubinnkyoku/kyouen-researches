"""Faster tabu search for a 3-cover of W(3,7)."""
import multiprocessing as mp
import sys
import time

import numpy as np


def build_arrays():
    from w37lib import build_space

    sp = build_space()
    line_pts = np.array(sp["lines"], dtype=np.int64)          # (400, 8)
    B = np.zeros((400, 400), dtype=bool)
    for p in range(400):
        L = sp["point_lines"][p]
        B[np.ix_(L, L)] = True
    np.fill_diagonal(B, False)
    return line_pts, B


def tabu_run(seed, deadline, tenure_lo=5, tenure_hi=20):
    line_pts, B = build_arrays()
    rng = np.random.default_rng(seed)
    flat = line_pts.ravel()
    offs = np.arange(0, 8 * 400, 8)
    S = np.zeros(400, dtype=bool)
    S[rng.choice(400, 150, replace=False)] = True
    cov = np.bincount(line_pts[S].ravel(), minlength=400).astype(np.int32)
    cost = int(((cov - 3) ** 2).sum())
    best = cost
    it = 0
    last_best = 0
    tabu = np.zeros(400, dtype=np.int64)
    BIG = 10 ** 4
    iters = 0
    while time.time() < deadline:
        if cost == 0:
            return np.nonzero(S)[0], iters, seed, best
        vals_r = (-2 * cov + 7).astype(np.int32)
        vals_a = (2 * cov - 5).astype(np.int32)
        drem = np.add.reduceat(vals_r[flat], offs)
        dadd = np.add.reduceat(vals_a[flat], offs)
        idxS = np.nonzero(S)[0]
        delta = drem[idxS][:, None] + dadd[None, :] - 2 * B[idxS]
        delta[:, S] = BIG
        tb = tabu > it
        if tb.any():
            delta[tb[idxS], :] = BIG
            delta[:, tb] = BIG
        k = int(delta.argmin())
        i, j = divmod(k, 400)
        d = int(delta[i, j])
        if d >= BIG:
            tabu[:] = 0
            continue
        L, M = int(idxS[i]), j
        S[L] = False
        S[M] = True
        cov[line_pts[L]] -= 1
        cov[line_pts[M]] += 1
        cost += d
        ten = int(rng.integers(tenure_lo, tenure_hi + 1))
        tabu[L] = it + ten
        tabu[M] = it + ten
        it += 1
        iters += 1
        if cost < best:
            best = cost
            last_best = it
        if it - last_best > 6000:
            drop = rng.choice(np.nonzero(S)[0], 8, replace=False)
            add = rng.choice(np.nonzero(~S)[0], 8, replace=False)
            for a, b in zip(drop, add):
                S[a] = False
                S[b] = True
                cov[line_pts[a]] -= 1
                cov[line_pts[b]] += 1
            cost = int(((cov - 3) ** 2).sum())
            tabu[:] = 0
            last_best = it
    return None, iters, seed, best


def worker(args):
    seed, seconds = args
    sol, iters, seed, best = tabu_run(seed, time.time() + seconds)
    if sol is not None:
        np.save(f"tabu_sol_{seed}.npy", sol)
        print(f"FOUND seed={seed} iters={iters}", flush=True)
        return seed
    print(f"fail seed={seed} iters={iters} best={best}", flush=True)
    return None


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
    seeds = [11, 22, 33, 44, 55, 66]
    t0 = time.time()
    with mp.Pool(len(seeds)) as pool:
        res = pool.map(worker, [(s, seconds) for s in seeds])
    print("done", res, f"{time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
