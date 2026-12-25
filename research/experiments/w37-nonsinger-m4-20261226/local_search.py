"""Simulated-annealing / steepest-descent local search for m=4 line covers.

State: 200 selected lines out of 400. Objective f(y) = sum_p (load_p - 4)^2.
A 1-swap (remove selected L, add unselected M) has exact delta
    f' - f = 16 - 2*O[L,M] - 2*s[L] + 2*s[M],   s[K] = sum_{p in K} (load_p - 4),
where O[L,M] = |L cap M| is 1 for adjacent lines and 0 for skew lines (the
intersection point, when present, is unchanged by the swap).
Incremental update of s after the swap: s <- s - O[L,:] + O[M,:], where
O[K,J] = |K cap J| (8 on diagonal, 1 if adjacent, 0 if skew).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from collections import Counter

import numpy as np

import common as C


def overlap_matrix(G):
    # incidence A[p,L] = 1 iff point p lies on line L  (points x lines)
    inc = np.zeros((400, 400), dtype=np.int16)
    for L, pts in enumerate(G["iso_lines"]):
        inc[list(pts), L] = 1
    return inc


def objective(loads):
    d = loads - 4
    return int(np.dot(d, d))


def search(args):
    t0 = time.time()
    G = C.build()
    S = C.load_singer(G)
    known = C.load_known_2covers(G)
    known_keys = {tuple(c["lines"]): c["id"] for c in S["covers"]}
    known_hashes = {C.cover_hash(c["lines"]): c["id"] for c in S["covers"]}
    A = overlap_matrix(G)  # A[p, L] = 1 iff p in L (400 points x 400 lines)
    O = (A.T @ A).astype(np.int16)  # O[K,J] = |K cap J|
    assert O.shape == (400, 400)
    assert np.all(np.diag(O) == 8)
    At = A.T.copy()
    rng = np.random.default_rng(args.seed)

    def init_state(kind):
        y = np.zeros(400, dtype=np.int8)
        if kind == "random":
            idx = rng.choice(400, size=200, replace=False)
            y[idx] = 1
        elif kind == "singer":
            ci = int(rng.integers(12))
            y[S["covers"][ci]["lines"]] = 1
        elif kind == "kernel":
            # near a Singer cover: flip k random lines by random swaps
            ci = int(rng.integers(12))
            y[S["covers"][ci]["lines"]] = 1
            for _ in range(args.perturb):
                sel = np.where(y == 1)[0]
                uns = np.where(y == 0)[0]
                L = int(rng.choice(sel))
                M = int(rng.choice(uns))
                y[L] = 0
                y[M] = 1
        else:
            raise ValueError(kind)
        return y

    def compute_s(loads):
        # s[L] = sum_{p in L} (load_p - 4) = (A.T @ d)[L]
        return (A.T @ (loads.astype(np.int32) - 4)).astype(np.int32)

    solutions = []
    seen = set()
    stats_restarts = []
    deadline = t0 + args.time
    restart = 0
    while time.time() < deadline and len(solutions) < args.max_sols:
        kinds = args.init.split(",")
        kind = kinds[restart % len(kinds)]
        y = init_state(kind)
        loads = (A @ y.astype(np.int32)).astype(np.int32)
        s = compute_s(loads)
        f = objective(loads)
        best_f = f
        best_y = y.copy()
        t_restart = time.time()
        steps = 0
        accepts = 0
        T0 = args.t_start
        T1 = args.t_end
        local_sols = 0
        while True:
            now = time.time()
            if now >= deadline or len(solutions) >= args.max_sols:
                break
            if now - t_restart > args.restart_time:
                break
            # temperature by fraction of restart time
            frac = (now - t_restart) / args.restart_time
            T = T0 * (T1 / T0) ** min(1.0, frac)
            steps += 1
            # pick candidates
            sel = np.flatnonzero(y)
            uns = np.flatnonzero(1 - y)
            if args.move == "greedy":
                L = int(sel[np.argmax(s[sel])])
                M = int(uns[np.argmin(s[uns])])
            elif args.move == "random":
                L = int(sel[rng.integers(len(sel))])
                M = int(uns[rng.integers(len(uns))])
            elif args.move == "best_random":
                # sample a few random pairs, take best delta
                k = args.samples
                Ls = sel[rng.integers(len(sel), size=k)]
                Ms = uns[rng.integers(len(uns), size=k)]
                deltas = 16 - 2 * O[Ls, Ms] - 2 * s[Ls] + 2 * s[Ms]
                j = int(np.argmin(deltas))
                L, M = int(Ls[j]), int(Ms[j])
            else:
                raise ValueError(args.move)
            delta = int(16 - 2 * O[L, M] - 2 * s[L] + 2 * s[M])
            if delta <= 0 or rng.random() < math.exp(-delta / max(T, 1e-9)):
                # apply swap
                y[L] = 0
                y[M] = 1
                s = s - O[L] + O[M]
                # update loads
                for p in G["iso_lines"][L]:
                    loads[p] -= 1
                for p in G["iso_lines"][M]:
                    loads[p] += 1
                f += delta
                if steps <= 50 or steps % 5000 == 0:
                    assert f == objective(loads), ("delta drift", steps, f, objective(loads))
                    if steps <= 50:
                        assert np.array_equal(s, compute_s(loads)), ("s drift", steps)
                accepts += 1
                if f < best_f:
                    best_f = f
                    best_y = y.copy()
                if f == 0:
                    lines = [int(x) for x in np.flatnonzero(y)]
                    ok, info = C.verify_lines_load(G, lines, 4, 200)
                    h = C.cover_hash(lines)
                    local_sols += 1
                    if not ok:
                        print(f"[ls {args.tag}] INTERNAL ERROR false f=0: {info} restart={restart} step={steps}", flush=True)
                        raise SystemExit(2)
                    if h not in seen:
                        seen.add(h)
                        ov = {k: len(set(lines) & set(known[k])) for k in known}
                        solutions.append({"hash": h, "lines": lines, "known_match": known_hashes.get(h), "overlap_known2": ov,
                                          "init": kind, "restart": restart, "step": steps, "accepts": accepts})
                        print(f"[ls {args.tag}] SOL #{len(solutions)} hash={h} known={known_hashes.get(h)} ov={ov} init={kind} restart={restart} steps={steps} t={time.time()-t0:.1f}s", flush=True)
                        break
                if args.max_steps and steps >= args.max_steps:
                    break
            if steps % 20000 == 0 and args.max_steps and steps >= args.max_steps:
                break
        stats_restarts.append({"restart": restart, "init": kind, "best_f": int(best_f), "final_f": int(f), "steps": steps, "accepts": accepts, "time_s": round(time.time() - t_restart, 2)})
        if args.verbose or best_f <= 4:
            print(f"[ls {args.tag}] restart {restart} init={kind} best_f={best_f} final_f={f} steps={steps} acc={accepts} t={time.time()-t_restart:.1f}s", flush=True)
        restart += 1
    out = {
        "experiment": "w37-nonsinger-m4-20261226",
        "tag": args.tag,
        "params": vars(args),
        "wall_s": round(time.time() - t0, 3),
        "num_solutions": len(solutions),
        "num_distinct": len({s["hash"] for s in solutions}),
        "solutions": solutions,
        "restarts": stats_restarts,
    }
    C.OUT.mkdir(exist_ok=True)
    with open(C.OUT / f"ls_{args.tag}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(f"[ls {args.tag}] DONE sols={len(solutions)} restarts={restart} wall={time.time()-t0:.2f}s", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--init", default="random", help="comma list: random,singer,kernel")
    ap.add_argument("--perturb", type=int, default=20)
    ap.add_argument("--move", default="random", choices=["random", "greedy", "best_random"])
    ap.add_argument("--samples", type=int, default=32)
    ap.add_argument("--t-start", type=float, default=20.0)
    ap.add_argument("--t-end", type=float, default=0.2)
    ap.add_argument("--restart-time", type=float, default=4.0)
    ap.add_argument("--max-steps", type=int, default=0)
    ap.add_argument("--max-sols", type=int, default=30)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    search(args)
