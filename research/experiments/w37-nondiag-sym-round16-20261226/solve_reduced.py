"""Reduced point-orbit model (one load equation per point orbit) for outer involutions
(and any probe); CP-SAT solver, optional fixed-variable substitution / branching.
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter, defaultdict

import numpy as np
from ortools.sat.python import cp_model

from common import HERE, P, SL, orbit_sizes, partition_id, perm_and_orbits, write_json
from solve_all import Y0_PATH, validate_witness


def point_orbits(pmap):
    n = len(pmap)
    seen = [False] * n
    orbs = []
    for i in range(n):
        if not seen[i]:
            o = []
            x = i
            while not seen[x]:
                seen[x] = True
                o.append(x)
                x = pmap[x]
            orbs.append(sorted(o))
    return orbs


def build_reduced(geo, rec):
    M = np.array(rec["matrix"], dtype=int) % P
    perm, pmap, lorbs = perm_and_orbits(geo, M)
    assert lorbs == [list(o) for o in rec["orbits"]]
    porbs = point_orbits(pmap)
    m = len(lorbs)
    # One equation per point orbit, evaluated at its representative p only:
    # load(p) = sum_o (# lines of line orbit o through p) * x_o == 2.
    # (The partner equations are identical because g preserves incidence and loads.)
    A = np.zeros((len(porbs), m), dtype=int)
    for ri, po in enumerate(porbs):
        rep = po[0]
        for oi, o in enumerate(lorbs):
            A[ri, oi] = sum(1 for l in o if rep in geo.lines[l])
        assert int(A[ri].sum()) == 8, (ri, rep, A[ri].sum())
    return A, porbs, lorbs, perm, pmap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", default="outer_probe.json")
    ap.add_argument("--names", default="")
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--tag", default="cpsat_reduced_outer")
    args = ap.parse_args()
    probe = json.loads((HERE / args.probe).read_text())
    geo = SL.Geo()
    Y0 = json.loads(Y0_PATH.read_text())["solution"]
    names = [s for s in args.names.split(",") if s] or list(probe["reps"].keys())
    out = dict(tag=args.tag, solver="OR-Tools CP-SAT 9.15.6755 reduced point-orbit model",
               time_limit_s=args.time, workers=args.workers, seed=args.seed, runs={})
    for name in names:
        rec = probe["reps"][name]
        A, porbs, lorbs, perm, pmap = build_reduced(geo, rec)
        m = len(lorbs)
        r = len(porbs)
        # model statistics on representative rows
        stats = Counter()
        coeffs = Counter()
        for ri in range(r):
            nz = [(oi, int(A[ri, oi])) for oi in range(m) if A[ri, oi]]
            stats[(len(nz), tuple(sorted(c for _, c in nz)))] += 1
        print(f"REDUCED {name}: line orbits={m} {orbit_sizes(lorbs)}; point orbits={r} "
              f"sizes={dict(sorted(Counter(len(o) for o in porbs).items()))}", flush=True)
        print("   row pattern (nnz, coeff multiset):", dict(stats), flush=True)
        sizes = [len(o) for o in lorbs]
        model = cp_model.CpModel()
        x = [model.NewBoolVar(f"x{o}") for o in range(m)]
        model.Add(sum(sizes[o] * x[o] for o in range(m)) == 100)
        for ri in range(r):
            ex = sum(int(A[ri, oi]) * x[oi] for oi in range(m) if A[ri, oi])
            model.Add(ex == 2)
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = float(args.time)
        solver.parameters.num_search_workers = int(args.workers)
        solver.parameters.random_seed = int(args.seed)
        solver.parameters.log_search_progress = False
        class CB(cp_model.CpSolverSolutionCallback):
            def __init__(self):
                super().__init__()
                self.sols = []
            def on_solution_callback(self):
                self.sols.append([int(self.Value(x[o])) for o in range(m)])
        cb = CB()
        t0 = time.time()
        status = solver.Solve(model, cb)
        elapsed = time.time() - t0
        sn = solver.StatusName(status)
        run = dict(name=name, partition_id=partition_id(lorbs), n_orbits=m,
                   orbit_sizes=orbit_sizes(lorbs), point_orbits=r,
                   point_orbit_sizes=dict(sorted(Counter(len(o) for o in porbs).items())),
                   row_patterns={str(k): v for k, v in stats.items()},
                   status=sn, elapsed=round(elapsed, 3),
                   n_solutions_returned=len(cb.sols),
                   conflict_count=solver.NumConflicts(), branches=solver.NumBranches())
        witnesses = []
        for sol in cb.sols[:1]:
            chosen = [o for o, v in enumerate(sol) if v]
            S = sorted(l for o in chosen for l in lorbs[o])
            witnesses.append(validate_witness(geo, S, Y0))
        run["witnesses"] = witnesses
        out["runs"][name] = run
        wtag = ""
        if witnesses:
            w = witnesses[0]
            assert w["valid_2cover"]
            wtag = f" VALID_COVER label={w['profile_label']} ovY0={w['overlapY0']}"
        print(f"   -> {sn} elapsed={elapsed:.3f}s sols={len(cb.sols)} conflicts={solver.NumConflicts()} "
              f"branches={solver.NumBranches()}{wtag}", flush=True)
    write_json(HERE / f"{args.tag}.json", out)
    print("wrote", args.tag + ".json")


if __name__ == "__main__":
    main()
