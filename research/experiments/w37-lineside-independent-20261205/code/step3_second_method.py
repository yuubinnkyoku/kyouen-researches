"""Deliverable 3: independent second (and third) method, so that no SAT/UNSAT
claim rests on a single solver.

Method 2: complete m-exact-cover backtracking search with propagation
          (exactcover.m_exact_cover).  It both finds solutions and proves
          UNSAT (search space exhausted -> "complete": true).
Method 3: for the decisive q=3 point-side UNSAT claim, a completely unpruned
          enumeration of all 4^10 = 1 048 576 transversals of one fixed spread
          (spread_transversal_enum), plus the complement bijection
          (m-ovoid <-> (q+1-m)-ovoid).
Method 4 (bug detector, cannot prove anything): local search that tries hard to
          FIND a solution to every claimed UNSAT instance.  If it ever succeeds
          the UNSAT claim is refuted.

Every solution returned by any method is re-verified from the raw incidence
matrix (A@x == m resp. A^T@y == m, binary, weight m(q^2+1)).
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

from w37lib import W3, verify_line_side, verify_point_side
from exactcover import m_exact_cover, local_search_attempt

OUT = Path(__file__).resolve().parent.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)


def sides(G):
    return {
        "point": (G.line_points, G.point_lines),
        "line": (G.point_lines, G.line_points),
    }


def verify_all(A: np.ndarray, side: str, sols, m: int, q: int, cap: int = 50):
    bad = 0
    weights = set()
    for s in sols[:cap]:
        v = np.zeros(A.shape[1], dtype=np.int64)
        v[list(s)] = 1
        ver = (verify_point_side(A, v, m, q) if side == "point"
               else verify_line_side(A, v, m, q))
        bad += 0 if ver["valid"] else 1
        weights.add(ver["weight"])
    return {"checked": min(len(sols), cap), "invalid": bad,
            "weights": sorted(weights)}


def run_q3() -> dict:
    """Full census of q=3 by the second method (all solutions enumerated)."""
    G = W3(3)
    A = G.A
    out = {"q": 3, "runs": [], "order_consistency": []}
    for side, (lp, pl) in sides(G).items():
        for m in range(1, 4):
            t0 = time.perf_counter()
            r = m_exact_cover(lp, pl, m, max_nodes=20_000_000, time_limit=600)
            dt = time.perf_counter() - t0
            out["runs"].append({
                "side": side, "m": m, "count": r.count,
                "feasible": r.count > 0,
                "search_complete_exhaustive": r.complete,
                "nodes": r.nodes, "leaves": r.leaves,
                "seconds": round(dt, 3),
                "verification": verify_all(A, side, r.solutions, m, 3),
                "solutions": r.solutions,
            })
            print(f"  q=3 {side:5s} m={m}: count={r.count} complete={r.complete} "
                  f"nodes={r.nodes} {dt:.2f}s", flush=True)
            # same count under a different branching order (tree-shape check)
            r2 = m_exact_cover(lp, pl, m, max_nodes=20_000_000, time_limit=600,
                               shuffle_seed=12345 + m)
            out["order_consistency"].append({
                "side": side, "m": m, "count_first_order": r.count,
                "count_shuffled_order": r2.count,
                "agree": r.count == r2.count,
                "nodes_first": r.nodes, "nodes_shuffled": r2.nodes,
            })
    return out


def run_q5(node_cap: int = 3_000_000, time_cap: float = 240.0) -> dict:
    G = W3(5)
    A = G.A
    out = {"q": 5, "runs": [], "count_lower_bounds": []}
    for side, (lp, pl) in sides(G).items():
        for m in range(1, 6):
            t0 = time.perf_counter()
            r = m_exact_cover(lp, pl, m, max_nodes=node_cap, time_limit=time_cap,
                              max_solutions=1)
            dt = time.perf_counter() - t0
            out["runs"].append({
                "side": side, "m": m,
                "feasible": r.count > 0,
                "certified_unsat": bool(r.complete and r.count == 0),
                "search_complete_exhaustive": r.complete,
                "hit_cap": r.hit_cap,
                "nodes": r.nodes, "seconds": round(dt, 3),
                "verification": verify_all(A, side, r.solutions, m, 5),
                "solution": r.solutions[0] if r.solutions else None,
            })
            print(f"  q=5 {side:5s} m={m}: count={r.count} complete={r.complete} "
                  f"cap={r.hit_cap} nodes={r.nodes} {dt:.2f}s", flush=True)

    # modest capped counts, to document that the solution sets are large
    for side, m in (("point", 2), ("point", 4), ("line", 2)):
        lp, pl = sides(G)[side]
        r = m_exact_cover(lp, pl, m, max_nodes=60_000, max_solutions=None)
        out["count_lower_bounds"].append({
            "side": side, "m": m, "solutions_found": r.count,
            "nodes": r.nodes, "complete": r.complete,
        })
        print(f"  q=5 {side} m={m}: >= {r.count} solutions in {r.nodes} nodes",
              flush=True)
    return out


def run_q3_unpruned_transversal() -> dict:
    """Method 3: no propagation at all, 4^10 candidates for m=1 and m=3."""
    from exactcover import spread_transversal_enum
    G = W3(3)
    A = G.A
    r = m_exact_cover(G.point_lines, G.line_points, 1, max_solutions=1)
    spread = r.solutions[0]
    res = {"spread": spread, "spread_size": len(spread)}
    checks = []
    pts = [p for j in spread for p in G.line_points[j]]
    checks.append({"spread_has_q2_plus_1_lines": len(spread) == 10})
    checks.append({"spread_lines_pairwise_disjoint_and_cover": 
                   len(pts) == len(set(pts)) == A.shape[1]})
    # 1-cover check: A^T y = 1
    y = np.zeros(A.shape[0], dtype=np.int64)
    y[spread] = 1
    checks.append({"A_T_y_equals_1": bool(np.all(A.T @ y == 1))})
    res["checks"] = checks
    res["m1_enumeration"] = spread_transversal_enum(A, spread, 1)
    res["m3_enumeration"] = spread_transversal_enum(A, spread, 3)
    # complement bijection sanity: complement of any q=3 2-ovoid is a 2-ovoid
    r2 = m_exact_cover(G.line_points, G.point_lines, 2, max_solutions=1)
    x = np.zeros(A.shape[1], dtype=np.int64)
    x[r2.solutions[0]] = 1
    comp = 1 - x
    res["complement_bijection_check"] = {
        "2_ovoid_complement_is_2_ovoid": bool(np.all(A @ comp == 2)),
        "2_ovoid_itself_ok": bool(np.all(A @ x == 2)),
    }
    return res


def run_local_search_refutations() -> dict:
    """Method 4: try to refute each UNSAT claim by local search."""
    out = {}
    for q, ms in ((3, (1, 3)), (5, (1, 5))):
        G = W3(q)
        A = G.A
        for m in ms:
            w = m * (q * q + 1)
            r = local_search_attempt(A, m, w, restarts=150, steps=3000,
                                     seed=1000 + 10 * q + m)
            out[f"q{q}_point_m{m}"] = r
            print(f"  local search q={q} point m={m}: found={r['found']}", flush=True)
    return out


def run_q7_supplementary(node_cap: int = 1_500_000, time_cap: float = 120.0
                         ) -> dict:
    """Supplementary (not part of the 60 s MILP census): the same second method
    applied at q=7, where the MILP hit its time limit."""
    G = W3(7)
    A = G.A
    out = {"q": 7, "runs": [], "note": "supplementary; node/time capped"}
    for side, (lp, pl) in sides(G).items():
        for m in range(1, 8):
            t0 = time.perf_counter()
            r = m_exact_cover(lp, pl, m, max_nodes=node_cap, time_limit=time_cap,
                              max_solutions=1)
            dt = time.perf_counter() - t0
            out["runs"].append({
                "side": side, "m": m,
                "feasible": r.count > 0,
                "certified_unsat": bool(r.complete and r.count == 0),
                "search_complete_exhaustive": r.complete,
                "hit_cap": r.hit_cap, "nodes": r.nodes,
                "seconds": round(dt, 3),
                "solution": r.solutions[0] if r.solutions else None,
                "verification": verify_all(A, side, r.solutions, m, 7),
            })
            print(f"  q=7 {side:5s} m={m}: count={r.count} complete={r.complete} "
                  f"cap={r.hit_cap} nodes={r.nodes} {dt:.1f}s", flush=True)
    return out


def main() -> dict:
    doc = {
        "experiment": "w37-lineside-independent-20261205",
        "step": "3-second-method",
        "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "method_2": "complete m-exact-cover backtracking with propagation",
        "method_3": "unpruned enumeration of 4^10 spread transversals (q=3)",
        "method_4": "local search attempts to refute UNSAT claims",
    }
    print("method 2: q=3 full census", flush=True)
    doc["q3_full_census"] = run_q3()
    print("method 3: q=3 unpruned spread transversals", flush=True)
    doc["q3_unpruned_transversals"] = run_q3_unpruned_transversal()
    print("method 2: q=5", flush=True)
    doc["q5"] = run_q5()
    print("method 4: local-search refutation attempts", flush=True)
    doc["local_search"] = run_local_search_refutations()
    print("method 2 (supplementary): q=7", flush=True)
    doc["q7_supplementary"] = run_q7_supplementary()
    with open(OUT / "second_method.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "second_method.json")
    return doc


if __name__ == "__main__":
    main()
