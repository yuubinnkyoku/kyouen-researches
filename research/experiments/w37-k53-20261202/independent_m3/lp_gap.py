"""LP relaxation of the spread formulation: show the bound is vacuous (gap 0).

If y is uniform, y[i,c] = 1/56, then for every non-spread line L:
  sum_{i,c} a[L,i,c] y[i,c] = 8 (classes on L) * (21 triples through the point of L in that class) / 56
                            = 8 * 21/56 = 3
and sum_c y[i,c] = 1. So the uniform point is LP-feasible and has total mass 50, i.e.
|S| = 150 = 3*(q^2+1). Hence the LP relaxation value is exactly the target and the LP
gap is zero: no LP-based bound can exclude a 3-ovoid, and HiGHS' root bound is useless.
This script verifies the arithmetic on the actual board.
"""
import itertools
import numpy as np
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w37_m3 as w

lines = w.load_board()
idx, classes = w.load_spread(lines)
pl, cid, spread_ids, nonspread = w.check_machinery(lines, classes)
triples, Ci, cls_of, cpos_of = w.build_csp(lines, classes, cid, nonspread)

y = np.full((50, 56), 1.0 / 56.0)
val = np.zeros(350)
for i in range(50):
    val += y[i] @ Ci[i].astype(np.float64)
print("LP check: max |line value - 3| =", float(np.abs(val - 3).max()))
print("LP check: per-class sum      =", float(y.sum(axis=1).max()), float(y.sum(axis=1).min()))
print("LP check: total mass         =", float(y.sum()), "-> |S| =", float(3 * y.sum()))
print("LP check: class-0 marginal per point =", 21.0 / 56.0, "(each point of a class is in")
print("          21 of the 56 triples; the LP solution is fully symmetric, no information)")
