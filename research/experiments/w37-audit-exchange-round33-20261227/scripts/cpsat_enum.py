#!/usr/bin/env python3
"""Round32 scratch: enumerate ALL CP-SAT solutions x for fixed y = T.

Read-only imports of the tracked round31 direct model field arithmetic and the
tracked canonical witness T.  Writes only under scratch/a42-classify-round32.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import argparse
import hashlib
import json
import os
import time
from collections import Counter
from pathlib import Path

import ortools
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent
ROOT = SCRATCH.parents[1]
TRACKED31 = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227"
sys.path.insert(0, str(TRACKED31))
import certificate as C  # noqa: E402  read-only tracked field arithmetic

P = 7
F, FN, MU8, VALID = C.F, C.FN, C.MU8, C.VALID


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time-limit", type=float, default=120.0)
    ap.add_argument("--max-solutions", type=int, default=100000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default=str(SCRATCH / "results/cpsat_enumeration.json"))
    ap.add_argument("--extras-out", default=str(SCRATCH / "results/cpsat_extras_raw.json"))
    args = ap.parse_args()

    wl = json.loads((TRACKED31 / "witness_lines.json").read_text())
    an = json.loads((TRACKED31 / "analytic_family.json").read_text())
    T = [tuple(t) for t in wl["T"]]
    Tset = set(T)
    assert len(T) == len(Tset) == 42
    anT = {tuple(t) for t in an["T"]}
    assert Tset == anT and Tset == {t for t in FN if (t[0] + t[1]) % P != 0}
    R = sorted(wl["R"])
    assert sorted(an["family"][0]["R_line_indices"]) == R
    # Solver-independent analytic x sets (one per c in {0,2,5}).
    known = {}
    for rec in an["family"]:
        c = int(rec["c"])
        pairs = frozenset((int(s), tuple(a)) for s in range(1, 7) for a in rec["A_s"][str(s)])
        assert len(pairs) == 42
        assert Counter(s for s, _ in pairs) == Counter({s: 7 for s in range(1, 7)})
        assert all(a in VALID[s] for s, a in pairs)
        known[c] = pairs
    assert len(set(known.values())) == 3
    known_by_pairs = {v: c for c, v in known.items()}

    t0 = time.time()
    model = cp_model.CpModel()
    xs = [(s, a) for s in range(1, 7) for a in VALID[s]]
    assert len(xs) == 246
    x = {v: model.NewBoolVar(f"x_{v[0]}_{v[1][0]}_{v[1][1]}") for v in xs}
    # histogram m_s = 1 for each of the six classes.
    for s in range(1, 7):
        model.Add(sum(x[s, a] for a in VALID[s]) == 7)
    # fixed y = T; y[t]=0 for t not in T.
    nrows = 0
    rhs_hist = Counter()
    eq_lens = Counter()
    for t in FN:
        rhs = 1 if t in Tset else 0
        rhs_hist[rhs] += 1
        for u in MU8:
            terms = []
            for s in range(1, 7):
                a = C.sub(t, C.mul((s, 0), u))
                if a in VALID[s]:
                    terms.append(x[s, a])
            eq_lens[len(terms)] += 1
            model.Add(sum(terms) == rhs)
            nrows += 1
    assert nrows == 384 and rhs_hist == {0: 6, 1: 42}, (nrows, rhs_hist)
    # Structural sanity: each fixed-y=1 equation has 6 terms (one candidate per
    # class), each t not in T has fewer; print distribution.
    print(f"CP-SAT model built: {len(x)} x vars (246 expected), {nrows} t,u rows, "
          f"6 class rows; rhs histogram {dict(rhs_hist)}; eq length histogram {dict(sorted(eq_lens.items()))}",
          flush=True)
    print(f"ortools version {ortools.__version__}; enumerate_all_solutions=True, "
          f"workers={args.workers}, seed={args.seed}, time_limit={args.time_limit}, "
          f"max_solutions={args.max_solutions}", flush=True)

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.solutions = []
            self.start = time.time()
            self.stopped_by_cap = False
            self.extra_seen = []

        def on_solution_callback(self):
            pairs = frozenset(v for v in xs if self.Value(x[v]))
            idx = len(self.solutions)
            # Exact multiset validation on every returned solution.
            ok = False
            err = None
            try:
                v = C.validate_multiset({s: 1 for s in range(1, 7)},
                                        [[s, [a[0], a[1]]] for s, a in sorted(pairs)],
                                        [list(t) for t in T], MU8)
                ok = v["ok"] is True
            except Exception as e:  # pragma: no cover
                err = repr(e)
            c = known_by_pairs.get(pairs)
            rec = {
                "idx": idx,
                "x": [[int(s), [int(a[0]), int(a[1])]] for s, a in sorted(pairs)],
                "validation_ok": ok,
                "validation_error": err,
                "matches_analytic_c": c,
            }
            self.solutions.append(rec)
            if c is None:
                self.extra_seen.append(rec)
                print(f"EXTRA solution idx={idx} at t={time.time()-self.start:.3f}s: {rec['x']}", flush=True)
                # Preserve any extra immediately, even if the run is cut short.
                Path(args.extras_out).write_text(json.dumps({
                    "note": "EXTRA CP-SAT fixed-y=T solutions not matching analytic c=0,2,5",
                    "count_extra_so_far": len(self.extra_seen),
                    "extras": self.extra_seen,
                }, indent=1))
            if len(self.solutions) >= args.max_solutions:
                self.stopped_by_cap = True
                self.StopSearch()
            elif len(self.solutions) % 25 == 0 or idx < 3:
                print(f"solution idx={idx} t={time.time()-self.start:.3f}s matches_c={c} valid={ok}", flush=True)

    cb = CB()
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_search_workers = int(args.workers)
    solver.parameters.random_seed = int(args.seed)
    solver.parameters.max_time_in_seconds = float(args.time_limit)
    status = solver.Solve(model, cb)
    wall = time.time() - t0
    status_name = solver.StatusName(status)
    sols = cb.solutions
    n_known = sum(1 for r in sols if r["matches_analytic_c"] is not None)
    n_extra = sum(1 for r in sols if r["matches_analytic_c"] is None)
    matched_c = Counter(r["matches_analytic_c"] for r in sols if r["matches_analytic_c"] is not None)
    xset_hashes = [hashlib.sha256(json.dumps(r["x"], separators=(",", ":")).encode()).hexdigest() for r in sols]
    distinct = len(set(xset_hashes))
    out = {
        "schema": "a42-fixed-y-T-cpsat-all-solutions-v1",
        "scope": "restricted S0-contained a42 trade, k6 all-one histogram m_s=1, y fixed exactly to canonical T; all binary x solutions satisfying the corrected round31 direct model",
        "ortools_version": ortools.__version__,
        "solver_config": {
            "enumerate_all_solutions": True,
            "num_search_workers": int(args.workers),
            "random_seed": int(args.seed),
            "max_time_in_seconds": float(args.time_limit),
            "max_solutions_cap": int(args.max_solutions),
            "objective": "none",
        },
        "model": {
            "nvars_x": len(xs),
            "n_class_rows": 6,
            "n_t_u_rows": nrows,
            "field": "F49=F7[w]/(w^2-3)",
            "mu8": [list(u) for u in MU8],
            "T_fixed_nonzero_rhs_rows": rhs_hist[1] * len(MU8),
            "T_fixed_zero_rhs_rows": rhs_hist[0] * len(MU8),
            "T_fixed_nonzero_t_count": rhs_hist[1],
            "T_fixed_zero_t_count": rhs_hist[0],
            "eq_length_histogram": {str(k): v for k, v in sorted(eq_lens.items())},
            "x_domain": "246 nonsingular cells (s,a): s in 1..6, a in F49 \\ s*mu8",
            "class_sum": "sum_a x[s,a] = 7 for every s=1..6",
            "rhs": "sum_{s: a=t-su in VALID[s]} x[s,a] = 1[t in T] for every t in F49*, u in mu8",
        },
        "T": [list(t) for t in T],
        "R_line_indices": R,
        "status": status_name,
        "timeout_or_cap_hit": bool(status_name != "OPTIMAL" or cb.stopped_by_cap),
        "stopped_by_solution_cap": cb.stopped_by_cap,
        "solver": {
            "wall_time_from_build_and_solve": wall,
            "solver_wall_time": solver.WallTime(),
            "conflicts": solver.NumConflicts(),
            "branches": solver.NumBranches(),
            "num_solutions": len(sols),
            "distinct_x_sets": distinct,
        },
        "counts": {
            "total_solutions": len(sols),
            "matched_analytic": n_known,
            "matched_by_c": {str(c): matched_c.get(c, 0) for c in (0, 2, 5)},
            "extra_not_matching_analytic": n_extra,
            "all_validations_ok": all(r["validation_ok"] for r in sols),
            "validation_failures": [r["idx"] for r in sols if not r["validation_ok"]],
            "duplicate_x_sets": len(sols) - distinct,
        },
        "known_analytic_x": {str(c): [[int(s), [int(a[0]), int(a[1])]] for s, a in sorted(v)]
                             for c, v in known.items()},
        "solutions": sols,
        "verdict": None,
    }
    if status_name == "OPTIMAL" and not cb.stopped_by_cap:
        out["verdict"] = (
            f"CP-SAT SearchForAllSolutions COMPLETE: status {status_name}, exactly {len(sols)} x solutions "
            f"for fixed y=T; {n_known} match analytic c=0,2,5, {n_extra} extras; "
            f"all validations ok={out['counts']['all_validations_ok']}."
        )
    else:
        out["verdict"] = (
            f"Enumeration NOT proven complete: status {status_name}, stopped_by_cap={cb.stopped_by_cap}, "
            f"{len(sols)} solutions recorded ({n_known} known, {n_extra} extras)."
        )
    Path(args.out).write_text(json.dumps(out, indent=1))
    print("status:", status_name, "solutions:", len(sols), "known:", n_known,
          "by_c:", dict(matched_c), "extras:", n_extra, "distinct:", distinct,
          "all_valid:", out["counts"]["all_validations_ok"], flush=True)
    print("wall seconds:", round(wall, 3), "solver wall:", round(solver.WallTime(), 3),
          "conflicts:", solver.NumConflicts(), "branches:", solver.NumBranches(), flush=True)
    print("VERDICT:", out["verdict"], flush=True)
    print("wrote", args.out, flush=True)


if __name__ == "__main__":
    main()
