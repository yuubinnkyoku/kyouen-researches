#!/usr/bin/env python3
"""Modular linear-algebra probe for the residual capacity-2 cover.

Ax = 2*1 over Z with x in {0,1}^300 implies, for every prime p, A x = 2*1 mod p.
If rank_p(A)=300 the residue vector x mod p is unique (= (1/3)1 for p != 3,
= 0 for p=3); for binary x this is a contradiction for every p != 3 (since
1/3 mod p is not 0 or 1), and for p=3 forces x=0 -> contradiction with sum 100.
More generally for small nullity we enumerate the affine coset and keep only
residue vectors whose entries are all in {0,1}; those are exact candidates.
"""
import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from geom import Geom, NP, NFREE

g = Geom()
# A: 400 rows x 300 cols, A[p][l] = 1 iff point p on free line l
rows = []
for p in range(NP):
    r = [0] * NFREE
    for l in g.inc[p]:
        r[l] = 1
    rows.append(r)

def check_candidate(ones):
    if len(ones) != 100:
        return False
    loads = [0] * NP
    for l in ones:
        if not (0 <= l < NFREE):
            return False
        for p in g.lines[l]:
            loads[p] += 1
    return all(v == 2 for v in loads)


def rank_and_solve(p, want_rhs=True):
    """Gaussian elimination mod p on augmented [A | 2]. Returns rank, consistency,
    particular x0 (if consistent), nullspace basis."""
    n = NFREE
    m = NP
    mat = [rows[i][:] + [2 % p] for i in range(m)]
    pivots = []  # (row, col)
    r = 0
    for c in range(n):
        pr = None
        for i in range(r, m):
            if mat[i][c] % p:
                pr = i; break
        if pr is None:
            continue
        mat[r], mat[pr] = mat[pr], mat[r]
        inv = pow(mat[r][c] % p, p - 2, p)
        rowr = [(v * inv) % p for v in mat[r]]
        mat[r] = rowr
        for i in range(m):
            if i != r and mat[i][c] % p:
                f = mat[i][c] % p
                ri = mat[i]
                mat[i] = [(ri[j] - f * rowr[j]) % p for j in range(n + 1)]
        pivots.append((r, c))
        r += 1
    # consistency: rows r..m-1 must have zero A and zero rhs
    consistent = all(all(v % p == 0 for v in mat[i][:n]) and mat[i][n] % p == 0 for i in range(r, m))
    x0 = [0] * n
    for i, c in pivots:
        x0[c] = mat[i][n] % p
    pivcols = {c for _, c in pivots}
    free = [c for c in range(n) if c not in pivcols]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, c in pivots:
            v[c] = (-mat[i][fc]) % p
        basis.append(v)
    return r, consistent, x0, basis

primes = [int(s) for s in sys.argv[1:]] or [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 127, 257, 1009]
out = []
for p in primes:
    t0 = time.time()
    rank, cons, x0, basis = rank_and_solve(p)
    d = len(basis)
    info = {"p": p, "rank": rank, "nullity": d, "consistent": cons, "time": round(time.time() - t0, 3)}
    # binary residue count in the affine coset
    if cons and d == 0:
        binres = all(v in (0, 1) for v in x0)
        info["unique_residue_binary"] = binres
        if binres:
            # x0 entries are 0/1 and satisfies Ax=2 mod p; check exact integer
            exact = check_candidate([i for i, v in enumerate(x0) if v == 1])
            info["exact_loads2"] = exact
    elif cons and d <= 4 and p ** d <= 2_000_000:
        bin_candidates = []
        # enumerate coefficient tuples
        import itertools
        n = NFREE
        for ts in itertools.product(range(p), repeat=d):
            x = x0[:]
            for t, v in zip(ts, basis):
                if t:
                    for j in range(n):
                        x[j] = (x[j] + t * v[j]) % p
            if all(v in (0, 1) for v in x):
                exact = check_candidate([i for i, v in enumerate(x) if v == 1])
                bin_candidates.append({"ones": [i for i, v in enumerate(x) if v == 1], "exact_loads2": exact})
        info["coset_size"] = p ** d
        info["binary_residue_candidates"] = len(bin_candidates)
        info["exact_solutions"] = [c for c in bin_candidates if c["exact_loads2"]]
        if bin_candidates and len(bin_candidates) <= 5:
            info["candidates_sample"] = bin_candidates
    print(json.dumps(info))
    out.append(info)

Path(__file__).with_name("modp_probe.json").write_text(json.dumps(out, indent=2))
