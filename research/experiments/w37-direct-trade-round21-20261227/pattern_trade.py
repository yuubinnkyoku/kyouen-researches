#!/usr/bin/env python3
"""Pattern-constrained CP-SAT search for W(3,7) incidence trades (round9, scratch only).

Model: P,N binary per isotropic line. P0=1,N0=0 (line order canonical, Aut transitive).
P_l+N_l<=1. At every point q: sum_{l ni q} P_l == sum N_l == k_q in {0..4}.
Fix multiplicity pattern n_j = #{q: k_q=j} for j=1..4.
Optional partial-spread mode (k_q<=1 for all q).
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import Counter, deque
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q


def get_geom():
    pts, raw = Q.geometry(7)
    lines = [tuple(sorted(L)) for L in raw]
    assert len(pts) == 400 and len(lines) == 400 and all(len(L) == 8 for L in lines)
    through = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    assert all(len(x) == 8 for x in through)
    return pts, lines, through


def verify(A, R, lines):
    A, R = sorted(A), sorted(R)
    out = dict(a=len(A), sizes=[len(A), len(R)])
    out["distinct_each"] = len(set(A)) == len(A) and len(set(R)) == len(R) and all(0 <= x < 400 for x in A + R)
    out["disjoint"] = not (set(A) & set(R))
    incA = [0] * 400
    incR = [0] * 400
    for l in A:
        for p in lines[l]:
            incA[p] += 1
    for l in R:
        for p in lines[l]:
            incR[p] += 1
    out["equal_incidence"] = incA == incR
    out["incidence_hist"] = {str(k): v for k, v in sorted(Counter(incA).items())}
    out["partial_spread"] = max(incA) <= 1
    out["ok"] = out["distinct_each"] and out["disjoint"] and out["equal_incidence"] and len(A) == len(R) and len(A) > 0
    # indecomposability via bipartite intersection graph components
    inc_points = {p: [] for p in range(400)}
    for i, la in enumerate(A):
        for p in lines[la]:
            inc_points[p].append(("A", i))
    for j, lr in enumerate(R):
        for p in lines[lr]:
            inc_points[p].append(("R", j))
    adjA = [set() for _ in A]
    adjR = [set() for _ in R]
    for p, lst in inc_points.items():
        for side, i in lst:
            if side == "A":
                for side2, j in lst:
                    if side2 == "R":
                        adjA[i].add(j)
                        adjR[j].add(i)
    seenA = set(); seenR = set(); comps = []
    for st in range(len(A)):
        if st in seenA:
            continue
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


def build(a, n2, n3, n4, partial, lines, through, extra_bounds=True):
    m = cp_model.CpModel()
    P = [m.NewBoolVar(f"P{i}") for i in range(400)]
    N = [m.NewBoolVar(f"N{i}") for i in range(400)]
    for l in range(400):
        m.Add(P[l] + N[l] <= 1)
    m.Add(P[0] == 1); m.Add(N[0] == 0)
    k = []
    b_list = []
    for q in range(400):
        ps = sum(P[l] for l in through[q])
        ns = sum(N[l] for l in through[q])
        m.Add(ps == ns)
        if partial:
            m.Add(ps <= 1)
        kv = m.NewIntVar(0, 4, f"k{q}")
        m.Add(kv == ps)
        k.append(kv)
        bs = []
        for j in range(5):
            b = m.NewBoolVar(f"b{q}_{j}")
            m.Add(kv == j).OnlyEnforceIf(b)
            m.Add(kv != j).OnlyEnforceIf(b.Not())
            bs.append(b)
        m.Add(sum(bs) == 1)
        b_list.append(bs)
    for j in (1, 2, 3, 4):
        if partial and j >= 2:
            m.Add(sum(b_list[q][j] for q in range(400)) == 0)
        else:
            nj = {1: 8 * a - 2 * n2 - 3 * n3 - 4 * n4, 2: n2, 3: n3, 4: n4}[j]
            m.Add(sum(b_list[q][j] for q in range(400)) == nj)
    m.Add(sum(P) == a); m.Add(sum(N) == a)
    if extra_bounds:
        # For every selected line l: 8 <= d(l)=sum_{q in l} k_q <= a.
        for l in range(400):
            d = sum(k[q] for q in lines[l])
            m.Add(d <= a).OnlyEnforceIf(P[l])
            m.Add(d <= a).OnlyEnforceIf(N[l])
    return m, P, N, k


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, required=True)
    ap.add_argument("--n2", type=int, default=0)
    ap.add_argument("--n3", type=int, default=0)
    ap.add_argument("--n4", type=int, default=0)
    ap.add_argument("--partial", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--log", action="store_true")
    args = ap.parse_args()
    pts, lines, through = get_geom()
    t0 = time.time()
    m, P, N, k = build(args.a, args.n2, args.n3, args.n4, args.partial, lines, through)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    logf = None
    if args.log:
        logf = open(args.out + ".log", "w")
        solver.parameters.log_search_progress = True
        solver.log_callback = lambda s: (logf.write(s + "\n"), logf.flush())
    status = solver.Solve(m)
    wall = time.time() - t0
    name = solver.StatusName(status)
    rec = dict(tag=args.tag, a=args.a, n2=args.n2, n3=args.n3, n4=args.n4, partial=args.partial,
               workers=args.workers, time_limit=args.seconds, seed=args.seed, status=name,
               wall_s=round(wall, 3), solve_s=round(solver.WallTime(), 3),
               conflicts=solver.NumConflicts(), branches=solver.NumBranches(),
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A = [l for l in range(400) if solver.Value(P[l])]
        R = [l for l in range(400) if solver.Value(N[l])]
        v = verify(A, R, lines)
        rec["verification"] = v
        rec["FOUND"] = bool(v["ok"] and v["a"] < 24)
    (Path(args.out)).write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print(json.dumps({kk: vv for kk, vv in rec.items() if kk != "verification"}), flush=True)
    if "verification" in rec:
        print("VERIFY", json.dumps({kk: vv for kk, vv in rec["verification"].items() if kk not in ("A", "R")}), flush=True)


if __name__ == "__main__":
    main()
