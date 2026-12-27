#!/usr/bin/env python3
"""Round29 certificate: no restricted a=28 S0-contained trade.

Scratch only. Self-contained exact finite computations over F49=F7[w]/(w^2-3)
and F_q for primes q=1 mod 7 (cyclotomic reductions). Writes certificate.json
next to this file.
"""
from __future__ import annotations
import hashlib, itertools, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 7

# ---------------- F49 = F7[w]/(w^2-3), w^2=3 ----------------
def add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def mul(x, y):
    a, b = x; c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)
def scale(k, x): return ((k * x[0]) % P, (k * x[1]) % P)
def pw(x, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
def tr(x): return (2 * x[0]) % P          # Tr(a+bw)=2a
ZERO = (0, 0); ONE = (1, 0); W = (0, 1)
assert mul(W, W) == (3, 0)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
assert len(F) == 49 and len(FN) == 48
assert all(pw(x, 48) == ONE for x in FN)
MU8 = sorted([x for x in FN if pw(x, 8) == ONE])
assert len(MU8) == 8
assert all(pw(x, 7) == (x[0], (-x[1]) % P) for x in F)
assert {pw(x, 6) for x in FN} == set(MU8)
# trace bilinear form nondegenerate; Tr(xy)
def bil(x, y): return tr(mul(x, y))

# ---------------- projective directions and orthogonality ----------------
# nonzero vector c=(c0,c1); slope c1/c0 (infinity if c0=0)
def slope(c):
    if c[0] == 0:
        return "inf"
    return (c[1] * pow(c[0], -1, P)) % P
ALL_DIRS = [0, 1, 2, 3, 4, 5, 6, "inf"]
D_DIRS = [1, 2, 5, 6]                          # allowed slopes
I_DIRS = [0, 3, 4, "inf"]                      # forbidden slopes
assert set(D_DIRS) | set(I_DIRS) == set(ALL_DIRS)
assert not (set(D_DIRS) & set(I_DIRS))

# kernel direction of Tr(c .) is the orthogonal projective line c^perp
def kernel_slope(c):
    # d=(1,m) with Tr(c d)=0; or d=(0,1) if c0? solve c0 + c1*m? Tr((c0,c1)(1,m))=2(c0+3 c1 m)
    # careful multiplication: (c0+c1 w)(1+m w)=(c0+3 c1 m, c0 m+c1); trace=2(c0+3c1m)
    if c[0] % P == 0:
        # Tr(c*(0,1))=2*3*c1 !=0, so kernel is horizontal? solve c0+3c1 m=0 with c0=0 -> m=0
        return 0
    # c=(c0,c1), c0!=0; if c1==0 kernel m=inf (d=(0,1))
    if c[1] % P == 0:
        return "inf"
    return (-c[0] * pow(3 * c[1], -1, P)) % P

DIR_REPS = {d: None for d in D_DIRS}
for c in FN:
    sl = slope(c)
    if sl in DIR_REPS:
        DIR_REPS[sl] = c
# choose normalized representative (1,m) for finite slopes in D
for m in D_DIRS:
    DIR_REPS[m] = (1, m)
orth_map = {}
for m in ALL_DIRS:
    c = (1, m) if m != "inf" else (0, 1)
    orth_map[str(m)] = kernel_slope(c)
# check orthogonality is involution on projective directions and preserves D,I
for m in ALL_DIRS:
    ks = orth_map[str(m)]
    c_rev = (1, ks) if ks != "inf" else (0, 1)
    assert kernel_slope(c_rev) == m
    if m in D_DIRS: assert ks in D_DIRS
    else: assert ks in I_DIRS
assert sorted(orth_map[str(m)] for m in D_DIRS) == sorted(D_DIRS)
# raw characters in each direction class
D_raw = [c for c in FN if slope(c) in D_DIRS]
I_raw = [c for c in FN if slope(c) in I_DIRS]
assert len(D_raw) == len(I_raw) == 24

out = {"field": {"model": "F49=F7[w]/(w^2-3)", "mu8": [list(x) for x in MU8],
                 "trace": "Tr(a,b)=2a", "D_slopes": [str(x) for x in D_DIRS],
                 "I_slopes": [str(x) for x in I_DIRS],
                 "orthogonality_on_directions": orth_map,
                 "D_preserved_by_orthogonality": True}}

# ---------------- Lemma 1: seven-point line lemma ----------------
# A 7-subset U of AG(2,7) whose pairwise difference directions all lie in D={1,2,5,6}
# is an affine line of slope in D.  Exhaust all permutations after excluding slope 0/inf.
line_lemma = {"permutations_tested": 0, "valid_count": 0, "valid_all_affine_slope_D": True,
              "valid_permutations": []}
D_set = set(D_DIRS)
for perm in itertools.permutations(range(P)):
    line_lemma["permutations_tested"] += 1
    ok = True
    for x in range(P):
        for y in range(x + 1, P):
            sl = ((perm[y] - perm[x]) * pow(y - x, -1, P)) % P
            if sl not in D_set:
                ok = False; break
        if not ok: break
    if ok:
        line_lemma["valid_permutations"].append(list(perm))
line_lemma["valid_count"] = len(line_lemma["valid_permutations"])
affine = [tuple((m * x + b) % P for x in range(P)) for m in D_DIRS for b in range(P)]
assert set(map(tuple, line_lemma["valid_permutations"])) == set(affine)
assert len(line_lemma["valid_permutations"]) == 28
out["line_lemma"] = line_lemma

# ---------------- Lemma 2: exact modular ranks of character matrices ----------------
# matrix M(c,S) rows u in MU8, columns [1, zeta^{Tr(c*s*u)} for s in S],
# reduced into F_q at a primitive 7th root zeta. Full rank mod q certifies
# full rank over Q(zeta_7) and C (a nonzero minor over Q(zeta_7) cannot reduce to nonzero mod q).
def primitive_root(q):
    n = q - 1; fac = set(); d = 2; m = n
    while d * d <= m:
        while m % d == 0: fac.add(d); m //= d
        d += 1
    if m > 1: fac.add(m)
    for g in range(2, q):
        if all(pow(g, n // p, q) != 1 for p in fac): return g
    raise ValueError

def rank_mod(M, q):
    A = [row[:] for row in M]
    m = len(A); n = len(A[0]); rank = 0; row = 0
    for col in range(n):
        piv = None
        for r in range(row, m):
            if A[r][col] % q: piv = r; break
        if piv is None: continue
        A[row], A[piv] = A[piv], A[row]
        inv = pow(A[row][col], -1, q)
        A[row] = [(v * inv) % q for v in A[row]]
        for r in range(row + 1, m):
            f = A[r][col] % q
            if f:
                A[r] = [(A[r][c] - f * A[row][c]) % q for c in range(n)]
        rank += 1; row += 1
        if row == m: break
    return rank

PRIMES = [29, 43, 71, 113]
ZETA = {}
for q in PRIMES:
    g = primitive_root(q)
    z = pow(g, (q - 1) // 7, q)
    assert pow(z, 7, q) == 1 and z != 1
    ZETA[q] = z

def char_matrix(q, c, S):
    z = ZETA[q]
    cols = [[1] * 8]
    for s in S:
        col = []
        for u in MU8:
            x = mul(c, mul((s, 0), u))
            col.append(pow(z, tr(x), q))
        cols.append(col)
    return [[cols[j][i] for j in range(len(cols))] for i in range(8)]

rank_info = {"primes": PRIMES, "small_S_independent": {}, "size4_by_character_direction": {}}
# (a) all c != 0, all S of size <= 3: full rank |S|+1 over every prime
checked_small = 0
for k in range(1, 4):
    for B in itertools.combinations(range(1, 7), k):
        for q in PRIMES:
            for c in FN:
                rk = rank_mod(char_matrix(q, c, B), q)
                assert rk == k + 1, (q, c, B, rk)
                checked_small += 1
rank_info["small_S_independent"] = {
    "claim": "for every c in F49*, every S subset F7* with |S|<=3: functions 1 and u->zeta^{Tr(c s u)} on mu8 are linearly independent",
    "matrices_checked": checked_small, "all_full_rank": True}
# (b) size4 columns: for c direction in D rank 4 always; for c direction in I rank 5 always
full_I = 0; dep_D = 0; total4 = 0
for B in itertools.combinations(range(1, 7), 4):
    for q in PRIMES:
        for c in FN:
            rk = rank_mod(char_matrix(q, c, B), q)
            total4 += 1
            if slope(c) in D_DIRS:
                assert rk == 4, (q, c, B, rk)
                dep_D += 1
            else:
                assert rk == 5, (q, c, B, rk)
                full_I += 1
assert total4 == len(PRIMES) * 48 * 15
rank_info["size4_by_character_direction"] = {
    "matrices_checked": total4,
    "rank4_cases_c_direction_in_D": dep_D,
    "rank5_cases_c_direction_in_I": full_I,
    "monotone_bound_used": True}
out["rank_lemmas"] = rank_info

# ---------------- Lemma 3: quotient/strip obstruction ----------------
Z_by_c = {}
for m in D_DIRS:
    c = (1, m)
    Z = sorted(set(tr(mul(c, u)) for u in MU8))
    Z_by_c[str(c)] = Z
    assert len(Z) == 4, (c, Z)
# direct exhaustive strip enumeration: y_s in F7^4 arbitrary (not assuming distinct A_s)
strip_solutions = []
for m in D_DIRS:
    c = (1, m)
    Z = Z_by_c[str(c)]
    for B in itertools.combinations(range(1, 7), 4):
        for y in itertools.product(range(P), repeat=4):
            Y0 = None; ok = True
            for z in Z:
                vals = [(y[i] + B[i] * z) % P for i in range(4)]
                if len(set(vals)) < 4: ok = False; break
                if Y0 is None: Y0 = frozenset(vals)
                elif frozenset(vals) != Y0: ok = False; break
            if ok: strip_solutions.append({"c": list(c), "B": B, "y": y, "Y": sorted(Y0)})
assert len(strip_solutions) == 0
# power-sum obstruction: any strip solution would imply S1=S2=0 for B
s1s2 = []
for B in itertools.combinations(range(1, 7), 4):
    s1 = sum(B) % P; s2 = sum(b * b for b in B) % P
    s1s2.append({"B": list(B), "sum_s": s1, "sum_s2": s2})
assert not any(r["sum_s"] == 0 and r["sum_s2"] == 0 for r in s1s2)
assert sum(1 for r in s1s2 if r["sum_s"] == 0) == 3
out["strip_obstruction"] = {
    "Z_by_character": Z_by_c,
    "Z_sizes": {k: len(v) for k, v in Z_by_c.items()},
    "exhaustive_configs_tested": 4 * 15 * 7 ** 4,
    "strip_solutions": strip_solutions,
    "power_sum_rows": s1s2,
    "no_B_with_sum_s_and_sum_s2_zero": True}

# ---------------- exploratory moment RREF summary (not used in main proof) ----------------
def lucas(n, k):
    from math import comb
    res = 1
    while n or k:
        ni, ki = n % P, k % P
        if ki > ni: return 0
        res = res * comb(ni, ki) % P
        n //= P; k //= P
    return res

def moment_RREF(JMAX=48):
    # variables M_{r,c}, r=0..48, c=0..5
    VARS = [(r, c) for r in range(49) for c in range(6)]
    def var_of(aexp, c):
        if aexp == 0: r = 0
        else:
            r = aexp % 48
            if r == 0: r = 48
        return (r, c % 6)
    piv = {}
    def add_row(r):
        while r:
            col = min(r)
            if col in piv:
                f = r[col]
                for c2, v2 in piv[col].items():
                    nv = (r.get(c2, 0) - f * v2) % P
                    if nv: r[c2] = nv
                    elif c2 in r: del r[c2]
            else:
                inv = pow(r[col], -1, P)
                r = {c2: (v2 * inv) % P for c2, v2 in r.items()}
                # eliminate from existing pivots
                for pcol, prow in list(piv.items()):
                    if col in prow:
                        f = prow[col]
                        new = dict(prow)
                        for c2, v2 in r.items():
                            nv = (new.get(c2, 0) - f * v2) % P
                            if nv: new[c2] = nv
                            elif c2 in new: del new[c2]
                        piv[pcol] = new
                piv[col] = r
                break
    for j in range(1, JMAX + 1):
        for rho in range(1, 8):
            row = {}
            for k in range(rho, j + 1, 8):
                coef = lucas(j, k)
                if coef == 0: continue
                v = var_of(j - k, k)
                row[v] = (row.get(v, 0) + coef) % P
                if row[v] == 0: del row[v]
            if row: add_row(row)
    forced = sorted(col for col, row in piv.items() if len(row) == 1)
    return len(piv), len(VARS) - len(piv), forced
mrank, mnull, mforced = moment_RREF(48)
assert mrank == 168 and mnull == 126
# forced zero moments used as sanity: M_{1,c}=0 and M_{7,c}=0 all c
for c in range(6):
    assert (1, c) in mforced and (7, c) in mforced
out["moment_linear_relaxation"] = {
    "variables": "M_{r,c}=sum_i a_i^r b_i^c, r=0..48, c mod 6",
    "equations": "(j,rho=1..7) coefficients of u^rho in sum_i(a_i+b_i u)^j - p_j(T) mod (u^8-1), j=1..48",
    "rank": mrank, "nullity": mnull, "forced_zero_count": len(mforced),
    "M_1c_zero_all_c": True, "M_7c_zero_all_c": True,
    "note": "linear relaxation alone does NOT contradict a=28; it is superseded by the Fourier/geometry proof"}

# hash of certificate script/output summary
out["verdict"] = "restricted a=28 S0-contained trade does not exist (a=7,14,21 also excluded by the same |B|<=3 Fourier rank step)"
out["artifact_sha256"] = None
(HERE / "certificate.json").write_text(json.dumps(out, indent=1, sort_keys=True, default=str))
print("mu8", MU8)
print("orthogonality D/I:", orth_map)
print("line lemma valid:", line_lemma["valid_count"], "of", line_lemma["permutations_tested"])
print("small S rank checks:", checked_small, "all full")
print("size4 rank checks:", total4, "I full", full_I, "D dep", dep_D)
print("Z by c:", Z_by_c)
print("strip solutions:", len(strip_solutions), "configs", 4 * 15 * 7 ** 4)
print("moment rank/nullity/forced:", mrank, mnull, len(mforced))
print("VERDICT:", out["verdict"])
