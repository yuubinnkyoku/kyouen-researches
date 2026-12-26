"""Symplectic automorphism-invariant 2-cover search library (scratch, round14).

W(3,7) from tracked wplane.build(7); symplectic form J with pairs (0,2),(1,3).
A 2-cover is 100 isotropic lines with every one of 400 points on exactly 2.
For M in Sp(4,7) acting projectively on points, we derive the induced permutation
of the 400 lines and search for unions of M-orbits that are 2-covers.
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]], dtype=int)
INV7 = [0, 1, 4, 5, 2, 3, 6]
KNOWN_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def canon(v):
    v = [int(x) % 7 for x in v]
    for x in v:
        if x:
            ip = INV7[x]
            return tuple((y * ip) % 7 for y in v)
    raise ValueError("zero vector")


class Geo:
    def __init__(self):
        t = time.time()
        g = wplane.build(7)
        self.pts = [tuple(p) for p in g["pts"]]
        self.pidx = {p: i for i, p in enumerate(self.pts)}
        self.lines = [tuple(sorted(L)) for L in g["iso_lines"]]
        self.pt_lines = [tuple(ls) for ls in g["lines_through"]]
        self.pair_to_line = {}
        for li, L in enumerate(self.lines):
            for a, b in itertools.combinations(L, 2):
                self.pair_to_line[(a, b)] = li
        self.adj = self._line_adjacency()
        self.build_s = time.time() - t
        self._line_pt_masks = None

    def _line_adjacency(self):
        adj = [0] * 400
        for li, L in enumerate(self.lines):
            m = 0
            for p in L:
                for k in self.pt_lines[p]:
                    m |= 1 << k
            adj[li] = m & ~(1 << li)
        return adj

    def point_mask(self, p):
        if self._line_pt_masks is None:
            masks = [0] * 400
            for li, L in enumerate(self.lines):
                for p in L:
                    masks[p] |= 1 << li
            self._line_pt_masks = masks
        return self._line_pt_masks[p]

    def loads(self, S):
        """Loads on 400 points from list of line indices (ascii table)."""
        ld = [0] * 400
        for l in S:
            for p in self.lines[l]:
                ld[p] += 1
        return ld

    def validate_2cover(self, S):
        S = list(S)
        ld = self.loads(S)
        ok = len(S) == 100 and len(set(S)) == 100 and all(x == 2 for x in ld)
        return ok, dict(sorted(Counter(ld).items()))

    def profile(self, S):
        """Exact skew-common-neighbor histogram on the 100x100 nonadjacency graph."""
        S = sorted(S)
        maskS = sum(1 << u for u in S)
        h_non = Counter()
        adj = self.adj
        for i, u in enumerate(S):
            nu = adj[u]
            for v in S[i + 1:]:
                if not ((nu >> v) & 1):
                    h_non[(nu & adj[v] & maskS).bit_count()] += 1
        return {int(k): int(v) for k, v in sorted(h_non.items()) if v}

    def profile_label(self, S):
        pr = self.profile(S)
        lab = "NEW"
        for name, prof in KNOWN_PROFILES.items():
            if pr == prof:
                lab = name
        return lab, pr

    def is_symplectic(self, M, require=True):
        M = np.array(M, dtype=int) % 7
        ok = np.all((M.T @ J @ M) % 7 == J)
        if require:
            assert ok, "not symplectic"
        return bool(ok)


def apply_matrix(geo: Geo, M):
    """Induced permutation of the 400 lines for projective action of M on points."""
    M = np.array(M, dtype=int) % 7
    pmap = []
    for p in geo.pts:
        img = canon((M @ np.array(p, dtype=int)) % 7)
        pmap.append(geo.pidx[img])
    assert len(set(pmap)) == 400
    out = []
    for L in geo.lines:
        u = pmap[L[0]]
        w = pmap[L[1]]
        out.append(geo.pair_to_line[(min(u, w), max(u, w))])
    assert len(set(out)) == 400, "line action not a bijection"
    # verify incidence preserved
    for li, L in enumerate(geo.lines):
        assert set(pmap[p] for p in L) == set(geo.lines[out[li]])
    return out, pmap


def orbit_partition(perm):
    n = len(perm)
    seen = [False] * n
    orbits = []
    for i in range(n):
        if not seen[i]:
            o = []
            x = i
            while not seen[x]:
                seen[x] = True
                o.append(x)
                x = perm[x]
            orbits.append(sorted(o))
    orbits.sort(key=lambda o: o[0])
    return orbits


def partition_key(orbits):
    return tuple(tuple(o) for o in orbits)


def matrix_order_projectively(M):
    """Least k>0 with M^k scalar mod 7 (exact projective order). Returns (k, scalar)."""
    M = np.array(M, dtype=int) % 7
    P = np.eye(4, dtype=int)
    for k in range(1, 200):
        P = (P @ M) % 7
        nz = [x for x in P.ravel() if x % 7]
        if nz and all(x == 0 or x == nz[0] for x in P.ravel()):
            return k, int(nz[0] % 7)
    raise ValueError("order too large")


def matrix_order_linear(M):
    M = np.array(M, dtype=int) % 7
    P = np.eye(4, dtype=int)
    for k in range(1, 200):
        P = (P @ M) % 7
        if np.array_equal(P, np.eye(4, dtype=int)):
            return k
    raise ValueError("order too large")


def orbit_point_loads(geo: Geo, orbits):
    """Returns list A[o][p] = number of lines of orbit o through p."""
    A = []
    for o in orbits:
        a = [0] * 400
        for l in o:
            for p in geo.lines[l]:
                a[p] += 1
        A.append(a)
    return A


# ---------------- CP-SAT solver ----------------
def solve_orbits_cpsat(geo, orbits, time_limit=30.0, workers=8, seed=1,
                       mode="feasible", max_solutions=1, hint=None,
                       log=False, no_goods=None, objective="defect",
                       extra_constraints=None, verbose=False):
    """Orbit-union search.

    mode: 'feasible' (stop at first / max_solutions), or 'defect' minimize
    L1 = sum_p |load_p - 2| (or objective='E' sum (load-2)^2).
    Returns dict with status, elapsed, solutions (lists of line indices),
    objective value, bound, and stats.
    """
    from ortools.sat.python import cp_model
    A = orbit_point_loads(geo, orbits)
    sizes = [len(o) for o in orbits]
    m = len(orbits)
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{o}") for o in range(m)]
    model.Add(sum(sizes[o] * x[o] for o in range(m)) == 100)
    loads = []
    for p in range(400):
        terms = [(o, A[o][p]) for o in range(m) if A[o][p]]
        ex = sum(a * x[o] for o, a in terms)
        loads.append(ex)
        if mode == "feasible":
            model.Add(ex == 2)
    if mode == "defect":
        absvars = []
        for p in range(400):
            d = model.NewIntVar(0, 8, f"d{p}")
            model.AddAbsEquality(d, loads[p] - 2)
            absvars.append(d)
        if objective == "defect":
            model.Minimize(sum(absvars))
        elif objective == "E":
            devs = []
            for p in range(400):
                e = model.NewIntVar(0, 8, f"e{p}")
                model.AddMultiplicationEquality(e, [absvars[p], absvars[p]])
                devs.append(e)
            model.Minimize(sum(devs))
        else:
            raise ValueError(objective)
    if hint is not None:
        for o in range(m):
            model.AddHint(x[o], int(hint[o]))
    if no_goods:
        # no_goods: list of bit tuples over orbit indices to forbid
        for ng in no_goods:
            model.Add(sum(x[o] for o in range(m) if ng[o]) <= sum(ng) - 1)
    if extra_constraints is not None:
        extra_constraints(model, x, m)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = int(workers)
    solver.parameters.random_seed = int(seed)
    solver.parameters.log_search_progress = bool(log)
    solver.parameters.cp_model_presolve = True
    if verbose:
        solver.parameters.log_to_stdout = True

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.sols = []
            self.objs = []
            self.best = None

        def on_solution_callback(self):
            sol = [int(self.Value(x[o])) for o in range(m)]
            self.sols.append(sol)
            try:
                self.objs.append(int(round(self.ObjectiveValue())))
            except Exception:
                self.objs.append(None)
            if self.best is None or self.objs[-1] is not None and self.objs[-1] < self.best:
                self.best = self.objs[-1]

    cb = CB()
    t0 = time.time()
    status = solver.Solve(model, cb)
    elapsed = time.time() - t0
    sn = solver.StatusName(status)
    # For feasible mode, CP-SAT doesn't stop by itself on first solution unless enumerate_all_solutions False.
    solutions = []
    sol_orbits = []
    for sol in cb.sols[:max_solutions]:
        lines = []
        chosen = []
        for o, val in enumerate(sol):
            if val:
                chosen.append(o)
                lines += orbits[o]
        solutions.append(sorted(lines))
        sol_orbits.append(chosen)
    res = dict(
        status=sn, elapsed=round(elapsed, 3), n_orbits=m, orbit_sizes=dict(sorted(Counter(sizes).items())),
        n_solutions_returned=len(solutions), solutions=solutions, solution_orbits=sol_orbits,
        objective=cb.best if cb.objs else None,
        objective_bound=(int(round(solver.BestObjectiveBound())) if mode == "defect" and solver.StatusName(status) in ("OPTIMAL", "FEASIBLE") else None),
        conflict_count=(solver.NumConflicts() if hasattr(solver, "NumConflicts") else None),
        branches=(solver.NumBranches() if hasattr(solver, "NumBranches") else None),
    )
    if mode == "defect" and cb.objs and res["objective"] is not None:
        res["best_defect"] = cb.best
    return res


def lines_to_mask(S):
    return sum(1 << int(l) for l in S)


def mask_to_lines(mask):
    out = []
    i = 0
    while mask:
        if mask & 1:
            out.append(i)
        mask >>= 1
        i += 1
    return out


if __name__ == "__main__":
    geo = Geo()
    print("built", geo.build_s)
    R = np.diag([1, -1, 1, -1]) % 7
    print("R symplectic", geo.is_symplectic(R), "linear order", matrix_order_linear(R), "projective", matrix_order_projectively(R))
    perm, pmap = apply_matrix(geo, R)
    orbs = orbit_partition(perm)
    print("R line orbits", len(orbs), Counter(len(o) for o in orbs))
    print("R fixed lines", [o[0] for o in orbs if len(o) == 1])
