"""Two-pencil blocking-set ILP for W(3,5) = GQ(5,5).

Question: does a blocking set of size k = 28 exist *inside a union of two pencils*
perp(x) u perp(y), where perp(x) = {x} u {points collinear with x} (31 points)?

Usage:
    python pencil_ilp.py stage1          # board + pencil facts + pair census
    python pencil_ilp.py run <k>         # representative pairs, k in {27,28,29}
    python pencil_ilp.py random <k> <n>  # n random pairs of each type, k == 28

Writes JSON next to this file.  Read-only w.r.t. the parent board directory.
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

HERE = Path(__file__).resolve().parent
BOARD = (
    HERE.parents[1]
    / "w35-close-k1-tau-20261201"
    / "independent_tau"
    / "board.txt"
)
W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
REP_COLL = (77, 146)  # prescribed collinear pair


# ---------------------------------------------------------------- board ------
def load_board(path: Path = BOARD):
    with open(path, encoding="utf-8") as f:
        head = f.readline().split()
        nv, nl = int(head[0]), int(head[1])
        lines = [tuple(int(t) for t in f.readline().split()) for _ in range(nl)]
    assert nv == 156 and nl == 156
    assert all(len(L) == 6 for L in lines)
    return nv, lines


def build_adj(nv: int, lines):
    adj = [set() for _ in range(nv)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    adj[a].add(b)
    for v in range(nv):
        assert len(adj[v]) == 30, (v, len(adj[v]))
    return adj


def perp(v: int, adj):
    return frozenset({v} | adj[v])


def blocks(S, lines) -> bool:
    S = set(S)
    return all(S & set(L) for L in lines)


def uncovered(S, lines):
    S = set(S)
    return [i for i, L in enumerate(lines) if not (S & set(L))]


def line_hist(S, lines):
    S = set(S)
    h: dict[int, int] = {}
    for L in lines:
        k = len(S & set(L))
        h[k] = h.get(k, 0) + 1
    return dict(sorted(h.items()))


def pair_census(nv, lines, adj):
    """For every unordered pair, does perp(x) u perp(y) meet all 156 lines?"""
    P = [perp(v, adj) for v in range(nv)]
    Lset = [set(L) for L in lines]
    stat = {"collinear": {"pairs": 0, "covering": 0},
            "noncollinear": {"pairs": 0, "covering": 0}}
    covering_pairs = {"collinear": [], "noncollinear": []}
    for x, y in itertools.combinations(range(nv), 2):
        kind = "collinear" if y in adj[x] else "noncollinear"
        stat[kind]["pairs"] += 1
        U = P[x] | P[y]
        if all(U & L for L in Lset):
            stat[kind]["covering"] += 1
            covering_pairs[kind].append([x, y])
    return stat, covering_pairs


# ------------------------------------------------------------------ ILP ------
def solve_pencil(nv, lines, adj, x, y, k, cap3=False, cap=None, time_limit=600.0):
    """Exact feasibility MILP on the two-pencil sub-board.

    Variables: one binary per point of P2 = perp(x) u perp(y).
    Constraints:
      (a) for every line L:  sum_{p in L cap P2} z_p >= 1
      (b) sum_p z_p = k
      (c) `cap`: for every line L: sum_{p in L cap P2} z_p <= cap, if non-vacuous.
          Valid values (spread identity, see fact_cap_bounds.json / spreads.py):
          cap = k - 25.  So cap 3 at k = 28, cap 4 at k = 29, cap 5 at k = 30.
    """
    if cap is None and cap3:
        cap = 3
    P2 = sorted(perp(x, adj) | perp(y, adj))
    idx = {p: i for i, p in enumerate(P2)}
    m = len(P2)
    rows, lb, ub = [], [], []
    empty_lines = []
    vac3 = 0
    for j, L in enumerate(lines):
        cols = [idx[p] for p in L if p in idx]
        if not cols:
            empty_lines.append(j)
            continue
        rows.append(cols); lb.append(1.0); ub.append(np.inf)
        if cap is not None and len(cols) > cap:
            rows.append(cols); lb.append(-np.inf); ub.append(float(cap))
        elif cap is not None:
            vac3 += 1
    # sum z = k
    if k is not None:
        rows.append(list(range(m))); lb.append(float(k)); ub.append(float(k))

    A = np.zeros((len(rows), m))
    for i, cols in enumerate(rows):
        A[i, cols] = 1.0
    # k is None -> minimize |C| (minimum blocking set inside the two-pencil)
    c = np.zeros(m) if k is not None else np.ones(m)
    res = {"pair": [x, y], "kind": "collinear" if y in adj[x] else "noncollinear",
           "k": k, "cap": cap, "cap3": cap == 3, "pencil_size": m,
           "pencil_equals_expected": None,
           "n_lines": len(lines), "n_uncovered_lines_in_pencil": len(empty_lines),
           "uncovered_line_ids": empty_lines[:20], "n_cap_vacuous": vac3}
    if empty_lines:
        res.update(status="trivial_infeasible", message=(
            f"{len(empty_lines)} of 156 lines contain no point of the two-pencil; "
            "no subset of the two-pencil can block them"), seconds=0.0,
            solution=None)
        return res, P2

    t0 = time.time()
    r = milp(c=c,
             constraints=LinearConstraint(A, np.array(lb), np.array(ub)),
             integrality=np.ones(m),
             bounds=Bounds(np.zeros(m), np.ones(m)),
             options={"time_limit": time_limit, "presolve": True, "disp": False})
    dt = time.time() - t0
    res["seconds"] = round(dt, 3)
    res["status"] = {0: "optimal", 1: "time_limit", 2: "infeasible",
                     3: "unbounded", 4: "error"}.get(r.status, f"status_{r.status}")
    res["message"] = str(r.message)
    sol = None
    if r.x is not None:
        sol = sorted(P2[i] for i in range(m) if r.x[i] > 0.5)
        res["solution"] = sol
        res["solution_size"] = len(sol)
        res["solution_blocks_all_lines"] = blocks(sol, lines)
        res["solution_line_histogram"] = {str(a): b for a, b in
                                          line_hist(sol, lines).items()}
        res["solution_max_line"] = max(line_hist(sol, lines))
        res["solution_subset_of_pencil"] = set(sol) <= set(P2)
        res["solution_uncovered"] = uncovered(sol, lines)
    else:
        res["solution"] = None
    return res, P2


def save(obj, name):
    p = HERE / name
    p.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8")
    return p


# ---------------------------------------------------------------- stages -----
def stage1():
    nv, lines = load_board()
    adj = build_adj(nv, lines)
    P = [perp(v, adj) for v in range(nv)]
    x, y = REP_COLL
    out = {"board": str(BOARD), "nv": nv, "nl": len(lines),
           "collinear_pairs_total": sum(len(a) for a in adj) // 2}
    out["perp_size"] = sorted({len(P[v]) for v in range(nv)})
    out["pair_xy"] = [x, y]
    out["xy_collinear"] = y in adj[x]
    out["perp_x_size"] = len(P[x]); out["perp_y_size"] = len(P[y])
    out["perp_intersection"] = len(P[x] & P[y])
    out["pencil_union_size"] = len(P[x] | P[y])
    out["witness29_inside_pencil"] = set(W29) <= (P[x] | P[y])
    out["witness29_outside"] = sorted(set(W29) - (P[x] | P[y]))
    out["witness29_blocks"] = blocks(W29, lines)
    out["witness29_hist"] = {str(a): b for a, b in line_hist(W29, lines).items()}
    # every line meets the pencil?
    Lset = [set(L) for L in lines]
    out["lines_missing_pencil"] = [j for j, L in enumerate(Lset) if not (L & (P[x] | P[y]))]
    # line-intersection profile of the pencil
    prof = {}
    for L in Lset:
        k = len(L & (P[x] | P[y]))
        prof[k] = prof.get(k, 0) + 1
    out["pencil_line_intersection_profile"] = dict(sorted(prof.items()))
    # non-collinear representative: first pair not collinear
    nc = next((a, b) for a, b in itertools.combinations(range(nv), 2)
              if b not in adj[a])
    out["noncollinear_rep"] = list(nc)
    out["nc_perp_intersection"] = len(P[nc[0]] & P[nc[1]])
    out["nc_pencil_union_size"] = len(P[nc[0]] | P[nc[1]])
    stat, cov = pair_census(nv, lines, adj)
    out["pair_census"] = stat
    save(cov, "covering_pair_lists.json")
    # for the non-collinear rep: how many lines does it miss
    out["nc_lines_missing_pencil"] = [j for j, L in enumerate(Lset)
                                      if not (L & (P[nc[0]] | P[nc[1]]))]
    save(out, "stage1_pencil_facts.json")
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("board",)}, indent=1)[:4000])
    return out


def rep_pairs():
    nv, lines = load_board()
    adj = build_adj(nv, lines)
    nc = next((a, b) for a, b in itertools.combinations(range(nv), 2)
              if b not in adj[a])
    return [("collinear", REP_COLL), ("noncollinear", tuple(nc))]


def run_min(time_limit=600.0):
    """Minimum blocking set size inside each representative two-pencil."""
    nv, lines = load_board()
    adj = build_adj(nv, lines)
    allres = []
    for kind, (x, y) in rep_pairs():
        res, P2 = solve_pencil(nv, lines, adj, x, y, None, cap3=False,
                               time_limit=time_limit)
        res["family"] = kind
        res["objective"] = "min |C|"
        save(res, f"case_{kind}_x{x}_y{y}_min.json")
        allres.append(res)
        print(f"[min {kind} ({x},{y})] status={res['status']} "
              f"value={res.get('solution_size')} t={res['seconds']}s")
        if res.get("solution"):
            print("   hist:", res["solution_line_histogram"], "blocks:",
                  res["solution_blocks_all_lines"])
    save(allres, "cases_min.json")
    return allres


def run_cap(k: int, cap: int, time_limit=600.0):
    """Both representative pairs with the scoped cap (valid cap = k - 25)."""
    nv, lines = load_board()
    adj = build_adj(nv, lines)
    allres = []
    for kind, (x, y) in rep_pairs():
        res, P2 = solve_pencil(nv, lines, adj, x, y, k, cap=cap,
                               time_limit=time_limit)
        res["family"] = kind
        res["cap_is_valid_for_k"] = (cap == k - 25)
        tag = f"{kind}_x{x}_y{y}_k{k}_cap{cap}"
        save(res, f"case_{tag}.json")
        allres.append(res)
        print(f"[{tag}] status={res['status']} pencil={res['pencil_size']} "
              f"t={res['seconds']}s msg={res['message'][:50]}")
        if res.get("solution"):
            print("   |C| =", res["solution_size"], "blocks:",
                  res["solution_blocks_all_lines"], "hist:",
                  res["solution_line_histogram"], "max line:",
                  res["solution_max_line"])
    save(allres, f"cases_k{k}_cap{cap}.json")
    return allres


def run_k(k: int, cap3=True, time_limit=600.0):
    nv, lines = load_board()
    adj = build_adj(nv, lines)
    allres = []
    for kind, (x, y) in rep_pairs():
        res, P2 = solve_pencil(nv, lines, adj, x, y, k, cap3=cap3,
                               time_limit=time_limit)
        res["family"] = kind
        tag = f"{kind}_x{x}_y{y}_k{k}_cap3{int(cap3)}"
        save(res, f"case_{tag}.json")
        allres.append(res)
        print(f"[{tag}] status={res['status']} pencil={res['pencil_size']} "
              f"empty={res['n_uncovered_lines_in_pencil']} t={res['seconds']}s "
              f"msg={res['message'][:60]}")
        if res.get("solution"):
            print("   sol:", res["solution"])
            print("   hist:", res["solution_line_histogram"])
    save(allres, f"cases_k{k}_cap3{int(cap3)}.json")
    return allres


def run_random(k: int, n: int, time_limit=600.0, seed=20261202):
    """n random covering pairs of each type (plus n random arbitrary pairs).

    We distinguish pairs whose two-pencil meets all 156 lines ("covering") from
    the rest; the latter are infeasible for trivial reasons.
    """
    nv, lines = load_board()
    adj = build_adj(nv, lines)
    cov = json.loads((HERE / "covering_pair_lists.json").read_text(encoding="utf-8"))
    rng = random.Random(seed)
    out = {"seed": seed, "k": k, "per_type": n, "runs": []}
    for kind in ("collinear", "noncollinear"):
        pool = cov[kind]
        picks = rng.sample(pool, min(n, len(pool)))
        for x, y in picks:
            res, P2 = solve_pencil(nv, lines, adj, x, y, k, time_limit=time_limit)
            res["family"] = kind
            res["sampled"] = "covering_pool"
            out["runs"].append(res)
            print(f"[rand-{kind} ({x},{y})] status={res['status']} "
                  f"pencil={res['pencil_size']} t={res['seconds']}s")
        # a few arbitrary (mostly non-covering) pairs for contrast
        for _ in range(min(n, 4)):
            while True:
                x, y = rng.sample(range(nv), 2)
                if (y in adj[x]) == (kind == "collinear"):
                    break
            res, P2 = solve_pencil(nv, lines, adj, x, y, k, time_limit=time_limit)
            res["family"] = kind
            res["sampled"] = "arbitrary"
            out["runs"].append(res)
            print(f"[arb-{kind} ({x},{y})] status={res['status']} "
                  f"empty={res['n_uncovered_lines_in_pencil']} t={res['seconds']}s")
    save(out, f"random_pairs_k{k}.json")
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "stage1"
    if cmd == "stage1":
        stage1()
    elif cmd == "run":
        run_k(int(sys.argv[2]),
              cap3=(len(sys.argv) < 4 or sys.argv[3] != "nocap3"))
    elif cmd == "random":
        run_random(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "cap":
        run_cap(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "min":
        run_min()
    else:
        raise SystemExit(f"unknown command {cmd}")
