"""CP-SAT for m-ovoids of W(3,q), with the 'outside concurrency' sharpening.

PLAIN formulation (m-ovoid of W(3,q)):
    x in {0,1}^V,   sum_{u in L} x_u = m  for all lines L.

SHARPENED formulation (m-ovoid, outside-concurrency / fixed-point form).
If S is an m-ovoid and p0 in S then S' = S \\ {p0} satisfies
    |S' cap L| = m-1 for the q+1 lines L through p0,
    |S' cap L| = m   for the other q^3+q^2+q+1-(q+1) lines,
and conversely S' u {p0} is an m-ovoid.  Sp(4,q) is transitive on points, so
WLOG p0 = point 0: the sharpened program has x_{p0} = 0, q+1 line sums m-1 and
all other line sums m.  This is *equivalent* to the existence question.

Extra constraints (all implied, added only to help propagation):
  (P) perp sums.  perp(v) = {u : B(u,v)=0} has q^2+q+1 points = {v} + the
      q+1 lines through v.  For an m-ovoid, |S cap perp(v)| = m(q+1)-q if
      v in S and m(q+1) if v not in S, i.e. as a linear identity in x:
          sum_{u in perp(v)} 1_S(u) = m(q+1) - q*1_S(v).
      Translating to S' (x_{p0}=0, 1_S(p0)=1):
          sum_{u in perp(v), u != p0} x_u = m(q+1) - q*x_v - [p0 in perp(v)].
  (C) concurrency sums.  For v in perp(p0)\\{p0}, the q lines through v other
      than the line v-p0 give  sum_{u in N_v} x_u = q(m-1) - q*x_v, where
      N_v = (union of those q lines) \\ {v}.
  (T) total:  sum x = m(q^2+1) - 1.
"""
import argparse
import json
import time
from pathlib import Path

from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent


def load_board(q):
    d = json.loads((HERE / f"board_q{q}.json").read_text())
    return [tuple(p) for p in d["points"]], [tuple(L) for L in d["lines"]]


def perp_sets(q, pts):
    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q
    return [[u for u in range(len(pts)) if B(pts[v], pts[u]) == 0] for v in range(len(pts))]


def solve(q, m, mode, workers, tl, extra, seed, log):
    pts, lines = load_board(q)
    n = len(pts)
    nl = len(lines)
    t0 = time.time()
    p0 = 0 if mode == "sharp" else None
    model = cp_model.CpModel()

    live = [u for u in range(n) if u != p0] if p0 is not None else list(range(n))
    x = {}
    for u in live:
        x[u] = model.NewBoolVar(f"x{u}")

    def s(u):
        return x[u]

    def lsum(L):
        return sum(s(u) for u in L if u in x)

    # ---- line constraints
    through = []  # lines through p0
    for li, L in enumerate(lines):
        if p0 is not None and p0 in L:
            through.append(li)
            model.Add(lsum(L) == m - 1)
        else:
            model.Add(lsum(L) == m)
    if p0 is not None:
        assert len(through) == q + 1, len(through)

    # ---- total (implied by summing line constraints; harmless)
    model.Add(sum(s(u) for u in live) == m * (q * q + 1) - (1 if p0 is not None else 0))

    # ---- extra implied constraints
    perp_set = perp_sets(q, pts)

    if extra:
        for v in live:
            rhs = m * (q + 1) - q * s(v)
            terms = [s(u) for u in perp_set[v] if u in x]
            if p0 is not None and p0 in perp_set[v]:
                model.Add(sum(terms) == rhs - 1)
            else:
                model.Add(sum(terms) == rhs)
        if p0 is not None:
            # v = p0 itself: |S cap perp(p0)| = m(q+1)-q, and S' drops p0
            terms = [s(u) for u in perp_set[p0] if u in x]
            model.Add(sum(terms) == m * (q + 1) - q - 1)
            # (C) concurrency sums for v in perp(p0)\{p0}
            for v in perp_set[p0]:
                if v == p0:
                    continue
                rows = [L for L in lines if v in L and p0 not in L]
                assert len(rows) == q, (v, len(rows))
                N = set()
                for L in rows:
                    N |= set(L)
                N.discard(v)
                model.Add(sum(s(u) for u in N if u in x) == q * (m - s(v)))

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tl
    solver.parameters.num_search_workers = workers
    solver.parameters.log_search_progress = False
    solver.parameters.random_seed = seed
    if log:
        solver.parameters.log_search_progress = True
        solver.parameters.log_to_stdout = True
    print(f"[q={q} m={m} mode={mode} extra={extra} workers={workers} tl={tl}] "
          f"vars={len(live)} lines={nl} through_p0={len(through)} "
          f"build {time.time()-t0:.1f}s", flush=True)
    st = solver.Solve(model)
    name = solver.StatusName(st)
    wall = solver.WallTime()
    res = {
        "q": q, "m": m, "mode": mode, "extra": extra, "status": name,
        "wall_s": wall, "branches": solver.NumBranches(),
        "conflicts": solver.NumConflicts(),
        "vars": len(live), "lines": nl, "workers": workers, "time_limit": tl,
        "seed": seed, "booleans": solver.NumBooleans(),
    }
    for attr in ("deterministic_time", "num_restarts", "num_fixed_booleans"):
        try:
            v = getattr(solver, attr)
            res[attr] = v() if callable(v) else v
        except Exception:
            pass
    if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        S = sorted([u for u in live if solver.Value(x[u]) == 1])
        if p0 is not None:
            Sfull = sorted(S + [p0])
        else:
            Sfull = S
        res["size"] = len(Sfull)
        res["solution_points"] = Sfull
        order = [u for u in range(n)]
        # incidence report
        sums = {}
        for L in lines:
            k = sum(1 for u in L if u in set(Sfull))
            sums[k] = sums.get(k, 0) + 1
        res["line_sum_histogram"] = {str(k): v for k, v in sorted(sums.items())}
        res["valid_m_ovoid"] = (set(sums.keys()) == {m})
    print(json.dumps({k: v for k, v in res.items() if k != "solution_points"}),
          flush=True)
    tag = f"{mode}_q{q}_m{m}_extra{int(extra)}_s{seed}"
    (HERE / f"run_{tag}.json").write_text(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--mode", choices=["sharp", "plain"], default="sharp")
    ap.add_argument("--workers", type=int, default=0)
    ap.add_argument("--time", type=float, default=1800.0)
    ap.add_argument("--extra", type=int, default=1)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--log", action="store_true")
    a = ap.parse_args()
    solve(a.q, a.m, a.mode, a.workers, a.time, bool(a.extra), a.seed, a.log)
