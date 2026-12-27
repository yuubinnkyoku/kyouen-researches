#!/usr/bin/env python3
"""Drop-in optimized equivalent of tracked round35 solve_pair for round37.

Same assets, pair loading, CP-SAT variables/linear constraints, enumeration
parameters, endpoint exclusions, solution ordering and output record schema as
solve_cores_orbit.py.  The only change is avoiding the original O(400*|cand|)
Python double loop when building point-demand constraints: each point has only
8 incident lines, precomputed once in NZ, so candidate positions are looked up
from those 8 lines.  Constraint order remains ascending candidate index, so
the CP-SAT model is identical.
"""
from __future__ import annotations
import time
import numpy as np
from ortools.sat.python import cp_model
import solve_cores_orbit as B

G = B.G
_NZ = None

def init_assets():
    global _NZ
    B.init_assets()
    A = G['A']
    _NZ = [np.flatnonzero(A[p]).tolist() for p in range(400)]
    assert all(len(x) == 8 for x in _NZ)
    G['nz'] = _NZ
    return G

load_pairs = B.load_pairs

def solve_pair(pair, time_limit, enumerate_all, seed, max_solutions, exclude_known=True):
    global _NZ
    if _NZ is None:
        init_assets()
    A = G['A']; lines = G['lines']
    if pair['source'] == 'OO':
        s = G['orbit'][pair['i']]; t = G['orbit'][pair['j']]
    else:
        s = G['orbit'][pair['i']]; t = G['known'][pair['j']]
    c = pair['overlap']
    C = s & t
    assert C.bit_count() == c == pair['overlap']
    # Exactly S.mask_lines(C), but using the 8 lines through each point is not
    # applicable to a union mask; keep the same 400-bit scan.
    Cl = [l for l in range(400) if (C >> l) & 1]
    incC = A[:, Cl].sum(axis=1).astype(int)
    d = 2 - incC
    assert int(d.min()) >= 0 and int(d.max()) <= 2
    r = 100 - c
    assert int(incC.sum()) == 8*c and int(d.sum()) == 8*r
    sat = d == 0
    bad = A[sat].sum(axis=0) > 0 if c else np.zeros(400, dtype=bool)
    # bad[l] is true iff some saturated point lies on line l; A[sat] has shape (#sat,400).
    bad_mask = 0
    # equivalent candidate list to tracked code
    cand = [l for l in range(400) if not ((C >> l) & 1) and not bad[l]]
    cs = set(cand)
    R_s = [l for l in range(400) if ((s & ~C) >> l) & 1]
    R_t = [l for l in range(400) if ((t & ~C) >> l) & 1]
    assert len(R_s) == len(R_t) == r and set(R_s) <= cs and set(R_t) <= cs
    assert not (set(R_s) & set(R_t))
    model = cp_model.CpModel()
    xs = [model.NewBoolVar(f'x_{l}') for l in cand]
    pos = {l: j for j, l in enumerate(cand)}
    nz = G['nz']
    for p in range(400):
        d_p = int(d[p])
        if d_p > 0:
            vs = [xs[pos[l]] for l in nz[p] if l in pos]
            assert len(vs) >= d_p
            model.Add(sum(vs) == d_p)
    model.Add(sum(xs) == r)
    if exclude_known:
        sRs = set(R_s); sRt = set(R_t)
        model.Add(sum(xs[j] for j, l in enumerate(cand) if l in sRs) <= r - 1)
        model.Add(sum(xs[j] for j, l in enumerate(cand) if l in sRt) <= r - 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = 1 if enumerate_all else 8
    solver.parameters.random_seed = int(seed)
    solver.parameters.enumerate_all_solutions = bool(enumerate_all)
    start = time.time()
    col = B.Collector(xs, cand, r, start, max_solutions if enumerate_all else None)
    status = solver.Solve(model, col)
    elapsed = time.time() - start
    st = solver.StatusName(status)
    sols_info = []
    for X in col.sols:
        Xmask = 0
        for l in X:
            Xmask |= 1 << l
        U = C | Xmask
        ls = [l for l in range(400) if (U >> l) & 1]
        manual_ok = (len(ls) == len(set(ls)) == 100)
        loads = [0] * 400
        if manual_ok:
            for l in ls:
                for p in lines[l]:
                    loads[p] += 1
        manual_ok = manual_ok and len(loads) == 400 and min(loads) == max(loads) == 2
        matrix_ok = bool(np.array_equal(A[:, ls].sum(axis=1).astype(int), np.full(400, 2)))
        res_ok = bool(np.array_equal(A[:, sorted(X)].sum(axis=1).astype(int), d))
        in_known = U in G['known_set']; in_orbit = U in G['orbit_set']
        if in_known:
            cls = 'literal_known10080'
        elif in_orbit:
            cls = 'orbit39000_nonliteral'
        else:
            cls = 'OUTSIDE_sampled_orbit_and_literal'
        sols_info.append(dict(X=X, U_hex=f'{U:0100x}', U_mask=str(U), in_known10080=in_known,
                              in_orbit39000=in_orbit, classification=cls,
                              manual_load_ok=manual_ok, matrix_load_ok=matrix_ok, residual_load_ok=res_ok))
    out = dict(source=pair['source'], pair=[pair['i'], pair['j']], a_kind=pair['a_kind'], b_kind=pair['b_kind'],
               a_id=pair['a_id'], b_id=pair['b_id'], overlap=c, r=r,
               candidates=len(cand), known_residuals=[R_s, R_t],
               status=st, elapsed_s=round(elapsed, 3), wall_s=round(solver.WallTime(), 3),
               branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()),
               solutions=sols_info, solution_times=col.times, limit_hit=col.limit_hit,
               max_solutions=max_solutions,
               enumeration_complete=(status == cp_model.OPTIMAL and not col.limit_hit),
               exclude_known=exclude_known,
               solver_params=dict(max_time_in_seconds=time_limit, num_search_workers=1 if enumerate_all else 8, seed=seed, enumerate_all_solutions=enumerate_all))
    return out

def worker(args):
    pair, time_limit, enumerate_all, seed, max_solutions, exclude_known = args
    try:
        return solve_pair(pair, time_limit, enumerate_all, seed, max_solutions, exclude_known)
    except Exception as e:
        import traceback
        return dict(source=pair['source'], pair=[pair['i'], pair['j']], a_id=pair['a_id'], b_id=pair['b_id'],
                    overlap=pair['overlap'], error=repr(e), traceback=traceback.format_exc())
