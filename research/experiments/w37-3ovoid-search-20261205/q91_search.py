"""Exact search for m-ovoids of W(3,q): m = 3 (Q9.1) plus the m = 1,2 controls.

Three independent methods, all exact:

  ilp     -- 0/1 integer program  A x = m*1  handed to HiGHS (scipy.optimize.milp)
  dfs     -- depth-first search over a *spread* transversal: a spread is a set of
             q^2+1 disjoint isotropic lines partitioning the points, every line
             meets a spread line in exactly m points, so an m-ovoid is a choice
             of m of the q+1 points on each of the q^2+1 spread lines
             (K1652: the spread resolution is lossless).  Propagation on the
             remaining lines prunes; node/leaf counts are recorded.
  brute   -- complete enumeration of ALL spread transversals by mixed-radix
             counting (no propagation, no heuristics).  Only affordable when
             C(q+1,m)^(q^2+1) is small, i.e. q = 3.

q = 3 is decided by brute force over all C(4,3)^10 = 4^10 transversals (complete,
so UNSAT is a proof).  q = 5 and q = 7 get the ILP and the DFS with budgets.

Usage:
    python q91_search.py --q 3 --m 1 --method brute
    python q91_search.py --q 5 --m 3 --method ilp --limit 300
    python q91_search.py --q 7 --m 3 --method dfs --limit 300 --node-budget 2000000
"""
import argparse
import itertools
import json
import os
import sys
import time

import numpy as np
import scipy.sparse as sp
from scipy.optimize import Bounds, LinearConstraint, milp

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "w37-collinearity-isoperimetry-20261204")
sys.path.insert(0, os.path.abspath(BASE))

from geom import W  # noqa: E402

OUTDIR = os.path.join(HERE, "output")


def geometry(q):
    w = W(q)
    v = len(w.pts)
    lines = [sorted(L) for L in w.iso_idx]
    return w, v, lines


def incidence(v, lines):
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            rows.append(li)
            cols.append(p)
    return sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), v))


def find_spread(v, lines, q):
    """Partition the point set into q^2+1 disjoint isotropic lines (exact cover)."""
    through = [[] for _ in range(v)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    spread = []
    used = [False] * v

    def rec():
        try:
            p = used.index(False)
        except ValueError:
            return True
        for li in through[p]:
            L = lines[li]
            if any(used[x] for x in L):
                continue
            for x in L:
                used[x] = True
            spread.append(li)
            if rec():
                return True
            spread.pop()
            for x in L:
                used[x] = False
        return False

    assert rec(), "no spread found"
    assert len(spread) == q * q + 1, (len(spread), q)
    return spread


def check_solution(x, v, lines, m):
    """Plain integer checks: 0/1, every line has exactly m points."""
    if set(x) - {0, 1}:
        return False, "not 0/1"
    if len(x) != v:
        return False, "wrong length"
    for L in lines:
        if sum(x[p] for p in L) != m:
            return False, "line load != m"
    return True, "ok"


# --------------------------------------------------------------------------- ILP
def run_ilp(q, m, limit):
    w, v, lines = geometry(q)
    A = incidence(v, lines)
    rng = np.random.default_rng(20261205)
    c = rng.integers(0, 3, size=v).astype(float)
    res = milp(c=c,
               constraints=LinearConstraint(A, np.full(len(lines), m),
                                            np.full(len(lines), m)),
               integrality=np.ones(v), bounds=Bounds(0, 1),
               options={"time_limit": limit, "mip_rel_gap": 0.0, "disp": False})
    out = dict(method="ilp", q=q, m=m, limit=limit, status=int(res.status),
               message=str(res.message), wall_seconds=None,
               mip_node_count=getattr(res, "mip_node_count", None),
               mip_dual_bound=getattr(res, "mip_dual_bound", None),
               mip_gap=getattr(res, "mip_gap", None))
    if res.x is not None:
        x = [int(round(t)) for t in res.x]
        ok, why = check_solution(x, v, lines, m)
        out["solution"] = [p for p in range(v) if x[p] == 1]
        out["solution_ok"] = ok
        out["solution_check"] = why
    return out


# --------------------------------------------------------------------------- DFS
def run_dfs(q, m, limit, node_budget, seed=0):
    w, v, lines = geometry(q)
    target = m * (q * q + 1)
    spread = find_spread(v, lines, q)
    spread_lines = [lines[li] for li in spread]
    on_spread = {}
    for i, L in enumerate(spread_lines):
        for p in L:
            on_spread[p] = i
    # lines grouped for propagation: every line, in a fixed order
    state = [-1] * v            # -1 undecided, 0 out, 1 in
    cnt = [0] * len(lines)
    und = [len(L) for L in lines]
    line_of = [[] for _ in range(v)]
    for li, L in enumerate(lines):
        for p in L:
            line_of[p].append(li)

    rnd = __import__("random").Random(seed)
    nodes = [0]
    leaves = [0]
    best = [0]               # largest number of decided points at a leaf/abort
    deadline = time.time() + limit
    found = []
    aborted = [False]

    def assign(p, val, trail):
        # NOTE: the point enters the trail *before* the consistency test, so a
        # failed assignment is undone by unassign_all as well.  (Forgetting this
        # silently corrupted cnt/und and made the DFS prune valid branches.)
        state[p] = val
        trail.append(p)
        for li in line_of[p]:
            cnt[li] += val
            und[li] -= 1
            if cnt[li] > m or cnt[li] + und[li] < m:
                return False
        return True

    def unassign_all(trail):
        for p in reversed(trail):
            val = state[p]
            for li in line_of[p]:
                cnt[li] -= val
                und[li] += 1
            state[p] = -1
        trail.clear()

    def propagate(trail):
        changed = True
        while changed:
            changed = False
            ones = 0
            undecided = 0
            for s in state:
                if s == 1:
                    ones += 1
                elif s == -1:
                    undecided += 1
            if ones > target or ones + undecided < target:
                return False
            for li, L in enumerate(lines):
                if cnt[li] == m and und[li] > 0:
                    for p in L:
                        if state[p] == -1:
                            if not assign(p, 0, trail):
                                return False
                            changed = True
                elif cnt[li] + und[li] == m and und[li] > 0:
                    for p in L:
                        if state[p] == -1:
                            if not assign(p, 1, trail):
                                return False
                            changed = True
                if und[li] == 0 and cnt[li] != m:
                    return False
        return True

    def rec():
        nodes[0] += 1
        if nodes[0] > node_budget or time.time() > deadline:
            aborted[0] = True
            return False
        # branch on the spread line with the fewest free points
        cand = None
        for i, L in enumerate(spread_lines):
            free = [p for p in L if state[p] == -1]
            if free and (cand is None or len(free) < len(cand[1])):
                cand = (L, free)
        if cand is not None:
            L, free = cand
            ones = sum(1 for p in L if state[p] == 1)
            need = m - ones
            if need < 0 or need > len(free):
                return False
            best[0] = max(best[0], sum(1 for s in state if s != -1))
            opts = list(itertools.combinations(free, need))
            if seed:
                rnd.shuffle(opts)
            for pick in opts:
                pick = set(pick)
                trail = []
                ok = True
                order = list(free)
                if seed:
                    rnd.shuffle(order)
                for p in order:
                    if not assign(p, 1 if p in pick else 0, trail):
                        ok = False
                        break
                if ok:
                    ok = propagate(trail)
                if ok:
                    if rec():
                        return True
                unassign_all(trail)
                if aborted[0]:
                    return False
            return False
        leaves[0] += 1
        best[0] = max(best[0], v)
        found.append(list(state))
        return True

    t0 = time.time()
    hit = rec()
    wall = time.time() - t0
    out = dict(method="dfs", q=q, m=m, limit=limit, node_budget=node_budget,
               seed=seed,
               nodes=nodes[0], leaves=leaves[0], spread_size=len(spread_lines),
               branch_width_per_line=len(list(itertools.combinations(range(q + 1), m))),
               transversal_space=len(list(itertools.combinations(range(q + 1), m))) ** (q * q + 1),
               aborted=aborted[0], found=bool(hit), wall_seconds=round(wall, 3),
               max_decided=best[0])
    if hit:
        x = [1 if s == 1 else 0 for s in found[0]]
        ok, why = check_solution(x, v, lines, m)
        out["solution"] = [p for p in range(v) if x[p] == 1]
        out["solution_ok"] = ok
        out["solution_check"] = why
    return out


# ------------------------------------------------------------------------- brute
def run_brute(q, m):
    """All spread transversals by mixed-radix counting; complete by construction."""
    w, v, lines = geometry(q)
    spread = find_spread(v, lines, q)
    lines = [tuple(L) for L in lines]
    spread_lines = [lines[li] for li in spread]
    choices = list(itertools.combinations(range(q + 1), m))
    nb = len(choices)
    total = nb ** len(spread_lines)
    mask_of = []          # mask_of[j][d] = bitmask of the chosen points
    for L in spread_lines:
        mask_of.append([sum(1 << L[j] for j in c) for c in choices])
    line_masks = [sum(1 << p for p in L) for L in lines]
    digits = [0] * len(spread_lines)
    spreadsol = 0
    fullsol = 0
    example = None
    t0 = time.time()
    while True:
        S = 0
        for j, d in enumerate(digits):
            S |= mask_of[j][d]
        spreadsol += 1
        ok = True
        for lm in line_masks:
            if bin(S & lm).count("1") != m:
                ok = False
                break
        if ok:
            fullsol += 1
            if example is None:
                example = [p for p in range(v) if (S >> p) & 1]
        # odometer
        k = len(spread_lines) - 1
        while k >= 0:
            digits[k] += 1
            if digits[k] < nb:
                break
            digits[k] = 0
            k -= 1
        if k < 0:
            break
    out = dict(method="brute", q=q, m=m, transversals=total, examined=spreadsol,
               solutions=fullsol, wall_seconds=round(time.time() - t0, 3),
               complete=(total == spreadsol))
    if example is not None:
        x = [0] * v
        for p in example:
            x[p] = 1
        ok, why = check_solution(x, v, lines, m)
        out["solution"] = example
        out["solution_ok"] = ok
        out["solution_check"] = why
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--method", choices=["ilp", "dfs", "brute"], required=True)
    ap.add_argument("--limit", type=float, default=300.0)
    ap.add_argument("--node-budget", type=int, default=2_000_000)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    t0 = time.time()
    if args.method == "ilp":
        out = run_ilp(args.q, args.m, args.limit)
        out["wall_seconds"] = round(time.time() - t0, 3)
    elif args.method == "dfs":
        out = run_dfs(args.q, args.m, args.limit, args.node_budget, args.seed)
    else:
        out = run_brute(args.q, args.m)

    os.makedirs(OUTDIR, exist_ok=True)
    path = os.path.join(OUTDIR, f"q{args.q}_m{args.m}_{args.method}.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)

    brief = {k: v for k, v in out.items() if k != "solution"}
    print(json.dumps(brief, indent=1, sort_keys=True))
    if out.get("solution") is not None:
        print(f"solution size = {len(out['solution'])}, ok = {out.get('solution_ok')}"
              f" ({out.get('solution_check')})")
    print(f"wrote {os.path.relpath(path, HERE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
