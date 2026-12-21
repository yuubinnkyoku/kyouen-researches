"""Tabu search for line-side k-covers of W(3,q).

Cost:  sum over points of (count_p - k)^2 .  A move swaps one chosen line for
one unchosen line, keeping the number of lines fixed at k(q^2+1).

Vectorised delta: for a fixed line `a` to remove and any candidate `b` to add,

    delta(a,b) = sum_{p in a} (-2(c_p-k)+1) + sum_{p in b} (2(c_p-k)+1)
                 - 2*|a cap b|

(the last term because a point in both lines keeps its count).

Finding a solution is a proof of existence (the witness is verified by an
exact recount).  Failure to find one is only evidence.

Usage:
  python tabu_covers.py --q 7 --k 2 --restarts 40 --iters 4000
"""

import argparse
import json
import sys
import time

import numpy as np

from w37geo import incidence


def run(q, k, restarts, iters, tenure, seed):
    points, lines, point_lines = incidence(q)
    npts, nl = len(points), len(lines)
    m = k * (q * q + 1)
    rng = np.random.default_rng(seed)

    # incidence matrix lines x points
    L = np.zeros((nl, npts), dtype=np.int64)
    for li, ln in enumerate(lines):
        for p in ln:
            L[li, p] = 1

    best_cost = None
    found = []
    for r in range(restarts):
        chosen = np.zeros(nl, dtype=bool)
        idx = rng.choice(nl, size=m, replace=False)
        chosen[idx] = True
        c = L[chosen].sum(axis=0)
        cost = int(((c - k) ** 2).sum())
        tabu = np.zeros(nl, dtype=np.int64)
        for it in range(iters):
            if cost == 0:
                found.append(sorted(np.flatnonzero(chosen).tolist()))
                break
            dc = 2 * (c - k) + 1                      # cost change when count +1
            dr = -2 * (c - k) + 1                     # cost change when count -1
            A = np.flatnonzero(chosen)
            Bmask = ~chosen
            rem = dr[A]                               # (na,)
            add = L @ dc                              # (nl,)
            # pairwise correction 2*|a cap b|
            corr = L[A] @ L.T                         # (na, nl)
            delta = rem[:, None] + add[None, :] - 2 * corr
            delta[:, ~Bmask] = 10 ** 9                # cannot add an already chosen line
            delta[tabu[A] > it, :] = 10 ** 9          # tabu on the removed line
            flat = int(np.argmin(delta))
            ia, ib = divmod(flat, nl)
            a, b = int(A[ia]), int(ib)
            if delta[ia, ib] >= 10 ** 9:
                # everything tabu: clear the tabu list and continue
                tabu[:] = 0
                continue
            chosen[a] = False
            chosen[b] = True
            c = L[chosen].sum(axis=0)
            cost = int(((c - k) ** 2).sum())
            tabu[a] = it + tenure
        if best_cost is None or cost < best_cost:
            best_cost = cost
    return points, lines, point_lines, found, best_cost, m


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--k", type=int, default=2)
    ap.add_argument("--restarts", type=int, default=20)
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--tenure", type=int, default=12)
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--dump", default="")
    args = ap.parse_args(argv)

    t0 = time.time()
    points, lines, point_lines, found, best_cost, m = run(
        args.q, args.k, args.restarts, args.iters, args.tenure, args.seed)
    out = {
        "q": args.q,
        "k": args.k,
        "num_lines_target": m,
        "solutions_found": len(found),
        "best_residual_cost": best_cost,
    }
    if found:
        chosen = found[0]
        counts = [0] * len(points)
        for li in chosen:
            for p in lines[li]:
                counts[p] += 1
        out["verified_cover"] = all(c == args.k for c in counts)
        out["num_lines"] = len(chosen)
        if args.dump:
            with open(args.dump, "w", encoding="utf-8", newline="\n") as f:
                json.dump({"q": args.q, "k": args.k, "lines": chosen}, f)
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
