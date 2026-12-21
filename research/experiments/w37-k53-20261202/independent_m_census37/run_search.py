"""Parallel search for m-ovoids of W(3,7) (point-swap tabu, 6 workers)."""
from __future__ import annotations

import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import mlib

HERE = Path(__file__).resolve().parent


def load_known():
    parts = []
    name = None
    for raw in mlib.PARTITION_PATH.read_text().splitlines():
        raw = raw.strip()
        if raw.startswith("#"):
            name = raw.strip("# ").split()[0]
        elif raw:
            parts.append((name, sorted(int(x) for x in raw.split())))
    return parts


def worker(args):
    m, seed, budget = args
    t0 = time.time()
    import psearch
    points = mlib.build_points()
    lines = mlib.load_board_lines()
    pl = mlib.point_lines(mlib.NPOINTS, lines)
    seeds = []
    if m == 4:
        parts = load_known()
        masks = [sum(1 << p for p in S) for _, S in parts]
        for i in range(4):
            for j in range(i + 1, 4):
                seeds.append(masks[i] | masks[j])
    out = []
    deadline = t0 + budget
    # split the budget into a few independent runs with different seeds
    while time.time() < deadline:
        chunk = min(deadline - time.time(), max(20.0, budget / 3))
        found = psearch.point_search(
            m, lines, pl, points, time.time() + chunk, seed=seed + len(out),
            seeds=seeds, n_max=400)
        for S in found:
            out.append(S)
        if not found and time.time() > deadline - 1:
            break
    return m, seed, out, time.time() - t0


def main():
    budget2 = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    budget4 = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
    jobs = []
    for i in range(3):
        jobs.append((2, 1000 + 17 * i, budget2))
    for i in range(3):
        jobs.append((4, 5000 + 17 * i, budget4))
    t0 = time.time()
    res = {}
    with ProcessPoolExecutor(max_workers=6) as ex:
        for m, seed, out, dt in ex.map(worker, jobs):
            res.setdefault(m, [])
            res[m].extend(out)
            print("worker m=%d seed=%d n=%d t=%.0fs" % (m, seed, len(out), dt), flush=True)
    out = {}
    for m in (2, 4):
        sets = sorted(set(res.get(m, [])))
        out[str(m)] = [int(s) for s in sets]
        print("m=%d total distinct=%d" % (m, len(sets)), flush=True)
    (HERE / "search_raw.json").write_text(json.dumps(out))
    print("wall %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
