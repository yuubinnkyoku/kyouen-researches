"""Close m = 5 for Q(4,9): a direct exact-5 cover of W(3,9).

K1687 constructs and verifies m-ovoids of Q(4,9) for m = 1,2,3,4 and, by
complement, m = 6,7,8,9.  The single gap is m = 5, because 10 - 5 = 5 makes it
self-complementary: it cannot come from a small union of disjoint spreads unless
five of them can be packed.

The union-of-spreads route is not required, however.  A 5-ovoid of Q(4,9) is
exactly a set of 410 lines of W(3,9) with every one of the 820 points on exactly
five of them.  That is a plain 0/1 feasibility problem: 820 variables, 820 rows,
right-hand side 5.  This script solves it directly with HiGHS and verifies any
solution exactly, so a hit closes the spectrum without needing a pentac.

The script also records the spread-packing route as a diagnostic: how many
pairwise disjoint spreads a randomized greedy chain reaches.  Reading the two
numbers together says whether m=5 came from a genuine pentac or from a 5-cover
with no spread structure.
"""

import json
import os
import pickle
import random
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
Q = 9


def load():
    d = pickle.load(open(os.path.join(OUT, "W_q9.pkl"), "rb"))
    pts, lines = d["pts"], d["lines"]
    n = len(pts)
    assert n == 820 and len(lines) == 820
    return pts, [frozenset(L) for L in lines], n


def verify_cover(chosen, line_sets, n, m):
    deg = {}
    for li in chosen:
        for p in line_sets[li]:
            deg[p] = deg.get(p, 0) + 1
    hist = {}
    for p in range(n):
        v = deg.get(p, 0)
        hist[v] = hist.get(v, 0) + 1
    return hist == {m: n}, {str(a): b for a, b in hist.items()}


def solve_direct(line_sets, n, m=5, time_limit=1200.0):
    rows, cols = [], []
    for li, L in enumerate(line_sets):
        for p in L:
            rows.append(p)
            cols.append(li)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, len(line_sets)))
    cons = [LinearConstraint(A, np.full(n, m), np.full(n, m))]
    t0 = time.time()
    res = milp(
        c=np.zeros(len(line_sets)),
        constraints=cons,
        integrality=np.ones(len(line_sets)),
        bounds=Bounds(np.zeros(len(line_sets)), np.ones(len(line_sets))),
        options={"time_limit": float(time_limit), "mip_rel_gap": 0.0},
    )
    dt = time.time() - t0
    rec = {
        "job": "direct_exact_cover",
        "m": m,
        "time_limit_s": time_limit,
        "wall_s": round(dt, 2),
        "status": int(res.status),
        "status_meaning": {0: "optimal", 1: "time limit", 2: "infeasible"}.get(
            int(res.status), str(res.message)[:60]
        ),
        "nodes": int(getattr(res, "mip_node_count", -1) or -1),
    }
    if res.x is not None:
        chosen = [j for j, v in enumerate(res.x) if round(v) == 1]
        ok, hist = verify_cover(chosen, line_sets, n, m)
        rec["lines_chosen"] = len(chosen)
        rec["cover_degree_histogram"] = hist
        rec["verified_m_cover"] = bool(ok)
        if ok:
            rec["line_set"] = chosen
    else:
        rec["verified_m_cover"] = False
    print(json.dumps({k: v for k, v in rec.items() if k != "line_set"}), flush=True)
    return rec


def greedy_packing(line_sets, n, restarts=40, seed=0):
    """Randomized greedy chain: how many pairwise disjoint spreads can we stack?"""
    rng = random.Random(seed)
    best = 0
    for _ in range(restarts):
        used_lines = set()
        used_points = set()
        count = 0
        while True:
            # a spread in the remaining lines covering the remaining points
            rem_pts = set(range(n)) - used_points
            cand = [li for li, L in enumerate(line_sets)
                    if li not in used_lines and not (L & used_points)]
            order = cand[:]
            rng.shuffle(order)
            pick = None
            # greedy exact cover with randomized order
            def rec(remp, avail, acc):
                if not remp:
                    return acc
                p = min(remp)
                local = [li for li in avail if p in line_sets[li]]
                rng.shuffle(local)
                for li in local:
                    a2 = [x for x in avail if not (line_sets[x] & line_sets[li])]
                    r = rec(remp - line_sets[li], a2, acc + [li])
                    if r is not None:
                        return r
                return None

            pick = rec(frozenset(rem_pts), order, [])
            if pick is None:
                break
            count += 1
            used_lines |= set(pick)
            for li in pick:
                used_points |= line_sets[li]
            if len(used_points) == n and count >= 1:
                used_points = set()
            if count >= 6:
                break
        best = max(best, count)
    return best


if __name__ == "__main__":
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 1200.0
    pts, line_sets, n = load()
    out = {"jobs": []}

    # sanity: the full line set is a 10-cover, so the encoding is right
    ok, hist = verify_cover(list(range(len(line_sets))), line_sets, n, 10)
    out["encoding_check_full_set_is_10cover"] = {"ok": ok, "histogram": hist}
    assert ok, hist

    out["jobs"].append(solve_direct(line_sets, n, 5, budget))
    with open(os.path.join(OUT, "m5_cover.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("greedy packing (randomized, 40 restarts):", greedy_packing(line_sets, n), flush=True)
    print("done", flush=True)
