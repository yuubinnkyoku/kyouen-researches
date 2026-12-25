#!/usr/bin/env python3
"""esq_square_aut_verify.py -- E_m x E_m (m>=3, m!=4) Aut complete classification verifier.

Theorems verified (see kit README for full statements and proofs):
  XMIN-ODD   : odd m>=3 : min words of E_m x E_m = m^2 cross words w_ab, weight 2(m-1).
  XMIN-EVEN  : even m>=6: min words = m(m-1) pair words, weight 2m.
  SQAUT      : m>=3, m!=4: Aut(E_m x E_m) = (S_m x S_m) :|: C_2, order 2(m!)^2,
               and every automorphism is grid-form or transpose-form.
  TRANS-CYC  : transpose-form pi has full m^2-cycle only for m=2.
  SQ-NOCYC   : E_m x E_m is non-cyclic for all m>=3 (m=2 cyclic, m=4 = AGL(4,2), K3254).

Finite anchors are exhaustive and deterministic; universal claims rest on the
proofs in README (closed-form weight analysis + clique-structure bounds +
kernel-triviality via incidence patterns), anchored here by exhaustive checks.

stdlib only. Byte-identical across reruns except meta.elapsed_sec.
"""
import itertools
import json
import math
import sys
import time
from collections import Counter

T0 = time.time()
CHECKS = []


def check(name, ok, data):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", "data": data})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {json.dumps(data, sort_keys=True, ensure_ascii=False)}", flush=True)


# ---------- core constructions ----------

def even_words(k):
    return [u for u in range(1 << k) if bin(u).count("1") % 2 == 0]


def build_C(m, n):
    """E_m x E_n as a set of mn-bit ints. Point (i,j) = bit i*n+j."""
    Us = even_words(m)
    Vs = even_words(n)
    colmask = [sum(1 << (i * n + j) for i in range(m)) for j in range(n)]
    C = set()
    for u in Us:
        rowpart = 0
        for i in range(m):
            if (u >> i) & 1:
                rowpart ^= ((1 << n) - 1) << (i * n)
        for v in Vs:
            w = rowpart
            for j in range(n):
                if (v >> j) & 1:
                    w ^= colmask[j]
            C.add(w)
    return C


def weight(w):
    return bin(w).count("1")


def inter(a, b):
    return bin(a & b).count("1")


def formula_hist(m, n):
    """Weight multiset from reps: wt(u (x)1 + 1(x)v) = |u|n + |v|m - 2|u||v|,
    reps modulo the (u+1_m, v+1_n) ambiguity (both-even only)."""
    cnt = Counter()
    seen = set()
    for u in even_words(m):
        for v in even_words(n):
            if (u, v) in seen:
                continue
            x, y = bin(u).count("1"), bin(v).count("1")
            cnt[x * n + y * m - 2 * x * y] += 1
            u2, v2 = u ^ ((1 << m) - 1), v ^ ((1 << n) - 1)
            if m % 2 == 0 and n % 2 == 0:
                seen.add((u2, v2))
    return cnt


def cross_words(m):
    """w_ab = e_a (x)1 + 1(x) e_b ; support = row a  union col b minus point (a,b)."""
    colmask = [sum(1 << (i * m + j) for i in range(m)) for j in range(m)]
    rowm = [((1 << m) - 1) << (a * m) for a in range(m)]
    return [rowm[a] ^ colmask[b] for a in range(m) for b in range(m)]


def pair_words(m):
    colmask = [sum(1 << (i * m + j) for i in range(m)) for j in range(m)]
    rows = [(((1 << m) - 1) << (i * m)) ^ (((1 << m) - 1) << (i2 * m))
            for i in range(m) for i2 in range(i + 1, m)]
    cols = [colmask[j] ^ colmask[j2] for j in range(m) for j2 in range(j + 1, m)]
    return rows + cols


def apply_perm(w_int, p):
    out = 0
    for k in range(len(p)):
        if (w_int >> k) & 1:
            out |= 1 << p[k]
    return out


def perm_order(p):
    n = len(p)
    seen = [False] * n
    lcm = 1
    for i in range(n):
        if seen[i]:
            continue
        L = 0
        j = i
        while not seen[j]:
            seen[j] = True
            j = p[j]
            L += 1
        lcm = lcm * L // math.gcd(lcm, L)
    return lcm


def grid_perm(m, sig, tau):
    """(i,j) -> (sig(i), tau(j)); point index i*m+j."""
    return [sig[i] * m + tau[j] for i in range(m) for j in range(m)]


def transpose_perm(m, sig, tau):
    """(i,j) -> (tau(j), sig(i)); transpose-form."""
    return [tau[j] * m + sig[i] for i in range(m) for j in range(m)]


def basis_words(m, n):
    colmask = [sum(1 << (i * n + j) for i in range(m)) for j in range(n)]
    B = []
    for i in range(m):
        for j in range(i + 1, m):
            B.append((((1 << n) - 1) << (i * n)) ^ (((1 << n) - 1) << (j * n)))
    for i in range(n):
        for j in range(i + 1, n):
            B.append(colmask[i] ^ colmask[j])
    return B


def preserves(C, B, p):
    return all(apply_perm(w, p) in C for w in B)


# ---------- XMIN-ODD ----------

for m in (3, 5, 7, 9):
    C = build_C(m, m)
    h = Counter(weight(w) for w in C)
    f = formula_hist(m, m)
    wmin = min(w for w in h if w > 0)
    cw = cross_words(m)
    cls = {w for w in C if weight(w) == wmin}
    ok = (len(C) == 2 ** (2 * m - 2) and wmin == 2 * (m - 1)
          and len(cls) == m * m and set(cw) == cls and h == f)
    data = {"dim": 2 * m - 2, "|C|": len(C), "min_weight": wmin,
            "min_class_size": len(cls), "class_equals_cross": set(cw) == cls,
            "hist_matches_formula": h == f,
            "hist": {str(k): v for k, v in sorted(h.items())}}
    check(f"xmin_odd_m{m}", ok, data)

# ---------- XMIN-EVEN ----------

for m in (6, 8, 10):
    C = build_C(m, m)
    h = Counter(weight(w) for w in C)
    f = formula_hist(m, m)
    wmin = min(w for w in h if w > 0)
    pw = pair_words(m)
    cls = {w for w in C if weight(w) == wmin}
    ok = (len(C) == 2 ** (2 * m - 3) and wmin == 2 * m
          and len(cls) == m * (m - 1) and set(pw) == cls and h == f)
    data = {"dim": 2 * m - 3, "|C|": len(C), "min_weight": wmin,
            "min_class_size": len(cls), "class_equals_pairs": set(pw) == cls,
            "hist_matches_formula": h == f,
            "hist": {str(k): v for k, v in sorted(h.items())}}
    check(f"xmin_even_m{m}", ok, data)

# ---------- m=4 anchor (K3254 regression) ----------

C44 = build_C(4, 4)
h44 = Counter(weight(w) for w in C44)
# RM(1,4) via affine functions on F_2^4 with (i,j) in Z_4 x Z_4 relabeled F_2^2 x F_2^2
rm = set()
for a in itertools.product((0, 1), repeat=4):
    for b in (0, 1):
        w = 0
        for i in range(4):
            for j in range(4):
                x = (i & 1) | ((i >> 1) << 2)  # F_2^2 point (i&1, i>>1) as index bit layout
                y = (j & 1) | ((j >> 1) << 2)
                val = (a[0] & (x & 1)) ^ ((a[1] & ((x >> 1) & 1)) << 0) ^ \
                      ((a[2] & (y & 1)) << 0) ^ ((a[3] & ((y >> 1) & 1)) << 0) ^ b
                # linear functional a . (x,y) with coords: x1,x2,y1,y2
                val = ((a[0] & (i & 1)) ^ (a[1] & ((i >> 1) & 1)) ^
                       (a[2] & (j & 1)) ^ (a[3] & ((j >> 1) & 1)) ^ b)
                if val:
                    w |= 1 << (i * 4 + j)
        rm.add(w)
check("m4_rm14_anchor", C44 == rm and h44 == {0: 1, 8: 30, 16: 1} and len(C44) == 32,
      {"C_equals_RM14": C44 == rm, "dim": 5, "|C|": len(C44),
       "hist": {str(k): v for k, v in sorted(h44.items())},
       "note": "Aut = AGL(4,2) (order 322560) is K3254 (exhaustive), regression only here"})

# ---------- rook structure (odd route) ----------

for m in (3, 5, 7):
    cw = cross_words(m)
    V = m * m
    adj = [[j != i and inter(cw[i], cw[j]) == m - 2 for j in range(V)] for i in range(V)]
    # max cliques (size m)
    cliques = set()
    for v in range(V):
        nb = [u for u in range(V) if adj[v][u]]
        for sub in itertools.combinations(nb, m - 1):
            if all(adj[x][y] for x in sub for y in sub if x != y):
                cliques.add(tuple(sorted((v,) + sub)))
    cl = sorted(cliques)
    N = len(cl)
    rel = [[len(set(cl[i]) & set(cl[j])) if i != j else m for j in range(N)] for i in range(N)]
    fams = []
    for sub in itertools.combinations(range(N), m):
        okd = all(rel[a][b] == 0 for a in sub for b in sub if a != b)
        if okd:
            pts = set().union(*(set(cl[s]) for s in sub))
            if len(pts) == V:
                fams.append(sub)
    # each word in exactly 2 max cliques
    in2 = all(sum(1 for c in cl if w in c) == 2 for w in range(V))
    # point-incidence patterns distinct (kernel triviality)
    pats = set()
    for p in range(m * m):
        pat = frozenset(k for k in range(V) if (cw[k] >> p) & 1)
        pats.add(pat)
    ok = (N == 2 * m and len(fams) == 2 and in2 and len(pats) == m * m
          and sorted(set(rel[i][j] for i in range(N) for j in range(N) if i != j)) == [0, 1])
    check(f"rook_structure_m{m}", ok,
          {"max_cliques": N, "families": len(fams), "each_word_in_2_cliques": in2,
           "distinct_point_patterns": len(pats), "clique_inter_values": [0, 1]})

# ---------- pair structure (even route) ----------

def lk_aut_backtrack(m):
    """aut(L(K_m)) by DFS with adjacency consistency (m<=6)."""
    verts = [(i, j) for i in range(m) for j in range(i + 1, m)]
    V = len(verts)
    adj = [0] * V
    for a, (i, j) in enumerate(verts):
        for b, (k, l) in enumerate(verts):
            if a != b and (i in (k, l) or j in (k, l)):
                adj[a] |= 1 << b
    cnt = 0
    perm = [-1] * V
    used = [False] * V

    def bt(pos):
        nonlocal cnt
        if pos == V:
            cnt += 1
            return
        for v in range(V):
            if used[v]:
                continue
                # noqa
            ok = True
            for u in range(pos):
                if ((adj[u] >> pos) & 1) != ((adj[perm[u]] >> v) & 1):
                    ok = False
                    break
            if not ok:
                continue
            perm[pos] = v
            used[v] = True
            bt(pos + 1)
            used[v] = False
            perm[pos] = -1
    bt(0)
    return cnt


for mm in (3, 5, 6):
    a = lk_aut_backtrack(mm)
    check(f"lk_aut_m{mm}", a == math.factorial(mm),
          {"aut_LK": a, "expected": math.factorial(mm),
           "note": "Whitney aut(L(K_m)) = S_m; exhaustive DFS"})

for m in (6, 8):
    pw = pair_words(m)
    half = m * (m - 1) // 2
    rows = pw[:half]
    cols = pw[half:]
    # within-family intersections in {0, m}; cross-family constant 4
    within = sorted(set(inter(rows[i], rows[j]) for i in range(half) for j in range(i + 1, half)))
    cross = sorted(set(inter(rows[i], cols[j]) for i in range(half) for j in range(half)))
    # L(K_m) max cliques = m stars (size m-1), each vertex in exactly 2
    verts = [(i, j) for i in range(m) for j in range(i + 1, m)]
    V = len(verts)
    adj = [[False] * V for _ in range(V)]
    for a, (i, j) in enumerate(verts):
        for b, (k, l) in enumerate(verts):
            if a != b and (i in (k, l) or j in (k, l)):
                adj[a][b] = True
    cliques = set()
    for v in range(V):
        nb = [u for u in range(V) if adj[v][u]]
        for sub in itertools.combinations(nb, m - 2):
            if all(adj[x][y] for x in sub for y in sub if x != y):
                cliques.add(tuple(sorted((v,) + sub)))
    cl = sorted(cliques)
    in2 = all(sum(1 for c in cl if w in c) == 2 for w in range(V))
    # point-incidence patterns distinct
    pats = set()
    for p in range(m * m):
        pat = frozenset(k for k in range(V * 2) if (pw[k] >> p) & 1)
        pats.add(pat)
    ok = (within == [0, m] and cross == [4] and len(cl) == m
          and all(len(c) == m - 1 for c in cl) and in2 and len(pats) == m * m)
    check(f"pair_structure_m{m}", ok,
          {"within_family_inter": within, "cross_family_inter": cross,
           "lk_max_cliques": len(cl), "clique_size": m - 1, "each_vertex_in_2": in2,
           "distinct_point_patterns": len(pats)})

# ---------- realization + SQAUT anchors ----------

# m=3: S_9 exhaustive
C33 = build_C(3, 3)
B33 = basis_words(3, 3)
auts33 = []
for p in itertools.permutations(range(9)):
    if preserves(C33, B33, list(p)):
        auts33.append(list(p))
n9 = sum(1 for p in auts33 if perm_order(p) == 9)
ords33 = Counter(perm_order(p) for p in auts33)
check("s9_exhaustive_m3", len(auts33) == 72 and n9 == 0,
      {"aut_count": len(auts33), "expected": 72, "full_9_cycles": n9,
       "order_hist": {str(k): v for k, v in sorted(ords33.items())},
       "note": "K3223 anchor: Aut(E_3xE_3)=72, 9-cycle 0"})

# m=5: full realization 28800, distinct, orders
C55 = build_C(5, 5)
B55 = basis_words(5, 5)
perms55 = []
for sig in itertools.permutations(range(5)):
    for tau in itertools.permutations(range(5)):
        perms55.append(("g", grid_perm(5, list(sig), list(tau))))
        perms55.append(("t", transpose_perm(5, list(sig), list(tau))))
distinct = len({tuple(p) for _, p in perms55}) == len(perms55)
allok = all(preserves(C55, B55, p) for _, p in perms55)
ords55 = Counter(perm_order(p) for _, p in perms55)
n25 = sum(1 for _, p in perms55 if perm_order(p) == 25)
expected_hist = {1: 1, 2: 795, 3: 440, 4: 5460, 5: 624, 6: 5640, 8: 3600,
                 10: 4080, 12: 4800, 15: 960, 20: 1440, 30: 960}
check("realization_m5", len(perms55) == 28800 and distinct and allok
      and dict(ords55) == expected_hist and n25 == 0,
      {"n": len(perms55), "distinct": distinct, "all_preserve_C": allok,
       "order_hist_matches": dict(ords55) == expected_hist,
       "full_25_cycles": n25,
       "order_hist": {str(k): v for k, v in sorted(ords55.items())}})

# m=6,7: deterministic samples (first 3000 grid + 3000 transpose in enumeration order)
for m in (6, 7):
    C = build_C(m, m)
    B = basis_words(m, m)
    samp = []
    cnt = 0
    for sig in itertools.permutations(range(m)):
        for tau in itertools.permutations(range(m)):
            samp.append(grid_perm(m, list(sig), list(tau)))
            cnt += 1
            if cnt >= 3000:
                break
        if cnt >= 3000:
            break
    cnt = 0
    for sig in itertools.permutations(range(m)):
        for tau in itertools.permutations(range(m)):
            samp.append(transpose_perm(m, list(sig), list(tau)))
            cnt += 1
            if cnt >= 3000:
                break
        if cnt >= 3000:
            break
    ok = all(preserves(C, B, p) for p in samp) and len({tuple(p) for p in samp}) == len(samp)
    check(f"realization_sample_m{m}", ok,
          {"n_sample": len(samp), "all_preserve_C": ok,
           "note": "first 6000 in enumeration order; membership is universal-proven"})

# ---------- TRANS-CYC / GRID-CYC ----------

for m in (2, 3, 4, 5):
    tcnt = 0
    gcnt = 0
    for sig in itertools.permutations(range(m)):
        for tau in itertools.permutations(range(m)):
            p = transpose_perm(m, list(sig), list(tau))
            if perm_order(p) == m * m:
                tcnt += 1
            g = grid_perm(m, list(sig), list(tau))
            if perm_order(g) == m * m:
                gcnt += 1
    if m == 2:
        ok = tcnt == 2 and gcnt == 0  # m=2: transpose gives 4-cycles (E_2xE_2 cyclic, K3225)
    else:
        ok = tcnt == 0 and gcnt == 0
    check(f"trans_cyc_m{m}", ok,
          {"transpose_full_cycles": tcnt, "grid_full_cycles": gcnt,
           "expected": {"2": (2, 0)}.get(str(m), (0, 0))})

# grid sample m=6
gcnt = 0
scnt = 0
for sig in itertools.permutations(range(6)):
    for tau in itertools.permutations(range(6)):
        if perm_order(grid_perm(6, list(sig), list(tau))) == 36:
            gcnt += 1
        scnt += 1
        if scnt >= 5000:
            break
    if scnt >= 5000:
        break
check("grid_cyc_sample_m6", gcnt == 0,
      {"n_sample": scnt, "full_36_cycles": gcnt})

# ---------- summary ----------

elapsed = time.time() - T0
allpass = all(c["status"] == "PASS" for c in CHECKS)
result = {
    "meta": {
        "kit": "esq-square-aut-1035z-20261225",
        "script": "esq_square_aut_verify.py",
        "python": sys.version.split()[0],
        "n_checks": len(CHECKS),
        "all_pass": allpass,
        "elapsed_sec": round(elapsed, 3),
        "deterministic": "stdlib only, fixed enumeration orders; rerun byte-identical except elapsed_sec",
    },
    "checks": CHECKS,
}
with open(sys.argv[1] if len(sys.argv) > 1 else "esq_square_aut_verify.json", "w") as f:
    json.dump(result, f, indent=2, sort_keys=False, ensure_ascii=False)
    f.write("\n")
print(f"ALL {'PASS' if allpass else 'FAIL'} ({len(CHECKS)} checks, {elapsed:.1f}s)")
sys.exit(0 if allpass else 1)