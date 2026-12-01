"""Iterated local search that keeps S 3-safe and maximises |S| in W(3,7).

Moves (all preserve validity):
  force-add(a):   a not in S.  Every line of a holding 3 points loses one of
                  its points (chosen at random), then a is added.  Costs
                  T2[a] = #{lines of a with 3 points} removals, gains 1.
  refill:         repeatedly add a uniformly random point a with T2[a] = 0
                  (all 8 of its lines hold <= 2 points), until none is left.

Iteration: perturb (drop 1-4 random points), then force-add a random cheap
point, then refill.  Accept if |S| does not decrease; track the best valid S
found.  Every reported set is re-verified against the raw board.

Usage: python ils.py --seconds 600 --seed 1 --out w.json
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np

import common as K


def state_from(pts, INC):
    S = np.zeros(K.N, dtype=bool)
    S[list(pts)] = True
    C = np.bincount(INC[S].ravel(), minlength=K.M).astype(np.int32)
    return S, C


class ILS:
    def __init__(self, LINES, INC, seed=0):
        self.LINES, self.INC = LINES, INC
        self.INC64 = INC.astype(np.int64)
        self.rng = np.random.default_rng(seed)

    def refill(self, S, C, maxrounds=400):
        rng, INC = self.rng, self.INC64
        added = 0
        for _ in range(maxrounds):
            T2 = (C[INC] >= 3).sum(1)
            Z = np.flatnonzero((T2 == 0) & (~S))
            if Z.size == 0:
                break
            p = int(Z[rng.integers(Z.size)])
            S[p] = True
            C[self.INC[p]] += 1
            added += 1
        return added

    def force_add(self, a, S, C):
        """free the 8 lines of a, then add a.  Returns number of removals."""
        rng, LINES, INC = self.rng, self.LINES, self.INC
        k = 0
        for L in INC[a]:
            while C[L] >= 3:
                on = LINES[L]
                on = on[S[on]]
                if on.size == 0:
                    break
                r = int(on[rng.integers(on.size)])
                S[r] = False
                C[INC[r]] -= 1
                k += 1
        S[a] = True
        C[INC[a]] += 1
        return k

    def run(self, seconds, maxdrop=4, cols_t=3, init_pts=None, log=print,
            target=150, seed_tag=""):
        rng = self.rng
        if init_pts is None:
            S = np.zeros(K.N, dtype=bool)
            C = np.zeros(K.M, dtype=np.int32)
        else:
            S, C = state_from(init_pts, self.INC)
        self.refill(S, C)
        cur = int(S.sum())
        bestS, best = S.copy(), cur
        log(f"[{seed_tag}] greedy start size={cur}")
        t0 = time.time()
        it = 0
        last_log = t0
        while time.time() - t0 < seconds:
            it += 1
            # perturb: drop a few random points (distinct!)
            kd = int(rng.integers(1, maxdrop + 1))
            on = np.flatnonzero(S)
            if on.size <= kd:
                continue
            drop = rng.choice(on, size=kd, replace=False)
            S[drop] = False
            idx = np.concatenate([self.INC[p] for p in drop])
            # NB: C[idx] -= 1 would apply a repeated line index only once
            C -= np.bincount(idx, minlength=K.M).astype(np.int32)
            # force-add a random cheap missing point
            T2 = (C[self.INC64] >= 3).sum(1)
            Z = np.flatnonzero((T2 <= cols_t) & (~S))
            if Z.size:
                a = int(Z[rng.integers(Z.size)])
                self.force_add(a, S, C)
            self.refill(S, C)
            cur = int(S.sum())
            if cur > best:
                bestS, best = S.copy(), cur
                log(f"[{seed_tag}] it={it} t={time.time()-t0:.1f}s new best {best} "
                    f"({it/max(time.time()-t0,1e-9):.0f} it/s)")
                if best >= target:
                    break
            elif cur < best - 2:
                S[:] = bestS
                C = np.bincount(self.INC[S].ravel(), minlength=K.M).astype(np.int32)
            if time.time() - last_log > 30:
                last_log = time.time()
                log(f"[{seed_tag}] it={it} t={time.time()-t0:.0f}s cur={cur} best={best} "
                    f"({it/max(time.time()-t0,1e-9):.0f} it/s)")
        return {"size": best, "points": sorted(int(p) for p in np.flatnonzero(bestS)),
                "iterations": it, "seconds": round(time.time() - t0, 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=600)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--maxdrop", type=int, default=4)
    ap.add_argument("--cols-t", type=int, default=3)
    ap.add_argument("--target", type=int, default=150)
    ap.add_argument("--initw", default="")
    ap.add_argument("--out", default="")
    ap.add_argument("--log", default="")
    args = ap.parse_args()

    LINES, INC, LT = K.load_board()
    eng = ILS(LINES, INC, seed=args.seed)
    init = None
    if args.initw:
        with open(args.initw, "r", encoding="utf-8") as f:
            init = sorted(json.load(f)["points"])
        print(f"init from {args.initw}: {len(init)} points", flush=True)
    logf = open(args.log, "a", encoding="utf-8") if args.log else None

    def log(msg):
        print(msg, flush=True)
        if logf:
            logf.write(msg + "\n")
            logf.flush()

    res = eng.run(args.seconds, maxdrop=args.maxdrop, cols_t=args.cols_t,
                  init_pts=init, log=log, target=args.target, seed_tag=f"s{args.seed}")
    chk = K.verify_set(res["points"], LINES, INC)
    log(f"[s{args.seed}] FINAL size={res['size']} valid={chk['three_safe']} "
        f"hist={chk['line_hist']} iters={res['iterations']} {res['seconds']}s")
    single = None
    try:
        h = [int(x.split()[0]) for x in open(K.BOARD_PATH, encoding="utf-8")]
    except Exception:
        pass
    out = args.out or f"ils_{res['size']}_seed{args.seed}.json"
    K.write_json({
        "kind": "w37_3safe_witness", "board": K.BOARD_PATH,
        "size": res["size"], "line_hist": chk["line_hist"],
        "max_line_count": chk["max_line_count"], "points": res["points"],
        "verification": chk,
        "search": {"method": "ILS: drop k + force-add + greedy refill",
                   "seed": args.seed, "iterations": res["iterations"],
                   "seconds": res["seconds"], "maxdrop": args.maxdrop,
                   "cols_t": args.cols_t,
                   "init": args.initw or "greedy from empty"},
    }, out)
    log(f"[s{args.seed}] wrote {out}")
    if logf:
        logf.close()


if __name__ == "__main__":
    main()
