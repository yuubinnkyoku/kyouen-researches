"""Extension: Grundy for n=13,14 and s(n) thresholds for n=17..24.

Writes output/extension.json.  Deterministic except for time-limited
s-searches (statuses recorded).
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
sys.path.insert(0, os.path.join(HERE, "..", "eisenstein-hexpatch-20261212"))
import engine  # noqa: E402


def popcnt(x):
    return bin(x).count("1")


def grundy_extension(n):
    pts = geom.board_points(n)
    m = len(pts)
    quads = geom.forbidden_quads(n, geom.primary_forbidden)
    blockers = engine.build_blockers(quads, m)
    t0 = time.time()
    safe, exhausted = engine.enumerate_safe(m, blockers, node_budget=12_000_000)
    entry = {"n": n, "points": m, "forbidden": len(quads), "exhausted": exhausted}
    if not exhausted:
        entry["status"] = "budget_exceeded"
        print(f"n={n} budget exceeded", flush=True)
        return entry
    g = engine.grundy_all(safe, m)
    dist = Counter(g.values())
    saturated = [x for x in safe if engine.is_saturated(x, m, blockers)]
    entry.update(
        {
            "status": "complete",
            "safe_positions": len(safe),
            "grundy_empty": g[0],
            "winner": "second" if g[0] == 0 else "first",
            "grundy_distribution": {str(k): dist[k] for k in sorted(dist)},
            "s": min(popcnt(x) for x in saturated),
            "seconds": round(time.time() - t0, 1),
        }
    )
    print(
        "n=%d safe=%d winner=%s g0=%d s=%d (%.1fs)"
        % (n, len(safe), entry["winner"], g[0], entry["s"], entry["seconds"]),
        flush=True,
    )
    return entry


def s_extension(n):
    pts = geom.board_points(n)
    m = len(pts)
    quads = geom.forbidden_quads(n, geom.primary_forbidden)
    blockers = engine.build_blockers(quads, m)
    t0 = time.time()
    for k in range(3, 14):
        mask, exhausted, nodes = engine.find_saturated_of_size(
            m, blockers, k, time_limit=180.0, node_limit=3_000_000
        )
        print(f"n={n} s-search k={k} exhausted={exhausted} found={mask is not None} nodes={nodes}", flush=True)
        if mask is not None:
            return {
                "n": n,
                "points": m,
                "forbidden": len(quads),
                "s": k,
                "s_exact": exhausted,
                "witness_t": [pts[p] for p in range(m) if (mask >> p) & 1],
                "seconds": round(time.time() - t0, 1),
            }
        if not exhausted:
            return {"n": n, "points": m, "forbidden": len(quads), "s": None, "inconclusive_at_k": k}
    return {"n": n, "s": None, "error": "loop exhausted"}


def main():
    results = {"grundy": {}, "s": {}}
    for n in (13, 14):
        results["grundy"][f"n{n}"] = grundy_extension(n)
    for n in range(17, 25):
        results["s"][f"n{n}"] = s_extension(n)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "extension.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
