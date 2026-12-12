"""Driver: parabola zero-sum board for n = 3..12 (full Grundy where feasible)
and n = 14, 16 (forbidden census + B&B capacity + min-maximal search).

Safe-set engine is imported from the sibling hexagonal-patch experiment
(../eisenstein-hexpatch-20261212/engine.py) — it is generic over
(m, blockers).  Writes output/results.json (sort_keys).
"""

import importlib.util
import json
import os
import sys
import time
from collections import Counter

import geom

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SIBLING_ENGINE = os.path.join(HERE, "..", "eisenstein-hexpatch-20261212", "engine.py")


def _load_engine():
    spec = importlib.util.spec_from_file_location("hex_engine", SIBLING_ENGINE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["hex_engine"] = mod
    spec.loader.exec_module(mod)
    return mod


engine = _load_engine()


def popcnt(x):
    return bin(x).count("1")


def full_analysis(n):
    pts = geom.board_points(n)
    m = len(pts)
    quads = geom.forbidden_quads(n, geom.primary_forbidden)
    if n <= 10:
        quads_ind = geom.forbidden_quads(n, geom.independent_forbidden)
        assert quads == quads_ind, (n, len(quads), len(quads_ind))
    blockers = engine.build_blockers(quads, m)
    safe, exhausted = engine.enumerate_safe(m, blockers, node_budget=6_000_000)
    entry = {"n": n, "points": m, "forbidden": len(quads), "safe_exhausted": exhausted}
    if not exhausted:
        entry["status"] = "enumeration_budget_exceeded"
        print(f"n={n} enumeration budget exceeded ({len(safe)} safe so far)", flush=True)
        return entry
    g = engine.grundy_all(safe, m)
    dist = Counter(g.values())
    saturated = [x for x in safe if engine.is_saturated(x, m, blockers)]
    K = max(popcnt(x) for x in safe)
    s = min(popcnt(x) for x in saturated)
    entry.update(
        {
            "status": "complete",
            "safe_positions": len(safe),
            "grundy_empty": g[0],
            "winner": "second" if g[0] == 0 else "first",
            "grundy_distribution": {str(k): dist[k] for k in sorted(dist)},
            "max_grundy": max(dist),
            "K": K,
            "K_count": sum(1 for x in safe if popcnt(x) == K),
            "s": s,
            "s_count": sum(1 for x in saturated if popcnt(x) == s),
            "saturated_sizes": sorted({popcnt(x) for x in saturated}),
        }
    )
    print(
        "n=%2d pts=%2d forb=%5d safe=%d winner=%s g0=%d K=%d s=%d"
        % (n, m, len(quads), len(safe), entry["winner"], g[0], K, s),
        flush=True,
    )
    return entry


def cap_analysis(n):
    pts = geom.board_points(n)
    m = len(pts)
    t0 = time.time()
    quads = geom.forbidden_quads(n, geom.primary_forbidden)
    blockers = engine.build_blockers(quads, m)
    degrees = [len(b) for b in blockers]
    bnb = engine.max_safe_bnb(m, blockers, degrees, time_limit=600.0, node_limit=3_000_000)
    wmask = bnb["witness"]
    for q in quads:
        assert wmask & sum(1 << p for p in q) != sum(1 << p for p in q)
    entry = {
        "n": n,
        "points": m,
        "forbidden": len(quads),
        "K_bnb": {
            "size": bnb["size"],
            "exhausted": bnb["exhausted"],
            "nodes": bnb["nodes"],
            "witness_t": [pts[p] for p in range(m) if (wmask >> p) & 1],
        },
        "seconds_census_and_bnb": round(time.time() - t0, 1),
    }
    # minimum maximal: increasing search
    searches = []
    s_val = None
    for k in range(3, 20):
        mask, exhausted, nodes = engine.find_saturated_of_size(
            m, blockers, k, time_limit=180.0, node_limit=2_000_000
        )
        searches.append({"k": k, "exhausted": exhausted, "nodes": nodes, "found": mask is not None})
        if mask is not None:
            s_val = k
            entry["s_witness_t"] = [pts[p] for p in range(m) if (mask >> p) & 1]
            assert engine.is_saturated(mask, m, blockers)
            break
        if not exhausted:
            break
    entry["s"] = s_val
    entry["s_searches"] = searches
    print(
        "n=%2d forb=%5d K=%s exhausted=%s s=%s (%.1fs)"
        % (n, len(quads), bnb["size"], bnb["exhausted"], s_val, time.time() - t0),
        flush=True,
    )
    return entry


def main():
    results = {"boards": {}}
    for n in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        results["boards"][f"n{n}"] = full_analysis(n)
    for n in (14, 16):
        results["boards"][f"n{n}"] = cap_analysis(n)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "results.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
