"""Second stage: moment analysis + search for EXTREME n_j profiles.

(a) For every sampled m-ovoid recompute the full family of moments
    M_t = sum_j C(j,t) n_j  (t = 0..2m) and decide which are forced.
    Theory: M_1, M_2 and (as a consequence) M_3 are forced for m = 3;
    M_t for t >= 4 involve genuinely 3-dimensional collinearity and need not be.
(b) Targeted search: maximise / minimise n_0 and n_3 over 3-ovoids of W(3,5)
    using a penalised hill climb (iso-line cost must stay 0).
Writes extremes.json.
"""
import json
import multiprocessing as mp
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w35lib as W

Q, NPTS = W.Q, W.NPTS
G = None


def init_worker():
    global G
    G = W.build_geometry()


# ---------------------------------------------------------------------------
def objective(geom, mask, m, direction):
    """lexicographic: iso-line cost first, then the secondary statistic."""
    iso_cost = 0
    for li in geom["iso_idx"]:
        d = (geom["masks"][li] & mask).bit_count() - m
        iso_cost += d * d
    nj = W.nj_vector(geom, mask, 2 * m)
    if direction == "max0":
        sec = -nj[0]
    elif direction == "min0":
        sec = nj[0]
    elif direction == "max3":
        sec = -nj[m]
    elif direction == "min3":
        sec = nj[m]
    else:
        sec = 0
    return iso_cost, sec, nj


def climb(geom, m, rng, direction, seed_mask, max_steps=4000, k_cand=16):
    masks, inc_iso = geom["masks"], geom["inc_iso"]
    non_inc = geom["inc"]           # all 31 lines through a point
    iso = geom["iso"]
    npts = NPTS
    mask = seed_mask
    inset = [(mask >> p) & 1 for p in range(npts)]
    c = [0] * len(masks)
    for li in geom["iso_idx"]:
        c[li] = (masks[li] & mask).bit_count()
    cost = 0
    for li in geom["iso_idx"]:
        d = c[li] - m
        cost += d * d
    x = {li: (masks[li] & mask).bit_count() for li in geom["non_idx"]}
    nj = [0] * (2 * m + 1)
    for li in geom["non_idx"]:
        nj[x[li]] += 1
    BIGN = 100000
    sec = {"max0": -nj[0], "min0": nj[0], "max3": -nj[m], "min3": nj[m]}[direction]
    best = (cost, sec, tuple(nj), mask)
    steps = 0
    while steps < max_steps:
        steps += 1
        ins = [p for p in range(npts) if inset[p]]
        outs = [p for p in range(npts) if not inset[p]]
        bd = None
        bp = None
        for _ in range(k_cand):
            p = ins[rng.randrange(len(ins))]
            q = outs[rng.randrange(len(outs))]
            d = 0
            for li in inc_iso[p]:
                if (masks[li] >> q) & 1:
                    continue
                cc = c[li]
                d += BIGN * ((cc - 1 - m) ** 2 - (cc - m) ** 2)
            for li in inc_iso[q]:
                if (masks[li] >> p) & 1:
                    continue
                cc = c[li]
                d += BIGN * ((cc + 1 - m) ** 2 - (cc - m) ** 2)
            # secondary delta: only non-isotropic lines through p or q change
            dsec = 0
            for li in non_inc[p]:
                if iso[li] or ((masks[li] >> q) & 1):
                    continue
                v = x[li]
                dsec += _dsec(direction, v - 1, m) - _dsec(direction, v, m)
            for li in non_inc[q]:
                if iso[li] or ((masks[li] >> p) & 1):
                    continue
                v = x[li]
                dsec += _dsec(direction, v + 1, m) - _dsec(direction, v, m)
            if bd is None or d + dsec < bd:
                bd, bp = d + dsec, (p, q)
        p, q = bp
        take = (bd < 0) or (bd == 0 and rng.random() < 0.5) or (rng.random() < 0.02)
        if take:
            for li in inc_iso[p]:
                if not ((masks[li] >> q) & 1):
                    c[li] -= 1
            for li in inc_iso[q]:
                if not ((masks[li] >> p) & 1):
                    c[li] += 1
            for li in non_inc[p]:
                if iso[li] or ((masks[li] >> q) & 1):
                    continue
                v = x[li]
                if v <= 2 * m:
                    nj[v] -= 1
                x[li] = v - 1
                nj[x[li]] += 1
            for li in non_inc[q]:
                if iso[li] or ((masks[li] >> p) & 1):
                    continue
                v = x[li]
                if v <= 2 * m:
                    nj[v] -= 1
                x[li] = v + 1
                nj[x[li]] += 1
            inset[p] = 0
            inset[q] = 1
            mask ^= (1 << p) | (1 << q)
            cost = sum((c[li] - m) ** 2 for li in geom["iso_idx"])
            sec = {"max0": -nj[0], "min0": nj[0], "max3": -nj[m], "min3": nj[m]}[direction]
            if cost == 0:
                if best[0] != 0 or sec < best[1]:
                    best = (0, sec, tuple(nj), mask)
    return best


def _dsec(direction, v, m):
    if direction == "max0":
        return -1 if v == 0 else 0
    if direction == "min0":
        return 1 if v == 0 else 0
    if direction == "max3":
        return -1 if v == m else 0
    return 1 if v == m else 0


def task(args):
    direction, m, seed = args
    rng = random.Random(seed)
    g = G
    cost, mask, steps = W.find_ovoid(g, m, rng, max_steps=80000)
    if cost != 0:
        return direction, None
    best = climb(g, m, rng, direction, mask, max_steps=3000, k_cand=14)
    return direction, dict(sec=best[1], nj=list(best[2]), points=[p for p in range(NPTS) if (best[3] >> p) & 1])


def main():
    procs = min(6, max(1, os.cpu_count() or 2))
    tasks = []
    for direction in ("max0", "min0", "max3", "min3"):
        for k in range(3):
            tasks.append((direction, 3, 500_000 + 1000 * len(tasks) + k))
    res = {}
    with mp.Pool(procs, initializer=init_worker) as pool:
        for direction, r in pool.imap_unordered(task, tasks, chunksize=1):
            if r is None:
                continue
            res.setdefault(direction, []).append(r)
    out = {}
    for direction in ("max0", "min0", "max3", "min3"):
        rs = res.get(direction, [])
        if not rs:
            out[direction] = None
            continue
        rs.sort(key=lambda r: r["sec"])
        key = [r["nj"] for r in rs]
        out[direction] = dict(best=rs[0]["nj"], best_points=rs[0]["points"],
                              all_profiles=key, distinct=len({tuple(k) for k in key}))
        print(direction, "->", rs[0]["nj"])
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "extremes.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("written extremes.json")


if __name__ == "__main__":
    main()
