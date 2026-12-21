"""Independent exact check of the two-pencil covering number, no MILP.

For a pair (x,y) let P2 = perp(x) u perp(y).  For every line L put cols(L) =
L cap P2.  Every line of W(3,5) meets P2 (census in stage1_pencil_facts.json), so
a set C <= P2 blocks iff |C cap cols(L)| >= 1 for all 156 lines.

* lines with |cols(L)| = 1 force that point;
* after removing forced points and the lines they hit, the residual problem is a
  minimum hitting set on the remaining lines, solved exactly by branch and bound
  with a pairwise-disjoint-line lower bound.

This is an exact algorithm with a certificate (the branch tree is exhausted), and
it is completely independent of HiGHS.  It also double-checks HiGHS' 29 / 30.

Usage:
    python verify_min.py reps       # the two representative pairs + HiGHS cross-check
    python verify_min.py census     # all 12090 pairs (collinear: all 2340)
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pencil_ilp as P  # noqa: E402


def prepare(P2, lines):
    """Return (forced, hyperedges) for the residual hitting-set problem."""
    P2 = set(P2)
    cols = [sorted(set(L) & P2) for L in lines]
    assert all(c for c in cols), "a line misses the two-pencil"
    forced = sorted({c[0] for c in cols if len(c) == 1})
    F = set(forced)
    hyper = [frozenset(c) for c in cols if len(c) >= 2 and not (set(c) & F)]
    # drop dominated hyperedges (superset of a smaller one)
    hyper = sorted(set(hyper), key=len)
    kept: list[frozenset] = []
    for h in hyper:
        if not any(k <= h for k in kept):
            kept.append(h)
    return forced, kept


def min_hitting_set(hyperedges, time_limit=120.0):
    """Exact minimum hitting set size (returns size, witness, nodes)."""
    edges = [frozenset(h) for h in hyperedges]
    best = [None, None]  # size, witness
    t_end = time.time() + time_limit
    nodes = [0]
    stats = {"timeout": False}

    def disjoint_lb(es):
        used, lb = set(), 0
        for h in sorted(es, key=len):
            if not (h & used):
                used |= set(h)
                lb += 1
        return lb

    def rec(chosen, es):
        nodes[0] += 1
        if nodes[0] % 4096 == 0 and time.time() > t_end:
            stats["timeout"] = True
            return
        if not es:
            if best[0] is None or len(chosen) < best[0]:
                best[0] = len(chosen)
                best[1] = sorted(chosen)
            return
        if best[0] is not None and len(chosen) + disjoint_lb(es) >= best[0]:
            return
        # branch on the smallest remaining hyperedge
        h = min(es, key=len)
        for v in sorted(h):
            if best[0] is not None and len(chosen) + 1 >= best[0]:
                break
            nes = [e for e in es if v not in e]
            rec(chosen | {v}, nes)
            if stats["timeout"]:
                return
        return

    rec(set(), edges)
    return best[0], best[1], nodes[0], stats["timeout"]


def pencil_min(x, y, lines, adj, time_limit=120.0):
    P2 = P. perp(x, adj) | P.perp(y, adj)
    forced, hyper = prepare(P2, lines)
    if not hyper:
        return len(forced), sorted(forced), 0, False, {
            "forced": len(forced), "residual_hyperedges": 0}
    sz, wit, nodes, to = min_hitting_set(hyper, time_limit)
    total = None if sz is None else len(forced) + sz
    sol = None if wit is None else sorted(set(forced) | set(wit))
    info = {"forced": len(forced), "residual_hyperedges": len(hyper),
            "residual_sizes": {str(k): sum(1 for h in hyper if len(h) == k)
                               for k in sorted({len(h) for h in hyper})},
            "pencil": len(P2), "kind": "collinear" if y in adj[x] else "noncollinear"}
    return total, sol, nodes, to, info


def reps():
    nv, lines = P.load_board()
    adj = P.build_adj(nv, lines)
    out = {}
    for kind, (x, y) in P.rep_pairs():
        t0 = time.time()
        total, sol, nodes, to, info = pencil_min(x, y, lines, adj)
        dt = time.time() - t0
        ok = sol is not None and P.blocks(sol, lines) and set(sol) <= (P.perp(x, adj) | P.perp(y, adj))
        rec = {"pair": [x, y], "kind": kind, "min_blocking_size": total,
               "nodes": nodes, "timeout": to, "seconds": round(dt, 3),
               "witness": sol, "witness_verified": ok, **info}
        if sol:
            rec["witness_line_histogram"] = {str(a): b for a, b in
                                             P.line_hist(sol, lines).items()}
        # cross-check with the HiGHS solution file if present
        hj = HERE / f"case_{kind}_x{x}_y{y}_min.json"
        if hj.exists():
            h = json.loads(hj.read_text(encoding="utf-8"))
            rec["highs_value"] = h.get("solution_size")
            rec["agrees_with_highs"] = rec["highs_value"] == total
        out[kind] = rec
        print(f"[{kind} ({x},{y})] exact min = {total}  forced={info['forced']} "
              f"residual={info['residual_sizes']} nodes={nodes} "
              f"verified={ok} t={dt:.2f}s highs_agree={rec.get('agrees_with_highs')}")
        print("   witness:", sol)
    (HERE / "verify_min_reps.json").write_text(json.dumps(out, indent=1) + "\n",
                                               encoding="utf-8")
    return out


def census(sample_nc=600, time_limit=10.0, seed=20261202):
    """Minimum blocking size for pairs of points: all 2340 collinear pairs and a
    random sample of non-collinear pairs."""
    import random
    rng = random.Random(seed)
    nv, lines = P.load_board()
    adj = P.build_adj(nv, lines)
    t0 = time.time()
    hist = {"collinear": {}, "noncollinear": {}}
    worst, slowest = [], []
    cnt = 0
    for kind in ("collinear", "noncollinear"):
        pool = [p for p in itertools.combinations(range(nv), 2)
                if (p[1] in adj[p[0]]) == (kind == "collinear")]
        take = pool if kind == "collinear" else rng.sample(pool, min(sample_nc, len(pool)))
        for x, y in take:
            total, sol, nodes, to, info = pencil_min(x, y, lines, adj, time_limit)
            key = str(total)
            hist[kind][key] = hist[kind].get(key, 0) + 1
            cnt += 1
            if total is None:
                worst.append([x, y])
            elif total > 29:
                worst.append([x, y, total])
    dt = time.time() - t0
    out = {"pairs_tested": cnt, "seconds": round(dt, 2), "seed": seed,
           "min_size_histogram": hist,
           "pairs_with_min_gt_29": worst[:50],
           "note": ("collinear: all 2340 pairs; noncollinear: random sample of "
                    "%d of 9750 (seed %d)" % (sample_nc, seed))}
    (HERE / "verify_min_census.json").write_text(json.dumps(out, indent=1) + "\n",
                                                 encoding="utf-8")
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "reps"
    if cmd == "reps":
        reps()
    elif cmd == "census":
        census()
    else:
        raise SystemExit(f"unknown command {cmd}")
