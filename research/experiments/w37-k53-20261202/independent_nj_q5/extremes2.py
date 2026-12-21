"""Fourth stage: warm-started extreme-profile search.

Seeds each climb from an example 3-ovoid that already has an extreme n_0 or n_3
in the random sample (read from nj_profiles.json), then pushes further.
Appends results to extremes.json.
"""
import json
import multiprocessing as mp
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w35lib as W
import extreme_walk as EW

HERE = os.path.dirname(os.path.abspath(__file__))
NPTS = W.NPTS


def task(args):
    direction, pts, seed = args
    rng = random.Random(seed)
    g = EW.G
    mask = 0
    for p in pts:
        mask |= 1 << p
    # sanity: must be a 3-ovoid
    if W.cost_of(g, mask, 3) != 0:
        return direction, None
    best = EW.climb(g, 3, rng, direction, mask, max_steps=6000, k_cand=20)
    return direction, dict(sec=best[1], nj=list(best[2]),
                           points=[p for p in range(NPTS) if (best[3] >> p) & 1])


def main():
    with open(os.path.join(HERE, "nj_profiles.json"), encoding="utf-8") as f:
        data = json.load(f)
    tab = data["profiles"]["m=3"]["table"]
    seeds = {}
    seeds["min0"] = sorted(tab, key=lambda r: r["nj"][0])[0]
    seeds["max0"] = sorted(tab, key=lambda r: -r["nj"][0])[0]
    seeds["min3"] = sorted(tab, key=lambda r: r["nj"][3])[0]
    seeds["max3"] = sorted(tab, key=lambda r: -r["nj"][3])[0]
    tasks = []
    for direction, r in seeds.items():
        print(f"warm start {direction}: {r['nj']}")
        for k in range(6):
            tasks.append((direction, r["example_points"], 900_000 + len(tasks)))
    res = {}
    with mp.Pool(min(6, os.cpu_count() or 2), initializer=EW.init_worker) as pool:
        for direction, r in pool.imap_unordered(task, tasks, chunksize=1):
            if r:
                res.setdefault(direction, []).append(r)
    path = os.path.join(HERE, "extremes.json")
    with open(path, encoding="utf-8") as f:
        old = json.load(f)
    for direction, rs in res.items():
        rs.sort(key=lambda r: r["sec"])
        prev = old.get(direction) or {}
        prev_best = prev.get("best")
        cand = rs[0]["nj"]
        # keep the strictly better one (lower sec = more extreme)
        sec_new, sec_old = rs[0]["sec"], None
        if prev_best is not None:
            sec_old = {"max0": -prev_best[0], "min0": prev_best[0],
                       "max3": -prev_best[3], "min3": prev_best[3]}[direction]
        if sec_old is None or sec_new < sec_old:
            old[direction] = dict(best=cand, best_points=rs[0]["points"],
                                  all_profiles=[r["nj"] for r in rs],
                                  distinct=len({tuple(r["nj"]) for r in rs}),
                                  source="warm-start climb")
        else:
            old[direction]["warm_best"] = cand
        print(f"{direction}: warm-start best {cand} (previous {prev_best})")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(old, f, indent=1)
    print("updated extremes.json")


if __name__ == "__main__":
    main()
