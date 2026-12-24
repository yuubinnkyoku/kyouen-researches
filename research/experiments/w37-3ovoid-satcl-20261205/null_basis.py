"""Compute a rational null-space basis K (300 x 75) of Mmat (800x300) via RREF over Q.
Saves output/null_basis.npy (as float) and output/null_basis_scaled.json (integers).
"""
import json, os, sys
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

# rebuild Mmat (same as kernel_lift)
exec(open(os.path.join(HERE, 'kernel_lift.py')).read().split('rank_R =')[0])

# Mmat is 800x300 float; convert to Fraction
rows, cols = Mmat.shape
M = [[Fraction(int(Mmat[r, c])) for c in range(cols)] for r in range(rows)]
bvec = [Fraction(2) for _ in range(rows)]

# RREF over Q
pivot_row = 0
pivot_cols = []
for c in range(cols):
    # find pivot
    piv = None
    for r in range(pivot_row, rows):
        if M[r][c] != 0:
            piv = r; break
    if piv is None:
        continue
    M[pivot_row], M[piv] = M[piv], M[pivot_row]
    # normalize
    pv = M[pivot_row][c]
    M[pivot_row] = [x / pv for x in M[pivot_row]]
    # eliminate
    for r in range(rows):
        if r != pivot_row and M[r][c] != 0:
            factor = M[r][c]
            M[r] = [M[r][k] - factor * M[pivot_row][k] for k in range(cols)]
    pivot_cols.append(c)
    pivot_row += 1
    if pivot_row == rows:
        break

rank = len(pivot_cols)
free_cols = [c for c in range(cols) if c not in pivot_cols]
print('rank', rank, 'nullity', len(free_cols))

# For each free column, build null vector: set that free var = 1, others 0, solve pivots.
# After RREF, for pivot row i with pivot col pc=pivot_cols[i], the equation is
# x_pc + sum_{free} M[i][free]*x_free = 0 (since RHS 0 for homogeneous null).
# So x_pc = -sum M[i][free]*x_free.
K = np.zeros((cols, len(free_cols)))  # 300 x 75
for j, fc in enumerate(free_cols):
    x = [Fraction(0)] * cols
    x[fc] = Fraction(1)
    for i, pc in enumerate(pivot_cols):
        # x[pc] = - M[i][fc] * x[fc] (other free zero)
        x[pc] = -M[i][fc]
    for i in range(cols):
        K[i, j] = float(x[i])

# Find LCM of denominators to scale to integers
from math import gcd
from functools import reduce
dens = []
for i in range(cols):
    for j in range(len(free_cols)):
        dens.append(K[i,j].denominator if hasattr(K[i,j],'denominator') else 1)
# K is float now; recompute denominators from Fraction
# redo with fractions
Kf = [[Fraction(0)]*len(free_cols) for _ in range(cols)]
for j, fc in enumerate(free_cols):
    x = [Fraction(0)] * cols
    x[fc] = Fraction(1)
    for i, pc in enumerate(pivot_cols):
        x[pc] = -M[i][fc]
    for i in range(cols):
        Kf[i][j] = x[i]

# scale
all_dens = [fr.denominator for row in Kf for fr in row]
from math import lcm
L = 1
for d in all_dens:
    L = L * d // gcd(L, d)
print('LCM scale', L)
Kint = [[int(fr * L) for fr in row] for row in Kf]
# verify null: Mmat @ Kint should be ~0
chk = Mmat @ (np.array(Kint, dtype=float) / L)
print('null check max abs:', np.abs(chk).max())

np.save(os.path.join(HERE, 'output', 'null_basis.npy'), np.array(Kint, dtype=int))
json.dump({'scale': L, 'shape': [cols, len(free_cols)], 'free_cols': free_cols, 'pivot_cols': pivot_cols},
          open(os.path.join(HERE, 'output', 'null_basis_meta.json'), 'w'), indent=1)
print('saved Kint shape', np.array(Kint).shape)
