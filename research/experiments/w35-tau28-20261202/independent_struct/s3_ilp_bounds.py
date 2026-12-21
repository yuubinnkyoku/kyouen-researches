"""INDEPENDENT verification, part 3 (Q3 sharpened bound / Q6 existence).

ILP feasibility tests with scipy.optimize.milp (HiGHS).

Valid strengthening used throughout: if C blocks every line and |C| = K <= 27
(or K = 28), then k_L = |C cap L| <= 2 (resp. <= 3) for EVERY line, because
every line lies in some spread (verified exhaustively in part 1: each of the
156 lines lies in exactly 50 of the 300 spreads) and for any spread S
sum_{L in S}(k_L - 1) = K - 26 with every term >= 0.

Tests:
  A) blocking + sum x <= 27 + k_L <= 2      -> infeasible  => no 27-point blocking set
  B) blocking + sum x <= 28 + k_L <= 3      -> infeasible  => no blocking set of size <= 28
  C) blocking + sum x == 28 + k_L <= 3      -> feasibility (is a 28-point blocking set known?)
Writes ilp_bounds.json next to this file.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

HERE = Path(__file__).resolve().parent
BOARD = (HERE.parent.parent / "w35-close-k1-tau-20261201" / "independent_tau"
         / "board.txt")
V, B = 156, 156
out = {}


def load():
    txt = BOARD.read_text(encoding="utf-8").split()
    nums = list(map(int, txt[2:]))
    return [tuple(sorted(nums[6 * i:6 * i + 6])) for i in range(B)]


LINES = load()
A = np.zeros((B, V))
for li, L in enumerate(LINES):
    for p in L:
        A[li, p] = 1


def solve(name, ub_per_line, size_lo, size_hi, tlimit):
    t0 = time.time()
    cons = [LinearConstraint(A, lb=np.ones(B), ub=np.full(B, float(ub_per_line))),
            LinearConstraint(np.ones((1, V)), lb=[float(size_lo)], ub=[float(size_hi)])]
    r = milp(c=np.zeros(V), constraints=cons, integrality=np.ones(V),
             bounds=Bounds(0, 1), options={"time_limit": tlimit, "disp": False})
    row = {"name": name, "ub_per_line": ub_per_line,
           "size_range": [size_lo, size_hi], "status": int(r.status),
           "message": str(r.message), "seconds": round(time.time() - t0, 2)}
    if r.x is not None and r.status == 0:
        C = [i for i in range(V) if r.x[i] > 0.5]
        k = [len(set(C) & set(L)) for L in LINES]
        row["witness"] = C
        row["witness_size"] = len(C)
        row["witness_max_k"] = max(k)
        row["witness_min_k"] = min(k)
        row["witness_blocks"] = min(k) >= 1
        row["witness_E"] = sum(x * (x - 1) // 2 for x in k)
    out[name] = row
    print(json.dumps(row)[:400])
    return row


solve("no_27_blocking", 2, 0, 27, 240.0)
solve("no_blocking_le_28", 3, 0, 28, 240.0)
(HERE / "ilp_bounds.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print("wrote ilp_bounds.json")
