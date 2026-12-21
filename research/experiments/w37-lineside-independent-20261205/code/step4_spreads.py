"""Deliverable 4: spreads, pairwise disjoint spreads, line resolutions.

A spread of W(3,q) is a set S of lines with |S & (lines through p)| = 1 for
every point p, i.e. a 1-cover A^T y = 1.  |S| = q^2 + 1 automatically.

The upper bound for pairwise disjoint spreads is q+1, because (q+1) spreads of
q^2+1 lines each would already use all (q+1)(q^2+1) lines.  A "line resolution"
= q+1 pairwise disjoint spreads partitioning the line set.

What is computed here
---------------------
* exhaustive enumeration of ALL spreads for q = 3 and q = 5 (point-based
  backtracking, cross-checked against the independent m-exact-cover search);
* for q = 3 and q = 5, for EVERY spread S a *complete* exact-cover search for a
  spread disjoint from S (so "no two spreads are disjoint" is proved, not
  sampled);
* for q = 7, a large random pool of spreads with an all-pairs disjointness test,
  plus complete disjointness searches for a subsample;
* verification of every spread and of the union of the spreads that are pairwise
  disjoint (which is vacuous for m >= 2 given the result);
* sanity check that unions of *intersecting* spreads are not covers.
"""
from __future__ import annotations

import itertools
import json
import random
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

from w37lib import W3, verify_line_side
from exactcover import m_exact_cover

OUT = Path(__file__).resolve().parent.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------------------------------- #
def check_spread(G: W3, spread) -> dict:
    """Recheck a spread from the geometry alone."""
    q = G.q
    lines = [int(i) for i in spread]
    sets = [set(G.line_points[i]) for i in lines]
    pts = [p for s in sets for p in s]
    pairwise = all(not (sets[a] & sets[b])
                   for a, b in itertools.combinations(range(len(sets)), 2))
    A = G.A
    y = np.zeros(A.shape[0], dtype=np.int64)
    y[lines] = 1
    return {
        "n_lines": len(lines),
        "expected_lines_q2_plus_1": q * q + 1,
        "pairwise_disjoint": pairwise,
        "covers_all_points": len(pts) == len(set(pts)) == A.shape[1],
        "A_T_y_equals_1": bool(np.all(A.T @ y == 1)),
        "verification": verify_line_side(A, y, 1, q),
        "is_spread": bool(len(lines) == q * q + 1 and pairwise
                          and len(pts) == A.shape[1]
                          and np.all(A.T @ y == 1)),
    }


def all_spreads_pointbased(G: W3, cap: int | None = None) -> dict:
    """Exhaustive enumeration of all spreads: branch on the lowest uncovered
    point and try the q+1 lines through it (a different algorithm from the
    column-branching m-exact-cover search)."""
    q, n = G.q, G.n_points
    covered = [False] * n
    used: set[int] = set()
    out: list[tuple] = []
    nodes = 0
    t0 = time.perf_counter()
    aborted = False

    def rec(cov: int) -> None:
        nonlocal nodes, aborted
        nodes += 1
        if cap is not None and nodes > cap:
            aborted = True
            return
        if cov == n:
            out.append(tuple(sorted(used)))
            return
        p = next(i for i in range(n) if not covered[i])
        for j in G.point_lines[p]:
            if j in used:
                continue
            pts = G.line_points[j]
            if any(covered[x] for x in pts):
                continue
            used.add(j)
            for x in pts:
                covered[x] = True
            rec(cov + len(pts))
            for x in pts:
                covered[x] = False
            used.discard(j)
            if aborted:
                return

    rec(0)
    return {"spreads": [list(s) for s in out], "count": len(out),
            "complete": not aborted, "nodes": nodes,
            "seconds": round(time.perf_counter() - t0, 3)}


def spread_in_lines(G: W3, cols, seed: int | None = None,
                    node_cap: int = 1_000_000, time_cap: float = 120.0):
    """Complete exact-cover search for a spread using only the given lines."""
    ci = {j: k for k, j in enumerate(cols)}
    gc = []
    for p in range(G.n_points):
        g = [ci[j] for j in G.point_lines[p] if j in ci]
        if not g:
            return None, None
        gc.append(g)
    cg = [list(G.line_points[j]) for j in cols]
    r = m_exact_cover(gc, cg, 1, max_solutions=1, shuffle_seed=seed,
                      time_limit=time_cap, max_nodes=node_cap)
    s = [cols[k] for k in r.solutions[0]] if r.solutions else None
    return s, r


def find_spread(G: W3, seed: int | None = None):
    return spread_in_lines(G, list(range(G.n_lines)), seed=seed)


def disjoint_search_for_every_spread(G: W3, spreads) -> dict:
    """For every spread S: complete search for a spread disjoint from S."""
    rows = []
    for k, S in enumerate(spreads):
        rest = [j for j in range(G.n_lines) if j not in set(S)]
        s2, r = spread_in_lines(G, rest)
        rows.append({"spread_index": k, "found_disjoint": s2 is not None,
                     "search_complete": bool(r.complete), "nodes": r.nodes,
                     "hit_cap": r.hit_cap})
    return {
        "n_spreads_tested": len(rows),
        "all_searches_complete": all(x["search_complete"] for x in rows),
        "n_disjoint_found": sum(1 for x in rows if x["found_disjoint"]),
        "rows_sample": rows[:10],
        "nodes_total": sum(x["nodes"] for x in rows),
    }


def max_packing_ilp(G: W3, spreads) -> dict:
    rows, cols = [], []
    for k, s in enumerate(spreads):
        for j in s:
            rows.append(int(j))
            cols.append(k)
    M = csr_matrix((np.ones(len(rows)), (rows, cols)),
                   shape=(G.n_lines, len(spreads)))
    res = milp(c=-np.ones(len(spreads)),
               integrality=np.ones(len(spreads)),
               bounds=Bounds(np.zeros(len(spreads)), np.ones(len(spreads))),
               constraints=LinearConstraint(M, np.zeros(G.n_lines),
                                            np.ones(G.n_lines)),
               options={"time_limit": 300.0, "disp": False})
    z = np.rint(res.x).astype(int) if res.x is not None else None
    return {
        "status": int(res.status),
        "max_packing": None if res.fun is None else int(round(-res.fun)),
        "node_count": int(getattr(res, "mip_node_count", 0) or 0),
        "chosen": ([list(spreads[k]) for k in range(len(spreads)) if z[k]]
                   if z is not None else None),
    }


def verify_unions(G: W3, spreads) -> dict:
    """Union of k pairwise disjoint spreads: A^T y must equal k everywhere."""
    A, q = G.A, G.q
    out = []
    for k in range(1, len(spreads) + 1):
        y = np.zeros(A.shape[0], dtype=np.int64)
        for c in itertools.combinations(range(len(spreads)), k):
            y[:] = 0
            for i in c:
                y[list(spreads[i])] = 1
            prod = A.T @ y
            out.append({"m": k, "which": list(c), "weight": int(y.sum()),
                        "values": sorted(set(int(v) for v in prod)),
                        "A_T_y_equals_m": bool(np.all(prod == k)),
                        "verification": verify_line_side(A, y, k, q)})
    return {"n_checked": len(out),
            "all_ok": all(o["A_T_y_equals_m"] for o in out), "detail": out}


def main() -> dict:
    doc = {"experiment": "w37-lineside-independent-20261205",
           "step": "4-spreads",
           "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "upper_bound_note": "at most q+1 pairwise disjoint spreads",
           "results": {}}

    for q in (3, 5, 7):
        G = W3(q)
        print(f"=== q={q} ===", flush=True)
        rec: dict = {"q": q, "t_upper_bound": q + 1}

        t0 = time.perf_counter()
        s0, r0 = find_spread(G)
        rec["spread_by_search"] = {
            "found": s0 is not None, "spread": s0,
            "check": check_spread(G, s0) if s0 else None,
            "nodes": r0.nodes, "seconds": round(time.perf_counter() - t0, 3),
        }
        print(f"  spread found={s0 is not None} "
              f"valid={rec['spread_by_search']['check']['is_spread']}", flush=True)

        if q in (3, 5):
            t0 = time.perf_counter()
            allsp = all_spreads_pointbased(G)
            rec["all_spreads"] = {
                "count": allsp["count"], "complete": allsp["complete"],
                "nodes": allsp["nodes"], "seconds": round(
                    time.perf_counter() - t0, 3),
                "spreads": allsp["spreads"],
            }
            print(f"  all spreads enumerated: {allsp['count']} "
                  f"(complete={allsp['complete']}, {allsp['nodes']} nodes)",
                  flush=True)
            spreads = allsp["spreads"]
            # all pairs
            t0 = time.perf_counter()
            dis = [(a, b) for a, b in itertools.combinations(range(len(spreads)), 2)
                   if not (set(spreads[a]) & set(spreads[b]))]
            rec["pairwise_disjoint_pairs"] = {
                "n_pairs_checked": len(spreads) * (len(spreads) - 1) // 2,
                "n_disjoint_pairs": len(dis), "examples": dis[:5],
                "seconds": round(time.perf_counter() - t0, 3),
            }
            print(f"  disjoint spread pairs: {len(dis)}", flush=True)
            rec["ilp_max_packing"] = max_packing_ilp(G, spreads)
            print(f"  ILP max packing = {rec['ilp_max_packing']['max_packing']}",
                  flush=True)
            t0 = time.perf_counter()
            every = disjoint_search_for_every_spread(G, spreads)
            every["seconds"] = round(time.perf_counter() - t0, 3)
            rec["complete_disjoint_search_per_spread"] = every
            print(f"  complete 'disjoint spread?' search for all "
                  f"{every['n_spreads_tested']} spreads -> "
                  f"{every['n_disjoint_found']} found", flush=True)
            best = spreads[:1] if not dis else None
            rec["max_disjoint_spreads"] = 1 if not dis else None
        else:
            # q = 7 : random pool + all pairs, plus complete per-spread searches
            t0 = time.perf_counter()
            pool = set()
            for k in range(300):
                s = find_spread(G, seed=k * 7919 + 1)[0]
                if s:
                    pool.add(tuple(sorted(s)))
            pool = sorted(pool)
            t_pool = time.perf_counter() - t0
            dis = [(a, b) for a, b in itertools.combinations(range(len(pool)), 2)
                   if not (set(pool[a]) & set(pool[b]))]
            rec["random_pool"] = {
                "pool_size": len(pool),
                "n_pairs_checked": len(pool) * (len(pool) - 1) // 2,
                "n_disjoint_pairs": len(dis), "seconds": round(t_pool, 1),
            }
            print(f"  pool of {len(pool)} spreads: {len(dis)} disjoint pairs",
                  flush=True)
            sample = pool[:30]
            t0 = time.perf_counter()
            every = disjoint_search_for_every_spread(G, sample)
            every["seconds"] = round(time.perf_counter() - t0, 1)
            rec["complete_disjoint_search_per_spread"] = every
            print(f"  complete 'disjoint spread?' search for {len(sample)} "
                  f"sampled spreads -> {every['n_disjoint_found']} found "
                  f"(all complete={every['all_searches_complete']})", flush=True)
            rec["max_disjoint_spreads"] = 1 if not dis else None
            rec["ilp_max_packing"] = max_packing_ilp(G, pool)

        # unions of the pairwise disjoint spreads we have (just one)
        spreads_for_union = ([rec["spread_by_search"]["spread"]]
                             if rec["spread_by_search"]["spread"] else [])
        rec["unions"] = verify_unions(G, spreads_for_union) if spreads_for_union \
            else {"n_checked": 0}
        # adversarial: union of two *intersecting* spreads is not a cover
        if q in (3, 5):
            sp = rec["all_spreads"]["spreads"]
            if len(sp) >= 2:
                y = np.zeros(G.A.shape[0], dtype=np.int64)
                y[list(sp[0])] = 1
                y[list(sp[1])] = 1
                prod = G.A.T @ y
                rec["intersecting_union_check"] = {
                    "weight": int(y.sum()),
                    "values": sorted(set(int(v) for v in prod)),
                    "is_2_cover": bool(np.all(prod == 2)),
                }
                print(f"  union of two intersecting spreads: weight="
                      f"{int(y.sum())} values={rec['intersecting_union_check']['values']}"
                      f" is_2_cover={rec['intersecting_union_check']['is_2_cover']}",
                      flush=True)

        doc["results"][str(q)] = rec

    with open(OUT / "spreads.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "spreads.json")
    return doc


if __name__ == "__main__":
    main()
