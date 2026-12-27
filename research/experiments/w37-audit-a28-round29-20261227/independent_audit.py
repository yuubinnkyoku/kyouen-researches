#!/usr/bin/env python3
"""Independent adversarial audit of the round-29 restricted a=28 claim.

Fresh implementation.  Reads no worker code or data; all field/rank/geometry
facts are recomputed from the definitions.  Writes JSON+stdout next to itself.
"""
from __future__ import annotations
import hashlib
import itertools
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 7

# ---------------------------------------------------------------------------
# 1. F_49 independently as F_7[w]/(w^2-3), exhaustive field sanity checks.
# ---------------------------------------------------------------------------
ZERO = (0, 0)
ONE = (1, 0)
W = (0, 1)

def fadd(x, y):
    return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)

def fneg(x):
    return ((-x[0]) % P, (-x[1]) % P)

def fsub(x, y):
    return fadd(x, fneg(y))

def fmul(x, y):
    # (a+bw)(c+dw) = ac + 3bd + (ad+bc)w
    a, b = x
    c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)

def fscale(k, x):
    return ((k * x[0]) % P, (k * x[1]) % P)

def fpow(x, e):
    r = ONE
    for _ in range(e):
        r = fmul(r, x)
    return r

def tr(x):
    # conjugate of a+bw is a-bw, so field trace is 2a
    return (2 * x[0]) % P

F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
assert len(F) == 49 and len(FN) == 48
assert all(fpow(x, 48) == ONE for x in FN)
# Existence of an element of exact order 48 proves F49* is cyclic of order 48.
primitive_candidates = [x for x in FN if all(fpow(x, e) != ONE for e in (1, 2, 3, 4, 6, 8, 12, 16, 24))]
assert primitive_candidates
# Frobenius and norm-one subgroup
assert all(fpow(x, 7) == (x[0], (-x[1]) % P) for x in F)
mu8 = sorted({fpow(x, 6) for x in FN})
mu8b = sorted(x for x in FN if fpow(x, 8) == ONE)
assert mu8 == mu8b and len(mu8) == 8
assert (-1 % P, 0) in mu8

def slope(c):
    if c == ZERO:
        return None
    if c[0] == 0:
        return "inf"
    return (c[1] * pow(c[0], -1, P)) % P

ALL_DIRS = list(range(P)) + ["inf"]

def direction_representative(m):
    return (0, 1) if m == "inf" else (1, m)

def kernel_direction(c):
    # Brute force the six nonzero kernel vectors rather than use a formula.
    ks = [d for d in FN if tr(fmul(c, d)) == 0]
    assert len(ks) == 6
    slopes = {slope(d) for d in ks}
    assert len(slopes) == 1
    return next(iter(slopes))

orth = {m: kernel_direction(direction_representative(m)) for m in ALL_DIRS}
assert all(orth[orth[m]] == m for m in ALL_DIRS)
D = sorted(m for m in range(1, P) if m not in (3, 4))
I = sorted([m for m in ALL_DIRS if m not in D], key=str)
assert D == [1, 2, 5, 6] and set(I) == {0, 3, 4, "inf"}
assert all(orth[m] in D for m in D)
assert all(orth[m] in I for m in I)
D_raw = [c for c in FN if slope(c) in D]
I_raw = [c for c in FN if slope(c) in I]
assert len(D_raw) == len(I_raw) == 24

# ---------------------------------------------------------------------------
# 2. Reproduce round-28 inherited reduction algebra, independently.
# ---------------------------------------------------------------------------
# Trace-form Gram matrix on basis (1,w): G_ij = Tr(e_i e_j).
basis = [ONE, W]
G = [[tr(fmul(x, y)) % P for y in basis] for x in basis]
assert G == [[2, 0], [0, 6]]

def mat_mul_mod(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % P for j in range(n)]
            for i in range(n)]

def transpose(A):
    return [list(row) for row in zip(*A)]

def generated_selfadj_matrix(A, B):
    # phi_{A,B}(x)=A*x+B*x^7; A=(a0,a1) in F49, B in F7.
    a0, a1 = A
    B %= P
    # Images of e0=1 and e1=w, expressed in basis (1,w), as columns.
    # phi(e0)=A+B=(a0+B, a1)
    # phi(e1)=A*w-B*w=(3*a1, a0-B)
    return [[(a0 + B) % P, (3 * a1) % P],
            [a1 % P, (a0 - B) % P]]

generated = {}
for A in F:
    for B in range(P):
        M = generated_selfadj_matrix(A, B)
        # Self-adjoint w.r.t. trace form: M^T G = G M.
        assert mat_mul_mod(transpose(M), G) == mat_mul_mod(G, M)
        generated[tuple(map(tuple, M))] = (A, B)
assert len(generated) == 343
selfadj_all = set()
for entries in itertools.product(range(P), repeat=4):
    M = [[entries[0], entries[1]], [entries[2], entries[3]]]
    if mat_mul_mod(transpose(M), G) == mat_mul_mod(G, M):
        selfadj_all.add(tuple(map(tuple, M)))
assert selfadj_all == set(generated)
assert len(selfadj_all) == 343  # C(49,? no): 7^3 symmetric matrices

def det2(M):
    return (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % P

nonsing = []
singular_nonzero_map = []
for key, (A, B) in generated.items():
    M = [list(row) for row in key]
    is_nonsing = det2(M) != 0
    if B == 0:
        predicted = (A != ZERO)
    else:
        predicted = A not in {fmul((B, 0), u) for u in mu8}
        # -mu8 == mu8 is checked directly too
        predicted2 = fneg(A) not in {fmul((B, 0), u) for u in mu8}
        assert predicted == predicted2
    assert is_nonsing == predicted, (A, B, det2(M))
    if is_nonsing:
        nonsing.append((A, B))
    elif (A, B) != (ZERO, 0):
        singular_nonzero_map.append((A, B))
assert len(nonsing) == 294
assert len(singular_nonzero_map) == 48
assert len([1 for M in selfadj_all if det2([list(r) for r in M]) == 0]) == 49

# Equal-incidence identity: phi_i(x)/x = a_i + b_i*x^6, and x^6 ranges over mu8.
# Check the expansion coefficients used in the inherited 7-divisibility proof:
# for 1<=j<=6, G_j(u)=(a+bu)^j-p_j is a polynomial in u of degree <=6 over F49.
# It suffices here to check the universal coefficient identity at j=k:
# coefficient of u^k in (a+bu)^k is b^k.  Vandermonde for s^j j=1..6 nonzero.
vand = [[pow(s, j, P) for s in range(1, P)] for j in range(1, P)]
def det_mod(M, q):
    n = len(M)
    A = [[v % q for v in row] for row in M]
    ans = 1
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col]), None)
        if piv is None:
            return 0
        if piv != col:
            A[piv], A[col] = A[col], A[piv]
            ans = -ans
        ans = ans * A[col][col] % q
        inv = pow(A[col][col], -1, q)
        for r in range(col + 1, n):
            f = A[r][col] * inv % q
            if f:
                for c in range(col, n):
                    A[r][c] = (A[r][c] - f * A[col][c]) % q
    return ans % q
assert det_mod(vand, P) != 0

out = {
    "field": {"model": "F49=F7[w]/(w^2-3)", "mu8": [list(x) for x in mu8],
              "trace": "Tr(a+bw)=2a", "all_nonsquare_power_checks": True},
    "round28_inherited": {
        "selfadjoint_maps": len(selfadj_all),
        "all_are_phi_A_B": True,
        "nonsingular": len(nonsing),
        "singular_total": 49,
        "singular_nonzero_maps": len(singular_nonzero_map),
        "nonsingularity_criterion_A_notin_Bmu8": True,
        "vandermonde_det_mod7": det_mod(vand, P),
    },
    "directions": {"orthogonality": {str(k): v for k, v in orth.items()},
                   "D": D, "I": [str(x) for x in I],
                   "D_raw_count": len(D_raw), "I_raw_count": len(I_raw)},
}

# ---------------------------------------------------------------------------
# 3. Additive-character matrices and exact modular ranks.
# ---------------------------------------------------------------------------
# q = 1 mod 7 primes; choose any zeta in F_q* with zeta^7=1, zeta!=1.
PRIMES = [29, 43, 71, 113, 127, 197, 211]
ZETA = {}
for q in PRIMES:
    zs = [z for z in range(2, q) if pow(z, 7, q) == 1]
    assert len(zs) == 6 and all(pow(z, 7, q) == 1 and z != 1 for z in zs)
    ZETA[q] = zs[0]

def rank_mod(M, q):
    """Row-rank over F_q, fresh implementation."""
    A = [[v % q for v in row] for row in M]
    nrows, ncols = len(A), len(A[0])
    rank = 0
    for col in range(ncols):
        pivot = None
        for r in range(rank, nrows):
            if A[r][col]:
                pivot = r
                break
        if pivot is None:
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        inv = pow(A[rank][col], -1, q)
        A[rank] = [(v * inv) % q for v in A[rank]]
        for r in range(rank + 1, nrows):
            f = A[r][col]
            if f:
                A[r] = [(A[r][j] - f * A[rank][j]) % q for j in range(ncols)]
        rank += 1
        if rank == nrows:
            break
    return rank

def char_matrix(q, c, S):
    """Rows u in mu8, columns 1 and zeta^(Tr(c*s*u)), s in sorted(S)."""
    z = ZETA[q]
    cols = [[1 for _ in mu8]]
    for s in sorted(S):
        sc = (s % P, 0)
        col = []
        for u in mu8:
            val = tr(fmul(c, fmul(sc, u)))
            col.append(pow(z, val % P, q))
        cols.append(col)
    return [[cols[j][i] for j in range(len(cols))] for i in range(len(mu8))]

# Sanity: scaling c by lambda should just permute rows? Actually columns scale
# s values; rank must be invariant. Check one explicit example via all scalings.
r1_checked = 0
r1_fail = []
for k in (1, 2, 3):
    for S in itertools.combinations(range(1, P), k):
        for q in PRIMES:
            for c in FN:
                rk = rank_mod(char_matrix(q, c, S), q)
                r1_checked += 1
                if rk != k + 1:
                    r1_fail.append([q, c, S, rk])
assert not r1_fail

r2 = {"D": [], "I": []}
r2_checked = 0
for S in itertools.combinations(range(1, P), 4):
    for q in PRIMES:
        for c in FN:
            rk = rank_mod(char_matrix(q, c, S), q)
            r2_checked += 1
            side = "D" if slope(c) in D else "I"
            r2[side].append(rk)
assert set(r2["D"]) == {4}, set(r2["D"])
assert set(r2["I"]) == {5}, set(r2["I"])
assert len(r2["D"]) == len(r2["I"]) == len(PRIMES) * 15 * 24
assert len(PRIMES) == 7 and len(r2["D"]) == 2520

# Independent small check that changing the chosen primitive 7th root
# z -> z^a (a=1..6) does not change the rank distribution for q=29.
zeta_saved = ZETA[29]
root_variants = {}
for a in range(1, 7):
    ZETA[29] = pow(zeta_saved, a, 29)
    variants = set()
    for S in itertools.combinations(range(1, P), 4):
        for c in D_raw[:4] + I_raw[:4]:
            variants.add(rank_mod(char_matrix(29, c, S), 29))
    root_variants[a] = sorted(variants)
ZETA[29] = zeta_saved
assert root_variants[1] == [4, 5]
assert all(v == [4, 5] for v in root_variants.values())

out["rank_modular"] = {
    "primes": PRIMES,
    "primitive_roots_chosen": {str(q): ZETA[q] for q in PRIMES},
    "R1": {"checked": r1_checked, "failures": r1_fail,
           "rank_by_k": {"1": 2, "2": 3, "3": 4}},
    "R2_modular": {"checked": r2_checked,
                    "D_direction_rank_values": sorted(set(r2["D"])),
                    "I_direction_rank_values": sorted(set(r2["I"])),
                    "D_count": len(r2["D"]), "I_count": len(r2["I"])},
    "root_choice_invariance_q29": {str(k): v for k, v in root_variants.items()},
}

# ---------------------------------------------------------------------------
# 4. Seven-point affine-line lemma: all 5040 permutations.
# ---------------------------------------------------------------------------
Dset = set(D)
valid_perms = []
for perm in itertools.permutations(range(P)):
    ok = True
    for x in range(P):
        for y in range(x + 1, P):
            s = ((perm[y] - perm[x]) * pow(y - x, -1, P)) % P
            if s not in Dset:
                ok = False
                break
        if not ok:
            break
    if ok:
        valid_perms.append(tuple(perm))
affine_perms = {tuple((m * x + b) % P for x in range(P)) for m in D for b in range(P)}
assert len(valid_perms) == 28 and set(valid_perms) == affine_perms
assert len(affine_perms) == 28
out["line_lemma"] = {
    "permutations_tested": math.factorial(7),
    "valid_count": len(valid_perms),
    "exactly_affine_slopes_in_D": set(valid_perms) == affine_perms,
    "valid_permutations": [list(p) for p in sorted(valid_perms)],
    "sha256_of_sorted_valid_tables": hashlib.sha256(
        json.dumps([list(p) for p in sorted(valid_perms)], separators=(",", ":")).encode()
    ).hexdigest(),
}

# ---------------------------------------------------------------------------
# 5. Quotient maps Z=pi(mu8), power-sum obstruction, exhaustive cross-check.
# ---------------------------------------------------------------------------
Z_by_direction = {}
Z_all_D_vectors = {}
for m in D:
    c = (1, m)
    Zm = sorted({tr(fmul(c, u)) for u in mu8})
    Z_by_direction[str(m)] = Zm
    assert len(Zm) == 4
    # Every nonzero scalar multiple of c in the same direction, and the
    # orthogonal direction distinction: kernel slope is orth[m], not m, in
    # general.  Verify Z has size4 for every actual c with slope in D.
for c in D_raw:
    Zc = sorted({tr(fmul(c, u)) for u in mu8})
    assert len(Zc) == 4
    Z_all_D_vectors[str(c)] = Zc

B_rows = []
for B in itertools.combinations(range(1, P), 4):
    s1 = sum(B) % P
    s2 = sum(s * s for s in B) % P
    B_rows.append({"B": list(B), "S1": s1, "S2": s2})
assert not any(r["S1"] == 0 and r["S2"] == 0 for r in B_rows)
assert sum(r["S1"] == 0 for r in B_rows) == 3

# Exhaust all (direction c in D representative? and all 24 c vectors),
# 15 B, 7^4 y.  Worker enumerated reps m=1,2,5,6 -> c=(1,m), i.e. kernel
# direction orth[m].  Enumerating all 24 c vectors in D is stronger/clearer.
# For each c, Z is image of pi=Tr(c .); test all tuples y_s (s in B).
strip_solutions = []
configs = 0
for c in D_raw:
    Z = Z_all_D_vectors[str(c)]
    for B in itertools.combinations(range(1, P), 4):
        for y in itertools.product(range(P), repeat=4):
            configs += 1
            first = None
            ok = True
            for z in Z:
                vals = tuple((y[i] + B[i] * z) % P for i in range(4))
                if len(set(vals)) != 4:
                    ok = False
                    break
                fs = frozenset(vals)
                if first is None:
                    first = fs
                elif fs != first:
                    ok = False
                    break
            if ok:
                strip_solutions.append([list(c), list(B), list(y)])
assert strip_solutions == []

# Direct check of the human power-sum contradiction: enumerate all possible
# constant-multiset strips in F7 using P1,P2 necessary conditions (small).
power_sum_survivors = [r for r in B_rows if r["S1"] == 0 and r["S2"] == 0]
assert power_sum_survivors == []

out["quotient"] = {
    "Z_by_c_equal_to_1_m_for_m_in_D": Z_by_direction,
    "Z_size4_for_every_D_vector": True,
    "B_power_sum_rows": B_rows,
    "S1_zero_count": sum(r["S1"] == 0 for r in B_rows),
    "both_zero_rows": power_sum_survivors,
    "exhaustive_strip_crosscheck": {
        "c_count": len(D_raw), "B_count": 15, "y_count": 7 ** 4,
        "configs_tested": configs, "solutions": strip_solutions,
    },
}

(HERE / "independent_results.json").write_text(json.dumps(out, indent=1, sort_keys=True))
print("mu8:", mu8)
print("orthogonality:", orth)
print("D:", D, "I:", I)
print("self-adjoint maps:", len(selfadj_all), "nonsingular:", len(nonsing))
print("R1 checked:", r1_checked, "full; R2 checked:", r2_checked,
      "D ranks", sorted(set(r2["D"])), "I ranks", sorted(set(r2["I"])))
print("line lemma valid:", len(valid_perms), "/", math.factorial(7))
print("Z by c=(1,m),m in D:", Z_by_direction)
print("Z size4 for all", len(Z_all_D_vectors), "D vectors")
print("power-sum rows:", B_rows)
print("strip crosscheck configs:", configs, "solutions:", len(strip_solutions))
print("WROTE", HERE / "independent_results.json")
