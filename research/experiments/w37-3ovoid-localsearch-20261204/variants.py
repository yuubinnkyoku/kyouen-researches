"""Variant experiments around the (7,3) target and the K1643 repair heuristic.

1. "heavy" objective (K1643 local-clique repair penalty)
   For x in S the 8 isotropic lines through x must each carry exactly m-1
   further points of S.  The summed penalty is

       Lambda(S) = sum_{x in S} sum_{L ni x} (k_L - m)^2 = sum_L k_L (k_L - m)^2

   (verified numerically below), so it is a reweighting of the load histogram:
   f(k) = (k-m)^2 (1 + lam k).  We search with that objective and report the
   *true* defect of the incumbents.

2. Iterated tabu ("kick"): after a stall, restore the incumbent, apply a few
   random swaps and continue.

3. Warm start: take a 4-ovoid (found by the same code at (7,4)), delete 50 of
   its 200 points and repair.  This is the "4-ovoid minus a 1-ovoid" idea - a
   3-ovoid would be exactly 4-ovoid minus a 1-ovoid, and 1-ovoids do not exist
   in W(3,q) for odd q (Thas), so the warm start starts close and must fail by
   a definite margin if 3-ovoids are absent.

4. Deep runs: much longer budget, to test whether defect 14 can be beaten.
"""

from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np

from search import Problem, campaign, identity_report


def k1643_identity(prob, S):
    """Verify Lambda(S) = sum_L k_L (k_L-m)^2 = sum_{x in S} sum_{L ni x}(k_L-m)^2."""
    loads = prob.loads(S)
    total = 0
    for x in np.flatnonzero(S):
        for L in prob.pt_lines[x]:
            total += int((loads[L] - prob.m) ** 2)
    collapsed = int((loads.astype(np.int64) * (loads - prob.m) ** 2).sum())
    return {"local_sum": total, "collapsed": collapsed, "ok": total == collapsed}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="output/variants.json")
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    keep = set(args.only.split(",")) if args.only else None
    t0 = time.time()
    report = {"q": 7, "m": 3, "target_size": 150, "experiments": {},
              "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    prob = Problem(7, 3)
    procs = min(16, os.cpu_count() or 1)

    # ---- 0. the K1643 collapse, checked numerically -----------------------
    rng = np.random.default_rng(7)
    checks = []
    for _ in range(20):
        S = np.zeros(prob.n, dtype=bool)
        S[rng.choice(prob.n, prob.size, replace=False)] = True
        checks.append(k1643_identity(prob, S))
    report["k1643_collapse_ok"] = all(c["ok"] for c in checks)
    report["k1643_examples"] = checks[:3]
    print(f"K1643 collapse Lambda = sum_L k_L (k_L-m)^2 verified on 20 random "
          f"sets: {report['k1643_collapse_ok']}")

    def run(key, **kw):
        if keep and key not in keep:
            return None
        kw.setdefault("procs", procs)
        t = time.time()
        res = campaign(q=7, m=3, **kw)
        res["wall_seconds"] = round(time.time() - t, 1)
        report["experiments"][key] = res
        return res

    n_r = max(4, int(16 * args.scale))
    it = max(5000, int(60000 * args.scale))
    st = max(2000, it // 5)

    # ---- 1. heavy objective ----------------------------------------------
    for lam in (0.1, 0.25, 1.0):
        run(f"heavy_lam{lam}", restarts=n_r, iters=it, stall=st,
            obj="heavy", lam=lam)

    # ---- 2. iterated tabu ------------------------------------------------
    run("kick8", restarts=n_r, iters=int(40000 * args.scale),
        stall=max(2000, st // 4), kick=8)
    run("kick24", restarts=n_r, iters=int(40000 * args.scale),
        stall=max(3000, st // 3), kick=24)

    # ---- 3. warm start from a 4-ovoid minus 50 points --------------------
    r4 = campaign(q=7, m=4, restarts=16, iters=60000, stall=12000, procs=procs,
                  verbose=False)
    fours = [r["best_set"] for r in r4["per_restart"] if r["best_defect"] == 0]
    report["warm_start_source"] = {
        "n_4ovoids": len(fours),
        "verified": bool(fours) and Problem(7, 4).verify(fours[0])["is_m_ovoid"],
    }
    if fours:
        base = fours[0]
        rng2 = np.random.default_rng(11)
        starts = []
        for _ in range(16):
            sh = list(base)
            rng2.shuffle(sh)
            starts.append(sorted(sh[:150]))
        d0 = [prob.defect(prob.loads(prob.mask_of(s))) for s in starts]
        report["warm_start_initial_defect"] = {
            "min": int(min(d0)), "median": int(np.median(d0)), "max": int(max(d0))}
        run("warm_4ovoid_minus_50", restarts=n_r, iters=it, stall=st,
            init_sets=starts)

    # ---- 4. deep runs ----------------------------------------------------
    run("deep_300k", restarts=n_r, iters=int(300000 * args.scale),
        stall=int(60000 * args.scale))
    run("deep_heavy_300k", restarts=n_r, iters=int(300000 * args.scale),
        stall=int(60000 * args.scale), obj="heavy", lam=0.25)

    # ---- summary ---------------------------------------------------------
    report["wall_seconds"] = round(time.time() - t0, 1)
    report["summary"] = {
        k: {"best_defect": v["best_defect"], "best_viol": v["best_viol"],
            "distribution": v["distribution"], "n_zero": v["n_zero"]}
        for k, v in report["experiments"].items()}
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
    print(json.dumps(report["summary"], indent=1)[:3000])
    print("wrote", args.out, f"({report['wall_seconds']}s)")


if __name__ == "__main__":
    main()
