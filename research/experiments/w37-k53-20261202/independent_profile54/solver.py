"""CP-SAT models for blocking sets in W(3,q) with FIXED LOAD PROFILE.

Encoding (linear, no reified counts):
  x_p  : point p in C
  y_Lj : [ load(L) >= j ]  for j = 2..cap
  load(L) = sum_{p in L} x_p = 1 + y_L2 + ... + y_Lcap        (blocking + cap)
  y_L,j+1 <= y_Lj
  t_j = #{L : load(L) = j} = sum_L (y_Lj - y_L,j+1)            (linear!)
Symmetry breaks (sound, verified group transitivity):
  x_{p0} = 1,  x_{p1} = 1  for a fixed collinear pair (p0,p1):
  a blocking set of size k >= 53 is not a cap (max cap = q^2+1 = 50),
  hence contains a collinear pair, and Sp(4,q) is transitive on ordered collinear pairs.
"""
import json
import sys
import time
from math import comb

from ortools.sat.python import cp_model

from w3q import get_board


def build_model(q, K, profile=None, sym=True, cap=None, free=False):
    """profile: dict {j: t_j} for j=1..cap.  If None and not free -> aggregate only."""
    b = get_board(q)
    cap = cap if cap is not None else K - q * q
    if cap < 1:
        return None, None, None
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{p}") for p in range(b.n)]
    y = {}
    for li in range(b.nl):
        for j in range(2, cap + 1):
            y[li, j] = m.NewBoolVar(f"y{li}_{j}")
    for li, L in enumerate(b.lines):
        terms = [x[p] for p in L] + [-y[li, j] for j in range(2, cap + 1)]
        m.Add(sum(terms) == 1)
        for j in range(2, cap):
            m.Add(y[li, j + 1] <= y[li, j])
    m.Add(sum(x) == K)
    if profile is not None:
        for j in range(2, cap + 1):
            nxt = y[li, j + 1] if j + 1 <= cap else 0
            expr = []
            for li in range(b.nl):
                expr.append(y[li, j])
                if j + 1 <= cap:
                    expr.append(-y[li, j + 1])
            m.Add(sum(expr) == profile.get(j, 0))
    if sym:
        p0, p1 = b.lines[0][0], b.lines[0][1]
        m.Add(x[p0] == 1)
        m.Add(x[p1] == 1)
    return m, x, y


def cap_model(q, K):
    """Cap of size K: every line has load <= 1 (no two points collinear)."""
    b = get_board(q)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{p}") for p in range(b.n)]
    for L in b.lines:
        m.Add(sum(x[p] for p in L) <= 1)
    m.Add(sum(x) == K)
    m.Add(x[b.lines[0][0]] == 1)
    return m, x


def spread_forced_model(q, li0=0):
    """Exact cover of the points by lines, with line li0 forced (spread through li0)."""
    b = get_board(q)
    m = cp_model.CpModel()
    z = [m.NewBoolVar(f"z{i}") for i in range(b.nl)]
    for p in range(b.n):
        m.Add(sum(z[li] for li in b.lines_of[p]) == 1)
    m.Add(z[li0] == 1)
    return m, z


def free_blocking_model(q, K):
    b = get_board(q)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{p}") for p in range(b.n)]
    for L in b.lines:
        m.Add(sum(x[p] for p in L) >= 1)
    m.Add(sum(x) == K)
    m.Add(x[0] == 1)
    return m, x


def solve(m, time_limit, workers=1, seed=0, log=False):
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = float(time_limit)
    s.parameters.num_search_workers = workers
    s.parameters.random_seed = seed
    if not log:
        s.parameters.log_search_progress = False
    t0 = time.time()
    st = s.Solve(m)
    dt = time.time() - t0
    name = {cp_model.OPTIMAL: "OPTIMAL", cp_model.FEASIBLE: "FEASIBLE",
            cp_model.INFEASIBLE: "INFEASIBLE", cp_model.MODEL_INVALID: "INVALID",
            cp_model.UNKNOWN: "UNKNOWN"}[st]
    return name, dt, s


def verify_witness(q, C, K, profile=None):
    b = get_board(q)
    C = sorted(set(C))
    ok = len(C) == K
    blk, ld = b.is_blocking(C)
    prof = {}
    for v in ld:
        prof[v] = prof.get(v, 0) + 1
    rep = {
        "size": len(C), "size_ok": ok, "blocking": blk, "min_load": min(ld),
        "max_load": max(ld), "profile": dict(sorted(prof.items())),
        "excess": sum(v - 1 for v in ld), "E": sum(comb(v, 2) for v in ld),
        "T": moment_T_check(q, ld),
    }
    if profile is not None:
        rep["profile_matches"] = all(prof.get(j, 0) == t for j, t in profile.items() if j >= 1) \
            and set(prof) <= set(profile)
    return rep


def moment_T_check(q, ld):
    """Recompute T = sum_u C(e(u),2) directly from line loads and compare with K1514."""
    b = get_board(q)
    e = [0] * b.n
    for li, L in enumerate(b.lines):
        for p in L:
            e[p] += ld[li] - 1
    return sum(comb(v, 2) for v in e)
