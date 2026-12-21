"""Exact enumeration of m-ovoids / m-covers of W(3,q), with counts.

The integer program in `spectrum_mip.py` decides existence but cannot count and
cannot certify infeasibility at q = 7.  This is a direct exhaustive search with a
canonical branching rule:

  * state = the set of chosen objects and, for every constraint, how many chosen
    objects it sees;
  * the next constraint is always the smallest-index one that is not yet
    saturated, so a given solution is produced along exactly one path (no
    duplicates, no missed solutions);
  * at that constraint pick any `need = m - seen` of its still-available objects,
    add them all, and prune as soon as some constraint exceeds m.

Both sides are the same search with the roles of "object" and "constraint" swapped:

  * line side  (m-cover): objects = lines, constraints = points;
  * point side (m-ovoid): objects = points, constraints = lines.

Validation: at q = 3 the point side with m = 2 must give 432, the count recorded in
K1695 by an independent implementation, and m = 3 must give 0.
"""

import argparse
import json
from itertools import combinations
from pathlib import Path

import numpy as np

import spectrum_mip as S

OUT = Path(__file__).parent / "output"


def enumerate_side(q, N, m, side, cap, max_store=400):
    """All solutions up to `max_store` (the count is always exact)."""
    n = N.shape[0]
    assert n == N.shape[1]
    if side == "line":
        # objects = lines, constraints = points
        const_sets = [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)]
        obj_sets = [set(np.nonzero(N[l])[0].tolist()) for l in range(n)]
    elif side == "point":
        const_sets = [set(np.nonzero(N[l])[0].tolist()) for l in range(n)]
        obj_sets = [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)]
    else:
        raise ValueError(side)

    seen = [0] * n
    chosen = set()
    found = []
    count = [0]
    state = {"nodes": 0, "capped": False}

    def rec(start):
        state["nodes"] += 1
        if state["nodes"] > cap or state["capped"]:
            state["capped"] = True
            return
        target = next((c for c in range(start, n) if seen[c] < m), None)
        if target is None:
            if all(s == m for s in seen):
                count[0] += 1
                if len(found) < max_store:
                    found.append(frozenset(chosen))
            return
        if seen[target] > m:
            return
        need = m - seen[target]
        avail = [o for o in const_sets[target] if o not in chosen]
        if len(avail) < need:
            return
        for combo in combinations(avail, need):
            added = []
            ok = True
            for o in combo:
                chosen.add(o)
                for c in obj_sets[o]:
                    seen[c] += 1
                    added.append(c)
                    if seen[c] > m:
                        ok = False
            if ok:
                rec(target)
            for c in added:
                seen[c] -= 1
            for o in combo:
                chosen.discard(o)
            if state["capped"]:
                return

    rec(0)
    return found, count[0], state["capped"], state["nodes"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=3)
    ap.add_argument("--cap", type=int, default=3 * 10 ** 6)
    ap.add_argument("--max-report", type=int, default=3)
    ap.add_argument("--sides", default="point,line")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    q = args.q
    pts, lines, N = S.build(q)
    n = N.shape[0]
    print(f"W(3,{q}): {n} points, {n} lines", flush=True)

    payload = {"q": q, "n": n, "sides": {}}
    for side in args.sides.split(","):
        for m in range(1, q + 1):
            found, total, capped, nodes = enumerate_side(q, N, m, side, args.cap)
            # independent re-verification of every reported solution
            other = ([set(np.nonzero(N[l])[0].tolist()) for l in range(n)]
                     if side == "point"
                     else [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)])
            for sol in found[:2000]:
                for s in other:
                    assert len(s & sol) == m, (side, m, len(s & sol))
            print(f"q={q} {side:5s} m={m}: count={total} capped={capped} "
                  f"nodes={nodes}", flush=True)
            payload["sides"][f"{side}_m{m}"] = {
                "count": total,
                "capped": capped,
                "nodes": nodes,
                "examples": [sorted(s) for s in sorted(found, key=sorted)[:args.max_report]],
            }
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(payload, indent=1))
    print(json.dumps({k: v["count"] for k, v in payload["sides"].items()}))


if __name__ == "__main__":
    main()
