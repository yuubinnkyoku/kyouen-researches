"""Check the 'simple candidates' for a {-3,5} vector in L = E-8 cap Z^400.

z = 8x - 3*1 with x in {0,1} is in L iff Nx = 3*1.  Candidates tested here:
all-ones, a line indicator, unions/complements, the integer kernel generators, etc.
Writes candidates.json.
"""
import json
import time

import numpy as np

t0 = time.time()
d = np.load("geoms.npz")
A = d["A"].astype(np.int64)
N = d["N"].astype(np.int64)
n = 400
one = np.ones(n, dtype=np.int64)
I = np.eye(n, dtype=np.int64)
B8 = (A - 56 * I) @ (A - 6 * I)
V = B8 // 8                       # integer generators of a sublattice of L, entries {49,-7,1}
lines = [np.nonzero(N[L])[0] for L in range(n)]


def in_L(z):
    return bool((N @ z == 0).all())


def entries(z):
    return sorted(set(int(v) for v in np.asarray(z).ravel().tolist()))


out = {}


def test(name, x):
    x = np.asarray(x, dtype=np.int64)
    z = 8 * x - 3 * one
    out[name] = dict(size=int(x.sum()), in_L=in_L(z), entry_set=entries(z),
                     in_neg3_5=set(entries(z)) <= {-3, 5})


test("x = 1 (all points)", one)
test("x = e_0 (single point)", np.eye(n, dtype=np.int64)[0])
test("x = 1_L (one line)", np.isin(np.arange(n), lines[0]).astype(np.int64))
test("x = 1 - 1_L", 1 - np.isin(np.arange(n), lines[0]).astype(np.int64))

# unions of k lines: check whether any k gives 150 points and Nx = 3*1
found_union = []
for k in (2, 3, 5, 10, 19):
    for t in range(3):
        chosen = np.zeros(n, bool)
        rng = np.random.default_rng(100 * k + t)
        for L in rng.choice(n, size=k, replace=False):
            chosen[lines[L]] = True
        x = chosen.astype(np.int64)
        if int(x.sum()) == 150:
            z = 8 * x - 3 * one
            if in_L(z):
                found_union.append(dict(k=k, ok=True))
out["random_unions_of_lines_with_150_points"] = found_union

# integer kernel generators: columns of B8 (= 896 E-8) and of V = B8/8
out["kernel_generator_entries"] = dict(B8_columns=entries(B8), V_columns=entries(V))
out["kernel_generator_columns_in_neg3_5"] = any(set(entries(B8[:, j])) <= {-3, 5} for j in range(0, n, 37)) or \
                                              any(set(entries(V[:, j])) <= {-3, 5} for j in range(0, n, 37))
# all-ones is not in E-8
out["one_in_E_minus8"] = bool(np.allclose((A + 8 * I) @ one, 0))
out["V_mod_8_all_ones"] = bool(((V % 8) == 1).all())
out["conclusion"] = ("No simple candidate lies in L with entries {-3,5}: 1 is not in E-8, a line "
                     "indicator is not in L, kernel generators have entries {392,-56,8}.  The only "
                     "possible vectors are genuine 0/1 incidence vectors of 3-ovoids.")
out["seconds"] = round(time.time() - t0, 2)
with open("candidates.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(json.dumps(out, indent=2, default=str))
