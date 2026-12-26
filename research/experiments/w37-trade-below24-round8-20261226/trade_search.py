#!/usr/bin/env python3
"""CP-SAT search for W(3,7) incidence trades below a=24 (round8, scratch only).

Model: P,N binary per line. P_i+N_i<=1 (disjoint), P_0=1,N_0=0 (normalisation,
WLOG any nonzero trade has a positive line moved to line 0 by Aut transitivity).
At every point: sum_{l ni p}(P_l-N_l)=0. Partial-spread adds sum_{l ni p}P_l<=1.
Fixed a adds sum P = sum N = a. Optional symmetry: P,N invariant under a matrix g.
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import Counter, deque
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-invariant-m4-census-20261226"))
import wplane
from reps import BY_NAME


def get_geom():
    d = wplane.build(7)
    return d["pts"], d["iso_lines"]


def line_perm(M, geom_lines, pts):
    M = np.array(M, dtype=int) % 7
    inv7 = [0, 1, 4, 5, 2, 3, 6]
    def canonical(v):
        v = [int(x) % 7 for x in v]
        for x in v:
            if x:
                ip = inv7[x]
                return tuple((x * ip) % 7 for x in v)
        raise ValueError
    point_idx = {tuple(p): i for i, p in enumerate(pts)}
    def lid(a, b):
        return next(li for li in range(400) if a in geom_lines[li] and b in geom_lines[li])
    perm = []
    for li in range(400):
        L = geom_lines[li]
        u, v = L[0], L[1]
        iu = point_idx[canonical(M @ np.array(pts[u], dtype=int))]
        iv = point_idx[canonical(M @ np.array(pts[v], dtype=int))]
        perm.append(lid(iu, iv))
    assert sorted(perm) == list(range(400)), "not a line permutation"
    return perm


def verify(A, R, lines):
    A, R = sorted(A), sorted(R)
    out = dict(a=len(A), sizes=[len(A), len(R)])
    out["distinct_each"] = len(set(A)) == len(A) and len(set(R)) == len(R)
    out["disjoint"] = not (set(A) & set(R))
    incA = [0] * 400; incR = [0] * 400
    for l in A:
        for p in lines[l]: incA[p] += 1
    for l in R:
        for p in lines[l]: incR[p] += 1
    out["equal_incidence"] = incA == incR
    out["incidence_hist"] = {str(k): v for k, v in sorted(Counter(incA).items())}
    out["partial_spread"] = max(incA) <= 1 and len(A) == len(R)
    out["ok"] = out["distinct_each"] and out["disjoint"] and out["equal_incidence"] and len(A) == len(R)
    # indecomposability: connected components of the bipartite intersection graph
    adjA = [set() for _ in A]; adjR = [set() for _ in R]
    for i, la in enumerate(A):
        sa = set(lines[la])
        for j, lr in enumerate(R):
            if sa & set(lines[lr]):
                adjA[i].add(j); adjR[j].add(i)
    seenA = set(); seenR = set(); comps = []
    for st in range(len(A)):
        if st in seenA: continue
        qa = deque([st]); seenA.add(st); seenR_local = set(); cr = 0
        while qa:
            i = qa.popleft()
            for j in adjA[i]:
                if j not in seenR_local:
                    seenR_local.add(j); cr += 1
                    for i2 in adjR[j]:
                        if i2 not in seenA:
                            seenA.add(i2); qa.append(i2)
        comps.append([len([i for i in range(len(A)) if i in seenA]) if False else None, cr])
    # recompute component sizes properly
    seenA = set(); seenR = set(); comps = []
    for st in range(len(A)):
        if st in seenA: continue
        qa = deque([st]); seenA.add(st); ca = 0; cr = 0
        while qa:
            i = qa.popleft(); ca += 1
            for j in adjA[i]:
                if j not in seenR:
                    seenR.add(j); cr += 1
                    for i2 in adjR[j]:
                        if i2 not in seenA:
                            seenA.add(i2); qa.append(i2)
        comps.append([ca, cr])
    out["component_sizes"] = comps
    out["indecomposable"] = len(comps) == 1
    out["A"] = A; out["R"] = R
    return out


def build(args, lines, through):
    m = cp_model.CpModel()
    P = [m.NewBoolVar(f"P{i}") for i in range(400)]
    N = [m.NewBoolVar(f"N{i}") for i in range(400)]
    hint = json.loads(Path(args.hint).read_text()) if args.hint else None
    Pset = set(hint.get("A", hint.get("P", []))) if hint else set()
    Nset = set(hint.get("R", hint.get("N", []))) if hint else set()
    if args.hint_mode == "drop_first":
        # a24 hint adapted to a=23: drop one non-anchor line on each side
        Pset = set(sorted(Pset - {0})[1:]) | {0}
        Nset = set(sorted(Nset)[1:])
    elif args.hint_mode == "drop_last":
        Pset = set(sorted(Pset - {0})[:-1]) | {0}
        Nset = set(sorted(Nset)[:-1])
    for l in range(400):
        m.Add(P[l] + N[l] <= 1)
        if hint:
            m.AddHint(P[l], 1 if l in Pset else 0)
            m.AddHint(N[l], 1 if l in Nset else 0)
    m.Add(P[0] == 1); m.Add(N[0] == 0)
    for q in range(400):
        ps = sum(P[l] for l in through[q]); ns = sum(N[l] for l in through[q])
        if args.partial:
            m.Add(ps <= 1)
            m.Add(ns <= 1)  # implied by ps<=1 and equality, redundant strengthening
        m.Add(ps - ns == 0)
    if args.a is not None:
        m.Add(sum(P) == args.a); m.Add(sum(N) == args.a)
    else:
        m.Add(sum(P) >= 1)
        m.Minimize(sum(P) + sum(N))
    if args.sym:
        perm = line_perm(BY_NAME[args.sym], lines, get_geom()[0])
        for l in range(400):
            if perm[l] != l:
                m.Add(P[l] == P[perm[l]]); m.Add(N[l] == N[perm[l]])
    return m, P, N, Pset, Nset


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=None)
    ap.add_argument("--general", dest="partial", action="store_false"); ap.set_defaults(partial=True)
    ap.add_argument("--hint", default=None)
    ap.add_argument("--hint-mode", default="asis", choices=["asis", "drop_first", "drop_last"])
    ap.add_argument("--sym", default=None)
    ap.add_argument("--sym-generators", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seconds", type=float, default=300.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--fixed-search", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    pts, lines = get_geom()
    through = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L: through[p].append(li)
    assert all(len(x) == 8 for x in through)
    m, P, N, Pset, Nset = build(args, lines, through)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    if args.fixed_search:
        solver.parameters.search_branching = cp_model.FIXED_SEARCH
    logf = open(args.out + ".log", "w")
    solver.parameters.log_search_progress = True
    solver.parameters.log_to_stdout = False
    old = sys.stdout
    # OR-Tools logs to stdout unless log_to_stdout False writes via callback
    def cb(s):
        logf.write(s + "\n"); logf.flush()
    solver.log_callback = cb
    status = solver.Solve(m)
    wall = time.time() - t0
    name = solver.StatusName(status)
    rec = dict(tag=args.tag, mode=("partial" if args.partial else "general"), a=args.a, hint=args.hint,
               hint_mode=args.hint_mode, hint_a=len(Pset), sym=args.sym, workers=args.workers,
               time_limit=args.seconds, seed=args.seed, fixed_search=args.fixed_search,
               status=name, wall_s=round(wall, 3), solve_s=round(solver.WallTime(), 3),
               conflicts=solver.NumConflicts(), branches=solver.NumBranches(),
               objective=(solver.ObjectiveValue() if args.a is None and status in (cp_model.FEASIBLE, cp_model.OPTIMAL) else None),
               best_bound=(solver.BestObjectiveBound() if args.a is None else None),
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A = [l for l in range(400) if solver.Value(P[l])]
        R = [l for l in range(400) if solver.Value(N[l])]
        v = verify(A, R, lines)
        rec["verification"] = v
        rec["FOUND"] = v["ok"] and len(A) < 24
    (Path(args.out)).write_text(json.dumps(rec, indent=1) + "\n")
    logf.close()
    print(json.dumps({k: v for k, v in rec.items() if k != "verification"}), flush=True)
    if "verification" in rec:
        print("VERIFY", json.dumps({k: v for k, v in rec["verification"].items() if k not in ("A", "R")}), flush=True)


if __name__ == "__main__":
    main()
