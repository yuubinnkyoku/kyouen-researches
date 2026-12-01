"""Tabu search / min-conflicts for a blocking set of W(3,9) of prescribed size k.

Objective: minimise the number of uncovered lines (of all 820), with |S| = k.
0 uncovered  <=>  blocking set of size k.

Move: swap p in S out, q not in S in.  Exact delta:
  new_U(q) = U + r_p - #{q on a cov-1 line through p} - #{uncovered lines through q}
with r_p = #{lines through p with cov == 1}.  Uses that two distinct collinear points
lie on exactly one common line, so the middle term is 0/1.

usage: python search_bs.py --k 87 --secs 300 --seed 1 --tag a
"""
import argparse
import json
import time

import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--k", type=int, required=True)
ap.add_argument("--secs", type=float, default=300.0)
ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--tag", default="a")
ap.add_argument("--stall", type=int, default=2500)
ap.add_argument("--tenure", type=int, default=12)
ap.add_argument("--init", default="")  # optional json file with "point_indices"
args = ap.parse_args()

D = np.load("w39.npz")
n, m = int(D["n"]), int(D["m"])
A = np.unpackbits(D["A"], axis=1)[:, :n].astype(np.int16)
P = D["P"]
inc = np.array([np.nonzero(A[:, p])[0] for p in range(n)])          # (n,10) lines through p
LINEPTS = np.array([np.nonzero(A[l])[0] for l in range(m)])         # (m,10) points of line l
assert inc.shape == (n, 10) and LINEPTS.shape == (m, 10)

K = args.k
rng = np.random.default_rng(args.seed)
log = open(f"search_log_{args.tag}.jsonl", "a")
BIG = np.int16(30000)


def verify_and_save(x, moves, tag):
    S = np.nonzero(x)[0]
    cov = A[:, S].sum(axis=1)
    assert (cov > 0).all() and len(S) == K, "witness fails!"
    w = {
        "k": int(len(S)),
        "tag": tag,
        "moves": int(moves),
        "point_indices": [int(s) for s in S],
        "point_coordinates_F9": [[int(c) for c in P[s]] for s in S],
        "point_coordinates_F3_pairs": [[[int(c) // 3, int(c) % 3] for c in P[s]] for s in S],
        "lines_total": m,
        "all_lines_covered": True,
        "min_coverage": int(cov.min()),
        "max_coverage": int(cov.max()),
        "mean_coverage": round(float(cov.mean()), 4),
    }
    fn = f"witness_k{K}_{tag}.json"
    with open(fn, "w") as f:
        json.dump(w, f, indent=1)
    print(f"*** BLOCKING SET OF SIZE {len(S)} FOUND (tag {tag}) -> {fn}", flush=True)
    return fn


def greedy_start(k):
    x = np.zeros(n, dtype=bool)
    cov = np.zeros(m, dtype=np.int16)
    for _ in range(k):
        gain = ((cov[None, :] == 0) * A).sum(axis=1).astype(np.float64)
        gain[x] = -1.0
        gain += rng.random(n) * 1e-3
        j = int(np.argmax(gain))
        x[j] = True
        cov = cov + A[:, j]
    return x


def perturb(x, t=8):
    y = x.copy()
    for _ in range(t):
        y[rng.choice(np.nonzero(y)[0])] = False
        y[rng.choice(np.nonzero(~y)[0])] = True
    return y


seed_sets = []
if args.init:
    with open(args.init) as f:
        w = json.load(f)
    seed_sets.append(np.isin(np.arange(n), w["point_indices"]))

best_global = (10**9, None)
best_fn = None
t_start = time.time()
restarts = 0
total_moves = 0

while time.time() - t_start < args.secs and best_fn is None:
    restarts += 1
    r = rng.random()
    if seed_sets:
        x = seed_sets[0].copy()
        seed_sets = []
        if x.sum() > K:
            keep = rng.choice(np.nonzero(x)[0], K, replace=False)
            x = np.isin(np.arange(n), keep)
        elif x.sum() < K:
            x[rng.choice(np.nonzero(~x)[0], K - int(x.sum()), replace=False)] = True
    elif best_global[1] is not None and r < 0.40:
        x = perturb(best_global[1], t=int(rng.integers(4, 22)))
    elif r < 0.70:
        x = greedy_start(K)
    else:
        x = np.zeros(n, dtype=bool)
        x[rng.choice(n, K, replace=False)] = True

    cov = A[:, np.nonzero(x)[0]].sum(axis=1).astype(np.int16)
    U = int((cov == 0).sum())
    tabu = np.zeros(n, dtype=np.int32)
    it = 0
    stall = 0
    local_best = U
    if U < best_global[0]:
        best_global = (U, x.copy())
        print(f"[k={K} {args.tag}] init uncovered={U}", flush=True)
    if U == 0:
        best_fn = verify_and_save(x, total_moves, args.tag)
        break

    while stall < args.stall and time.time() - t_start < args.secs:
        it += 1
        total_moves += 1
        Z = np.nonzero(cov == 0)[0]
        U = len(Z)
        cntZ = np.bincount(LINEPTS[Z].ravel(), minlength=n).astype(np.int16)
        S_idx = np.nonzero(x)[0]
        kk = len(S_idx)
        r = (cov[inc[S_idx]] == 1).sum(axis=1).astype(np.int16)      # (kk,)
        vals = (U + r)[:, None] - cntZ[None, :]                      # (kk,n)
        for i in range(kk):
            R = inc[S_idx[i]]
            R = R[cov[R] == 1]
            if len(R):
                vals[i, LINEPTS[R].ravel()] -= 1
        allowed = (~x)[None, :] & (tabu[None, :] <= it)
        vals = np.where(allowed, vals, BIG)
        flat = int(vals.argmin())
        i, q = divmod(flat, n)
        newU = int(vals[i, q])
        if newU >= 20000:
            break
        p = int(S_idx[i])
        x[p] = False
        x[q] = True
        cov -= A[:, p]
        cov += A[:, q]
        tabu[p] = it + args.tenure + int(rng.integers(0, 6))
        if newU < local_best:
            local_best = newU
            stall = 0
        else:
            stall += 1
        if newU < best_global[0]:
            best_global = (newU, x.copy())
            print(f"[k={K} {args.tag}] best uncovered={newU} move={total_moves} "
                  f"({time.time()-t_start:.1f}s r{restarts})", flush=True)
        if newU == 0:
            best_fn = verify_and_save(x, total_moves, args.tag)
            break
    log.write(json.dumps({"k": K, "tag": args.tag, "restart": restarts,
                          "local_best": int(local_best), "moves": total_moves,
                          "secs": round(time.time() - t_start, 1)}) + "\n")
    log.flush()

res = {"k": K, "tag": args.tag, "seed": args.seed,
       "best_uncovered": int(best_global[0]), "found_blocking_set": best_fn is not None,
       "witness_file": best_fn, "restarts": restarts, "total_moves": total_moves,
       "moves_per_sec": round(total_moves / max(1e-9, time.time() - t_start), 1),
       "seconds": round(time.time() - t_start, 1),
       "stall_limit": args.stall, "tabu_tenure": args.tenure}
if best_global[1] is not None:
    Sb = np.nonzero(best_global[1])[0]
    covb = A[:, Sb].sum(axis=1)
    res["best_config_indices"] = [int(s) for s in Sb]
    res["best_config_uncovered_lines"] = [int(i) for i in np.nonzero(covb == 0)[0]]
with open(f"search_result_k{K}_{args.tag}.json", "w") as f:
    json.dump(res, f, indent=1)
print(json.dumps({q: res[q] for q in ("k", "tag", "best_uncovered", "total_moves",
                                      "restarts", "moves_per_sec", "seconds")}), flush=True)
