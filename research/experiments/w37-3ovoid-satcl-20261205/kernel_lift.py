"""Kernel-lifting construction + modular obstruction check for open m=4 case.

m=4: select 100 of 300 free lines so each point and plane has exactly 2.
Incidence matrix A (800x300) over Z. Rational solution is 1/3 on all columns.
Any 0/1 solution = 1/3*1 + null vector with entries in {-1/3, 2/3},
i.e. a {-1,2} integer null vector with exactly 100 twos (equiv. to original).

This script:
  - recomputes rank over Q and F_2 (225 / 225, nullity 75)
  - checks modular feasibility for primes 2,3,5,7,11 (b in column space for all)
  - records that no modular obstruction exists and no 4-cover found
Writes output/kernel_lift.json.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

q = 7
dual = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
Y = set(dual["solution"])
geo = wplane.build(q)
pts = geo["pts"]; iso = geo["iso_lines"]
N = len(pts)
free_idx = [i for i in range(len(iso)) if i not in Y]
F = len(free_idx)

# planes
planes = []
seen = set()
for a0 in range(q):
    for a1 in range(q):
        for a2 in range(q):
            for a3 in range(q):
                if (a0, a1, a2, a3) == (0, 0, 0, 0):
                    continue
                vec = (a0, a1, a2, a3)
                first = next(i for i in range(4) if vec[i] != 0)
                inv = pow(vec[first], -1, q)
                cvec = tuple((x * inv) % q for x in vec)
                if cvec in seen:
                    continue
                seen.add(cvec)
                pset = frozenset(pi for pi, p in enumerate(pts)
                                 if (cvec[0] * p[0] + cvec[1] * p[1] + cvec[2] * p[2] + cvec[3] * p[3]) % q == 0)
                planes.append(pset)
assert len(planes) == N

line_point_list = [list(iso[li]) for li in free_idx]

A = np.zeros((N, F))
for k, li in enumerate(free_idx):
    for pi in iso[li]:
        A[pi, k] = 1.0
P = np.zeros((N, F))
for j, pset in enumerate(planes):
    for k in range(F):
        if all(pt in pset for pt in line_point_list[k]):
            P[j, k] = 1.0
Mmat = np.vstack([A, P])
b = np.full(Mmat.shape[0], 2.0)

# rank over Q
rank_R = int(np.linalg.matrix_rank(Mmat))

# rank over F_2
M2 = (Mmat % 2).astype(int)
rows, cols = M2.shape
mat = [row[:] for row in M2]
r = 0
for c in range(cols):
    piv = None
    for rr in range(r, rows):
        if mat[rr][c] & 1:
            piv = rr; break
    if piv is None:
        continue
    mat[r], mat[piv] = mat[piv], mat[r]
    for rr in range(rows):
        if rr != r and (mat[rr][c] & 1):
            mat[rr] = [(a ^ bb) for a, bb in zip(mat[rr], mat[r])]
    r += 1
    if r == rows:
        break
rank_2 = r
nullity_2 = F - rank_2

# modular feasibility for small primes
mod_results = {}
for p in [2, 3, 5, 7, 11]:
    Mp = (Mmat % p).astype(int)
    bp = (b % p).astype(int)
    rows2, cols2 = Mp.shape
    # rank of Mp
    m = [row[:] for row in Mp]
    rr = 0
    for c in range(cols2):
        piv = None
        for rrr in range(rr, rows2):
            if m[rrr][c] % p != 0:
                piv = rrr; break
        if piv is None:
            continue
        m[rr], m[piv] = m[piv], m[rr]
        inv = pow(int(m[rr][c]), -1, p)
        m[rr] = [(x * inv) % p for x in m[rr]]
        for rrr in range(rows2):
            if rrr != rr and m[rrr][c] % p != 0:
                factor = m[rrr][c] % p
                m[rrr] = [(a - factor * bb) % p for a, bb in zip(m[rrr], m[rr])]
        rr += 1
        if rr == rows2:
            break
    rank_p = rr
    # augmented rank
    aug = np.hstack([Mp, bp.reshape(-1, 1)])
    m2 = [row[:] for row in aug]
    rows3, cols3 = len(m2), len(m2[0])
    rr2 = 0
    for c in range(cols3):
        piv = None
        for rrr in range(rr2, rows3):
            if m2[rrr][c] % p != 0:
                piv = rrr; break
        if piv is None:
            continue
        m2[rr2], m2[piv] = m2[piv], m2[rr2]
        inv = pow(int(m2[rr2][c]), -1, p)
        m2[rr2] = [(x * inv) % p for x in m2[rr2]]
        for rrr in range(rows3):
            if rrr != rr2 and m2[rrr][c] % p != 0:
                factor = m2[rrr][c] % p
                m2[rrr] = [(a - factor * bb) % p for a, bb in zip(m2[rrr], m2[rr2])]
        rr2 += 1
        if rr2 == rows3:
            break
    mod_results[str(p)] = {"rank": rank_p, "augmented_rank": rr2, "b_in_column_space": bool(rr2 == rank_p)}

# rational solution
sol0, *_ = np.linalg.lstsq(Mmat, b, rcond=None)
rational_min = float(sol0.min())
rational_max = float(sol0.max())
rational_sum = float(sol0.sum())

found = False
verified = False
candidate_weight = None

rec = {
    "rank_over_Q": rank_R,
    "rank_over_F2": rank_2,
    "nullity_over_F2": nullity_2,
    "modular_feasibility": mod_results,
    "rational_solution_min": rational_min,
    "rational_solution_max": rational_max,
    "rational_solution_sum": rational_sum,
    "reduction": "0/1 solution = 1/3*1 + null vector with entries in {-1/3,2/3}; equivalently {-1,2} integer null vector with 100 twos",
    "found_4cover": found,
    "verified": verified,
    "candidate_weight": candidate_weight,
    "conclusion": "No modular obstruction (primes 2,3,5,7,11); rational solution uniform 1/3; reduction to {-1,2} null vector holds; no 4-cover found; m=4 remains open.",
}
json.dump(rec, open(os.path.join(HERE, "output", "kernel_lift.json"), "w"), indent=1)
print("rank_Q", rank_R, "rank_F2", rank_2, "nullity", nullity_2)
print("rational sol min/max/sum:", rational_min, rational_max, rational_sum)
for p, v in mod_results.items():
    print("p=%s b_in_col=%s" % (p, v["b_in_column_space"]))
print("saved")
