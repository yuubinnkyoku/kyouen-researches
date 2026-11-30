"""Integer relaxation check.

The affine system  N x = 3*1  over the INTEGERS (no 0/1 constraint) is solvable, and the
mod-8 congruence  z = 8x-3*1 == 5*1 (mod 8)  is satisfiable inside the lattice L = ker_Z(A+8I).
This proves the obstruction is NOT linear/integral but exactly the {-3,5} (i.e. {+-1}) condition.

Explicit witness:  v = column j of (A-56I)(A-6I)/8  (entries 49 at j, -7 on N(j), 1 elsewhere)
has N v = 0, v = 1 (mod 8); take z = 5v, x = (z+3*1)/8.
Writes relaxation.json.
"""
import json
import time

import numpy as np

t0 = time.time()
d = np.load("geoms.npz")
A = d["A"].astype(np.int64)
N = d["N"].astype(np.int64)
n = 400
I = np.eye(n, dtype=np.int64)
one = np.ones(n, dtype=np.int64)

B8 = (A - 56 * I) @ (A - 6 * I)
assert (B8 % 8 == 0).all()
V = B8 // 8                                   # integer, columns in E-8 = ker N
out = {"V_entries": sorted(set(V.flatten().tolist()))}
out["N_times_V_is_zero"] = bool((N @ V == 0).all())
out["A_plus_8I_times_V_is_zero"] = bool(((A + 8 * I) @ V == 0).all())
out["V_mod_8_is_all_ones"] = bool(((V % 8) == 1).all())

j = 0
v = V[:, j]
z = 5 * v
out["z_equals_5v_mod8_is_5"] = bool(((z % 8) == 5).all())
out["z_in_lattice"] = bool((N @ z == 0).all() and ((A + 8 * I) @ z == 0).all())
num = z + 3 * one
assert (num % 8 == 0).all()
x = num // 8
out["x_integer"] = bool((num % 8 == 0).all())
out["Nx_equals_3one"] = bool((N @ x == 3 * one).all())
out["x_entries"] = sorted(set(x.tolist()))
out["x_size"] = int(x.sum())
r = 2 * x - one
out["r_integer"] = True
out["r_entries"] = sorted(set(r.tolist()))
out["Ar_plus_8r_equals_minus16one"] = bool((A @ r + 8 * r == -16 * one).all())
out["Nr_equals_minus2one"] = bool((N @ r == -2 * one).all())
out["conclusion"] = ("Nx=3*1 has integer (non 0/1) solutions; the mod-8 coset of L is nonempty. "
                     "So no linear, integral or modular obstruction exists; only x in {0,1} is missing.")
out["seconds"] = round(time.time() - t0, 3)
with open("relaxation.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(json.dumps(out, indent=2, default=str))
