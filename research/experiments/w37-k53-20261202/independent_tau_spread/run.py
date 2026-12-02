"""CP-SAT on W(3,q) blocking sets with SPREAD EQUALITIES (and perp rows).

Model (all variants share):
  x[p] in {0,1}                          p = point
  cover      : sum_{p in L} x[p] >= 1                   for all lines L
  cardinality: sum_p x[p] == K
  cap        : sum_{p in L} x[p] <= K - q^2             for all lines L
  symmetry   : x[p0] = x[p1] = 1   (point-transitive + ordered-collinear-pair
                                    transitive, and no cap of size >= 51 at q=7
                                    / >= 26 at q=5, so a blocking K-set is
                                    never a cap -> the break is sound)

Variants add:
  plain        - nothing (the 400-boolean model)
  aux          - integer load variables lo[L] == sum_{p in L} x[p], 1<=lo<=cap
  spread       - aux + one equality sum_{L in S} lo[L] == K per spread S
  perp         - plain + sum_{v in P(u)} x[v] + q*x[u] >= q   (P(u) = points
                 collinear with u; sound: for u not in C the q lines through u
                 each need a distinct point of C, and they meet only in u)
  spread_perp  - spread + perp

Usage:
  python run.py --q 7 --k 54 --variant spread --limit 600 --workers 2 --out res.json
"""
import argparse
import json
import time
from pathlib import Path

from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent


def load_geom(q):
    g = json.loads((HERE / f"geom_q{q}.json").read_text())
    return g["n"], g["lines"], g["q"]


def load_spreads(q):
    p = HERE / f"spreads_q{q}.json"
    if not p.exists():
        return []
    return json.loads(p.read_text())["spreads"]


def perp_sets(n, lines):
    """P(u) = set of points collinear with u (u itself excluded)."""
    P = [set() for _ in range(n)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    P[a].add(b)
    return [sorted(s) for s in P]


def verify_witness(q, lines, n, wit, K):
    wit = sorted(wit)
    ok_size = len(wit) == K and len(set(wit)) == K
    cover = [0] * len(lines)
    for li, L in enumerate(lines):
        cover[li] = sum(1 for p in L if p in set(wit))
    hist = {}
    for c in cover:
        hist[c] = hist.get(c, 0) + 1
    return {
        "size": len(wit),
        "size_ok": ok_size,
        "all_lines_covered": min(cover) >= 1,
        "min_load": min(cover),
        "load_histogram": {str(k): v for k, v in sorted(hist.items())},
        "T": sum(c * (c - 1) // 2 for c in cover),
        "points": wit,
    }


def build(q, K, variant, seed, spreads):
    n, lines, _ = load_geom(q)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{p}") for p in range(n)]
    cap = K - q * q
    for L in lines:
        m.Add(sum(x[p] for p in L) >= 1)
        m.Add(sum(x[p] for p in L) <= cap)
    m.Add(sum(x) == K)
    # sound symmetry break: p0 = point 0, p1 = its partner on line 0
    m.Add(x[0] == 1)
    m.Add(x[lines[0][1]] == 1)

    n_rows = {"cover": len(lines), "cap": len(lines), "card": 1, "sym": 2,
              "aux": 0, "spread": 0, "perp": 0}
    n_aux = 0

    used_spreads = []
    if variant in ("aux", "spread", "spread_perp"):
        lo = []
        for li, L in enumerate(lines):
            v = m.NewIntVar(1, cap, f"lo{li}")
            m.Add(v == sum(x[p] for p in L))
            lo.append(v)
            n_aux += 1
        n_rows["aux"] = len(lines)
        if variant in ("spread", "spread_perp"):
            for S in spreads:
                m.Add(sum(lo[li] for li in S) == K)
                used_spreads.append(S)
            n_rows["spread"] = len(used_spreads)

    if variant in ("perp", "spread_perp"):
        P = perp_sets(n, lines)
        for u in range(n):
            m.Add(sum(x[v] for v in P[u]) + q * x[u] >= q)
        n_rows["perp"] = n

    return m, x, n, lines, n_rows, len(used_spreads), n_aux


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--variant", default="plain")
    ap.add_argument("--limit", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--hint", default=None, help="JSON list of point indices")
    a = ap.parse_args()

    spreads = load_spreads(a.q)
    t0 = time.time()
    m, x, n, lines, n_rows, used, n_aux = build(a.q, a.k, a.variant, a.seed, spreads)
    if a.hint:
        h = set(json.loads(Path(a.hint).read_text())["points"])
        for p in range(n):
            m.AddHint(x[p], 1 if p in h else 0)
    build_s = time.time() - t0

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = a.limit
    solver.parameters.num_search_workers = a.workers
    solver.parameters.random_seed = a.seed
    solver.parameters.log_search_progress = False
    t1 = time.time()
    st = solver.Solve(m)
    wall = time.time() - t1
    status = solver.StatusName(st)

    out = {
        "q": a.q, "k": a.k, "variant": a.variant, "seed": a.seed,
        "num_workers": a.workers, "time_limit": a.limit,
        "status": status,
        "wall_sec": round(wall, 2),
        "build_sec": round(build_s, 2),
        "conflicts": solver.NumConflicts(),
        "branches": solver.NumBranches(),
        "booleans": n, "aux_int_vars": n_aux,
        "spreads_used": used, "num_spreads_available": len(spreads),
        "rows": n_rows,
    }
    if status in ("OPTIMAL", "FEASIBLE"):
        wit = [p for p in range(n) if solver.Value(x[p]) == 1]
        out["objective"] = None
        out["witness_verified"] = verify_witness(a.q, lines, n, wit, a.k)
    print(json.dumps(out, indent=1))
    if a.out:
        (HERE / a.out).write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
