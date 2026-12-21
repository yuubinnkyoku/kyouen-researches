"""Structured search for blocking sets of size 50+m in W(3,7), using a spread.

Exact structure (a theorem, given the spread cut):  if C is a blocking set with
|C| = k <= 53 and S = {L_1..L_50} is the fixed spread, then every spread line
carries at most k-49 points of C and  sum_i |C cap L_i| = k, so

        C = T + E,   T = one chosen point on each L_i (|T| = 50),  |E| = m = k-50,

with E disjoint from T.  Spread lines are then automatically covered, so C is
blocking iff every one of the 350 non-spread lines meets T or E.

This script does tabu search on the 50 spread representatives c_i in L_i (8
choices each) minimising the number of non-spread lines missed by T, and at the
end solves the small max-coverage problem "cover the missed lines with m extra
points" exactly (branch and bound over the points on the missed lines).

  python spread_search.py --m 3 --seconds 120 --restarts 8
"""
import argparse
import json
import random
import time
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
G = np.load(OUT / "geom.npz")
PTS = G["pts"]
LINES = G["lines"]
SPREAD = [int(x) for x in G["spread"]]
N = 400
NL = 400
NCLS = len(SPREAD)

cls = -np.ones(N, dtype=int)
for i, li in enumerate(SPREAD):
    for p in LINES[li]:
        cls[int(p)] = i
assert cls.min() == 0
is_spread_line = np.zeros(NL, dtype=bool)
is_spread_line[SPREAD] = True
NSL = [li for li in range(NL) if not is_spread_line[li]]          # 350 non-spread lines
pt_nsl = [[li for li in NSL if p in set(int(x) for x in LINES[li])] for p in range(N)]
pts_of = [[int(p) for p in LINES[li]] for li in SPREAD]
for p in range(N):
    assert len(pt_nsl[p]) == 7, (p, len(pt_nsl[p]))
NSL_arr = [np.array(pt_nsl[p]) for p in range(N)]
line_pts = [np.array([int(x) for x in LINES[li]]) for li in NSL]


def miss_set(rep):
    cov = np.zeros(NL, dtype=int)
    for i in range(NCLS):
        for li in pt_nsl[rep[i]]:
            cov[li] += 1
    return [li for li in NSL if cov[li] == 0]


def tabu(m, seconds, seed, verbose=True):
    rng = random.Random(seed)
    rep = [rng.choice(pts_of[i]) for i in range(NCLS)]
    nsl = [np.array(pt_nsl[rep[i]]) for i in range(NCLS)]   # current lines per class
    cov = np.zeros(NL, dtype=int)
    for i in range(NCLS):
        cov[nsl[i]] += 1
    unc = int((cov[NSL] == 0).sum())
    best = (unc, list(rep))
    tabu_until = np.zeros((NCLS, 8), dtype=int)
    class_index = [{p: t for t, p in enumerate(pts_of[i])} for i in range(NCLS)]
    it = 0
    t0 = time.time()
    while time.time() - t0 < seconds:
        it += 1
        # --- evaluate all single-class moves -------------------------------------------------
        best_move = None
        best_val = None
        order = list(range(NCLS))
        rng.shuffle(order)
        for i in order:
            old = rep[i]
            for new in pts_of[i]:
                if new == old:
                    continue
                # lines through old lose one, lines through new gain one; only L_i is shared
                dec = int((cov[NSL_arr[old]] == 1).sum())
                inc = int((cov[NSL_arr[new]] == 0).sum())
                val = unc + dec - inc
                is_tabu = tabu_until[i, class_index[i][new]] > it
                if is_tabu and val >= best[0]:
                    continue
                if best_val is None or val < best_val:
                    best_val, best_move = val, (i, old, new, dec, inc)
        if best_move is None:
            break
        i, old, new, dec, inc = best_move
        cov[NSL_arr[old]] -= 1
        cov[NSL_arr[new]] += 1
        rep[i] = new
        unc = unc + dec - inc
        tabu_until[i, class_index[i][old]] = it + 7 + rng.randrange(10)
        if unc < best[0]:
            best = (unc, list(rep))
            if verbose:
                print(f"  seed {seed} iter {it} t={time.time()-t0:.0f}s  uncovered {unc}", flush=True)
    return best, it


def best_extras(rep, m, limit_nodes=2_000_000):
    """Exact max-coverage: can m points cover all non-spread lines missed by rep?"""
    F = miss_set(rep)
    if not F:
        return True, [], F
    if len(F) > 7 * m:
        return False, None, F
    cand = sorted({int(p) for li in F for p in LINES[li]})
    sets = {p: set(li for li in F if p in set(int(x) for x in LINES[li])) for p in cand}
    # branch and bound over m points
    best = [0]

    def rec(chosen, covered, start):
        if len(covered) == len(F):
            return True, chosen
        if len(chosen) == m:
            return None
        # pick the uncovered line with fewest covering points
        uncovered = [li for li in F if li not in covered]
        li = min(uncovered, key=lambda L: sum(1 for p in cand if L in sets[p]))
        for p in sorted(cand, key=lambda p: -len(sets[p] - covered)):
            if li not in sets[p]:
                continue
            if p in chosen:
                continue
            r = rec(chosen + [p], covered | sets[p], 0)
            if r:
                return r
        return None

    r = rec([], set(), 0)
    return (True, r[1], F) if r else (False, None, F)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--restarts", type=int, default=8)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    results = []
    overall = None
    t0 = time.time()
    for s in range(a.restarts):
        best, iters = tabu(a.m, a.seconds / a.restarts, s)
        ok, extras, F = best_extras(best[1], a.m)
        print(f"restart {s}: min uncovered(T) = {best[0]}  iters={iters}  "
              f"|F|={len(F)}  coverable by {a.m} points: {ok}", flush=True)
        rec = {"restart": s, "min_uncovered": best[0], "iters": iters,
               "miss_set_size": len(F), "coverable_by_m": bool(ok)}
        if ok:
            rec["extras"] = extras
            rec["blocking_set"] = sorted(best[1] + [e for e in extras])
            overall = rec
        results.append(rec)
        if best[0] < (results[0]["min_uncovered"] if results else 1 << 30):
            pass
    out = {"m": a.m, "k": 50 + a.m, "seconds_total": round(time.time() - t0, 1),
           "restarts": results, "found_blocking_set": overall}
    print(json.dumps({k2: v for k2, v in out.items() if k2 != "restarts"}, indent=2))
    (OUT / a.out).write_text(json.dumps(out, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
