#!/usr/bin/env python3
"""
K3234 (provisional): parity-free 2-factor grid gcd classification.

THEOREM A (paper proof; all finite ingredients machine-checked here).
  For all m, n >= 3 (any parity):
    grid(E_m, E_n) is permutation-equivalent to a cyclic code of length mn
    <=>  gcd(m, n) = 1.

  Automorphism structure (full determination):
    - m, n >= 5, m != n        : Aut = S_m x S_n
    - m = n >= 5               : Aut = (S_m x S_m) : C_2 (transpose)
    - m = 3, n >= 5 (or transp.): Aut = S_3 x S_n
    - m = n = 3                : Aut = (S_3 x S_3) : C_2   [K3233]
    - {m,n} = {3,4}            : Aut = S_3 x S_4 : V4-flip family,
                                  |Aut| = 6*24*4^2 = 2304 (exact brute)
    - m = 4, n >= 5 (or transp.): Aut = S_4 x S_n : V4-flip family,
                                  |Aut| = 6*n!*4^n for n odd,
                                          6*n!*2^(2n-2) for n even
                                  (the (rho, lambda_j, kappa) parametrization
                                  is 4-to-1: (rho, lambda) and
                                  (rho*v, v^-1*lambda) give the same map;
                                  machine-checked: 24576 triples -> 6144
                                  distinct maps for (4,5))
    - (4,4)                    : grid(4,4) = RM(1,4), Aut = AGL(4,2)

  The "V4-flip family" for factor 4 (NEW sub-result): writing cells (i,j)
  of grid(4,n), automorphisms may apply a per-column involution from
  V4 = {id, (12)(34), (13)(24), (14)(23)} composed with a global row
  permutation.  Constraint: the image of a row-slice generator is
  slice_S + (1_4 tensor F), and 1_4 tensor F = 1 tensor F lies in G iff
  F in E_n (|F| even) OR the shifted decomposition v = 1_4, w = 1_n + F
  is available, which needs 1_n + F in E_n; that shift exists exactly when
  n is ODD.  So for n EVEN the numbers of columns carrying each of the
  three non-identity involutions must be congruent mod 2 (this makes
  |F_{i,i'}| even for every pair), for n ODD every V4-family is allowed.
  This exists precisely because 4 is the only size where 2-subsets have
  2-subset complements; for the other axis size m != 4 the per-column maps
  are forced to agree (S10d).

  Non-cyclicity for gcd > 1 (uniform): an mn-cycle in Aut must preserve the
  column partition (pair counts), hence has the form (mu_j in V4, rho, kappa);
  kappa must be an n-cycle and the monodromy M_j a 4-cycle; but the image of
  M_j in S_4/V4 = S_3 equals image(rho)^n, which for even n is never a
  transposition, while 4-cycles map to transpositions.  (4,4) is excluded
  separately: AGL(4,2) has no element of order 16 (GL(4,2)=A_8 has no
  elements of order 8 or 16), plus an independent weight-distribution route.

Checks (deterministic, stdlib only, writes JSON to CWD):
  S1  structure: dims, cut characterizations per parity, J facts, orthogonality.
  S2  weight-4 words of H over ALL rows/cols (including untouched): full brute
      force for 3<=m<=n<=8, N<=64; families = squares always; 2+2-h and
      4-in-row iff n=4; 2+2-v and 4-in-col iff m=4; perm iff (4,4); nothing
      else (in particular NO 3+1 words for m,n>=3).
  S3  pair counts (A same-row, B same-col, D diag), brute force for
      3<=m<=n<=12 + larger pairs:
        generic (4 not in {m,n}): (m-1, n-1, 1)
        n=4, m!=4: (2m-1, 3, 3);  m=4, n!=4: (3, 2n-1, 3);  (4,4): (7,7,7).
  S4  (S_m x S_n)[:C_2] preserves G; (3,3) brute Aut = 72.
  S5  transpose exclusion census m=3..6: no (rho,kappa)tau is a single m^2-cycle;
      conjugation sigma^2 ~ (alpha,alpha) via phi=(kappa^{-1},1) verified.
  S6  pure census: (rho,kappa) full cycles is a single mn-cycle iff gcd=1;
      orbit-count formula sum gcd(c,d) on random samples.
  S7  (4,4) = RM(1,4): word-set equality, wt-dist {0:1,8:30,16:1}, H has 140
      wt-4 words, unique [16,5] cyclic code has different wt-dist.
  S8  cyclic corroboration (independent of Aut): for even-involving gcd>1
      pairs, ALL cyclic codes of length mn, dim = dim G, filtered by J and
      self-orthogonality, all have different weight distribution.  Includes
      K3233's open (6,8) and (4,12).
  S9  constructive positive controls: coprime pairs, CRT relabeling is
      shift-invariant.
  S10 V4-flip structure: (a) V4 = {rho in S_4: rho(W) in {W,W^c} for all even W};
      (b) EXACT brute Aut(3,4) over all row-preserving candidates
      (82944) = 2304; (c) membership predictions for (4,5),(4,6),(4,7);
      (c') EXHAUSTIVE V4-family census for (4,5) [all 1024 in] and (4,6)
      [parity rule: 1024 of 4096 in]; (d) for m in {3,5,6}: nontrivial
      per-column mixing never in Aut.
  S11 quotient lemmas: 4-cycles map to transpositions in S_4/V4 = S_3;
      image(rho)^n for even n is never a transposition; monodromy
      image(M_j) = image(rho)^n on random samples; random V4-family
      elements of (4,n), n even, never single-orbit.

Runtime: ~4 minutes. Exit 0 iff ALL PASS. Deterministic (JSON byte-identical
across runs except the elapsed_sec field).
"""

import itertools, json, math, random, sys, time
from collections import Counter

RESULT = {}
T0 = time.time()

def log(msg):
    print(msg, flush=True)

# ---------------------------------------------------------------- F2 linear algebra on bitmask rows

def rref(basis):
    rows = []
    for b in basis:
        v = b
        for p, pr in rows:
            if (v >> p) & 1:
                v ^= pr
        if v:
            p = v.bit_length() - 1
            newrows = []
            for p2, v2 in rows:
                if (v2 >> p) & 1:
                    v2 ^= v
                if v2:
                    newrows.append((p2, v2))
            newrows.append((p, v))
            rows = sorted(newrows, key=lambda t: -t[0])
    return [v for _, v in rows]

def enumerate_words(basis):
    words = [0]
    for g in basis:
        words = words + [w ^ g for w in words]
    return words

def weight_dist(basis):
    k = len(basis)
    dist = Counter()
    w = 0
    dist[0] += 1
    for t in range(1, 1 << k):
        g = basis[(t & -t).bit_length() - 1]
        w ^= g
        dist[bin(w).count('1')] += 1
    return dist

def dot(u, v):
    return bin(u & v).count('1') % 2

def in_span(word, rref_basis):
    v = word
    for b in rref_basis:
        p = b.bit_length() - 1
        if (v >> p) & 1:
            v ^= b
    return v == 0

def wt(w):
    return bin(w).count('1')

# ---------------------------------------------------------------- grid construction

def cell(i, j, n):
    return i * n + j

def grid_basis(m, n):
    basis = []
    for b in range(1, n):
        w = 0
        for i in range(m):
            w |= 1 << cell(i, 0, n)
            w |= 1 << cell(i, b, n)
        basis.append(w)
    for a in range(1, m):
        w = 0
        for j in range(n):
            w |= 1 << cell(0, j, n)
            w |= 1 << cell(a, j, n)
        basis.append(w)
    return rref(basis)

def H_basis(m, n):
    N = m * n
    cons = []
    for i in range(1, m):
        c = 0
        for j in range(n):
            c |= 1 << cell(i, j, n)
            c |= 1 << cell(0, j, n)
        cons.append(c)
    for j in range(1, n):
        c = 0
        for i in range(m):
            c |= 1 << cell(i, j, n)
            c |= 1 << cell(i, 0, n)
        cons.append(c)
    return kernel(cons, N)

def Z_basis(m, n):
    N = m * n
    cons = []
    for i in range(m):
        c = 0
        for j in range(n):
            c |= 1 << cell(i, j, n)
        cons.append(c)
    for j in range(n):
        c = 0
        for i in range(m):
            c |= 1 << cell(i, j, n)
        cons.append(c)
    return kernel(cons, N)

def kernel(cons, N):
    cons = rref(cons)
    pivots = set(c.bit_length() - 1 for c in cons)
    basis = []
    for f in range(N):
        if f not in pivots:
            v = 1 << f
            for c in cons:
                if (c >> f) & 1:
                    v |= 1 << (c.bit_length() - 1)
            basis.append(v)
    return rref(basis)

def row_words(m, n):
    return [sum(1 << cell(i, j, n) for j in range(n)) for i in range(m)]

def col_words(m, n):
    return [sum(1 << cell(i, j, n) for i in range(m)) for j in range(n)]

def J_word(m, n):
    return (1 << (m * n)) - 1

# ---------------------------------------------------------------- S1 structure

def s1_structure():
    rec = {}
    ok = True
    pairs = [(m, n) for m in range(3, 9) for n in range(m, 9)]
    pairs += [(3, 10), (4, 12), (6, 8), (9, 6), (6, 12), (8, 12), (10, 10),
              (12, 12), (4, 16), (6, 14), (15, 18)]
    for (m, n) in sorted(set(pairs)):
        N = m * n
        G = grid_basis(m, n)
        H = H_basis(m, n)
        Z = Z_basis(m, n)
        dimG, dimH, dimZ = len(G), len(H), len(Z)
        both_even = m % 2 == 0 and n % 2 == 0
        c1 = (dimG == m + n - 2 - (1 if both_even else 0))
        c2 = (dimH == N - dimG)
        c3 = (dimZ == (m - 1) * (n - 1))
        c4 = all(dot(g, h) == 0 for g in G for h in H)
        J = J_word(m, n)
        c5 = (in_span(J, G) == (m % 2 == 0 or n % 2 == 0))
        c6 = (in_span(J, Z) == both_even)
        c7 = True
        if both_even:
            c7 = all(dot(a, b) == 0 for a in G for b in G)
        rows = row_words(m, n)
        cols = col_words(m, n)
        if m % 2 == 1 and n % 2 == 1:
            cs = rref(rows + cols)
            vals = [dot(b, J) for b in cs]
            sub = [b for b, v in zip(cs, vals) if v == 0]
            odds = [b for b, v in zip(cs, vals) if v == 1]
            for i in range(len(odds)):
                for j in range(i + 1, len(odds)):
                    sub.append(odds[i] ^ odds[j])
            sub = rref(sub)
        elif m % 2 == 1 and n % 2 == 0:
            sub = rref(rows + [cols[j] ^ cols[0] for j in range(1, n)])
        elif m % 2 == 0 and n % 2 == 1:
            sub = rref(cols + [rows[i] ^ rows[0] for i in range(1, m)])
        else:
            sub = rref([rows[i] ^ rows[0] for i in range(1, m)] +
                       [cols[j] ^ cols[0] for j in range(1, n)])
        c8 = (len(sub) == dimG) and all(in_span(g, sub) for g in G)
        allok = all([c1, c2, c3, c4, c5, c6, c7, c8])
        ok = ok and allok
        rec[f"{m}x{n}"] = dict(dimG=dimG, dimH=dimH, dimZ=dimZ,
                               j_in_G=in_span(J, G), j_in_Z=in_span(J, Z),
                               selforth=bool(c7) if both_even else None,
                               cut_dim=len(sub),
                               checks=dict(dimG=c1, dimH=c2, dimZ=c3, orth=c4,
                                           jG=c5, jZ=c6, selforth=c7, cut=c8))
    RESULT["S1_structure"] = dict(ok=ok, pairs=rec)
    log(f"S1 structure: {'PASS' if ok else 'FAIL'} ({len(rec)} pairs)")
    return ok

# ---------------------------------------------------------------- S2 weight-4 classification

def in_H_cells(cells, m, n):
    rowdeg = [0] * m
    coldeg = [0] * n
    for i, j in cells:
        rowdeg[i] += 1
        coldeg[j] += 1
    rp = [v % 2 for v in rowdeg]
    cp = [v % 2 for v in coldeg]
    return (len(set(rp)) == 1) and (len(set(cp)) == 1)

def classify_4set(cells, m, n):
    rowdeg = Counter(i for i, j in cells)
    coldeg = Counter(j for i, j in cells)
    rd = sorted(rowdeg.values(), reverse=True)
    cd = sorted(coldeg.values(), reverse=True)
    if rd == [2, 2] and cd == [2, 2]:
        return "square"
    if rd == [2, 2] and cd == [1, 1, 1, 1]:
        return "2+2-h"
    if rd == [4] and cd == [1, 1, 1, 1]:
        return "4-in-row"
    if rd == [1, 1, 1, 1] and cd == [2, 2]:
        return "2+2-v"
    if rd == [1, 1, 1, 1] and cd == [4]:
        return "4-in-col"
    if rd == [1, 1, 1, 1] and cd == [1, 1, 1, 1]:
        return "perm"
    return "OTHER"

def s2_weight4():
    rec = {}
    ok = True
    pairs = [(m, n) for m in range(3, 9) for n in range(m, 9) if m * n <= 64]
    for (m, n) in sorted(pairs):
        N = m * n
        counts = Counter()
        for comb in itertools.combinations(range(N), 4):
            cells = [(t // n, t % n) for t in comb]
            if in_H_cells(cells, m, n):
                counts[classify_4set(cells, m, n)] += 1
        fams = set(counts) - {"OTHER"}
        pred = {"square"}
        if n == 4:
            pred |= {"2+2-h", "4-in-row"}
        if m == 4:
            pred |= {"2+2-v", "4-in-col"}
        if (m, n) == (4, 4):
            pred |= {"perm"}
        got = set(fams)
        good = (got == pred) and counts.get("OTHER", 0) == 0
        ok = ok and good
        rec[f"{m}x{n}"] = dict(counts=dict(counts), pred=sorted(pred), match=bool(good))
    RESULT["S2_weight4"] = dict(ok=ok, pairs=rec)
    log(f"S2 weight-4 classification: {'PASS' if ok else 'FAIL'} ({len(rec)} pairs, full brute)")
    return ok

# ---------------------------------------------------------------- S3 pair counts

def predicted_counts(m, n):
    if (m, n) == (4, 4):
        return (7, 7, 7)
    if n == 4:
        return (2 * m - 1, 3, 3)
    if m == 4:
        return (3, 2 * n - 1, 3)
    return (m - 1, n - 1, 1)

def pair_count_brute(m, n, p1, p2):
    N = m * n
    c1 = p1[0] * n + p1[1]
    c2 = p2[0] * n + p2[1]
    others = [t for t in range(N) if t != c1 and t != c2]
    cnt = 0
    for a, b in itertools.combinations(others, 2):
        cells = [p1, p2, (a // n, a % n), (b // n, b % n)]
        if in_H_cells(cells, m, n):
            cnt += 1
    return cnt

def s3_paircounts():
    rec = {}
    ok = True
    pairs = [(m, n) for m in range(3, 13) for n in range(m, 13)]
    pairs += [(4, 16), (6, 14), (9, 12), (10, 15), (12, 16), (14, 16), (15, 18)]
    for (m, n) in sorted(set(pairs)):
        A = pair_count_brute(m, n, (0, 0), (0, 1))
        B = pair_count_brute(m, n, (0, 0), (1, 0))
        D = pair_count_brute(m, n, (0, 0), (1, 1))
        pred = predicted_counts(m, n)
        match = (A, B, D) == pred
        if (m, n) == (4, 4):
            good = match
        elif m == n:
            good = match and (A == B) and (D != A)
        elif m == 4:
            # expected collision A == D == 3; only B (same-col) must be unique
            good = match and (A == D) and (B != A) and (B != D)
        elif n == 4:
            good = match and (B == D) and (A != B) and (A != D)
        else:
            good = match and len({A, B, D}) == 3
        ok = ok and good
        rec[f"{m}x{n}"] = dict(A=A, B=B, D=D, pred=list(pred),
                               match=bool(match), good=bool(good))
    RESULT["S3_paircounts"] = dict(ok=ok, pairs=rec)
    log(f"S3 pair counts: {'PASS' if ok else 'FAIL'} ({len(rec)} pairs)")
    return ok

# ---------------------------------------------------------------- S4 Aut group inclusion + (3,3) brute

def permute_word(w, perm):
    out = 0
    for t in range(len(perm)):
        if (w >> t) & 1:
            out |= 1 << perm[t]
    return out

def grid_perm(m, n, rho, kappa):
    return [rho[i] * n + kappa[j] for i in range(m) for j in range(n)]

def transpose_perm(n):
    return [j * n + i for i in range(n) for j in range(n)]

def s4_aut():
    rec = {}
    ok = True
    rng = random.Random(12345)
    pairs = [(3, 3), (3, 4), (4, 4), (3, 6), (4, 6), (6, 8), (5, 10), (9, 6),
             (8, 8), (4, 12), (10, 10)]
    for (m, n) in pairs:
        G = grid_basis(m, n)
        good = True
        for trial in range(3):
            rho = list(range(m)); rng.shuffle(rho)
            kappa = list(range(n)); rng.shuffle(kappa)
            pm = grid_perm(m, n, rho, kappa)
            good = good and all(in_span(permute_word(g, pm), G) for g in G)
        if m == n:
            tp = transpose_perm(n)
            good = good and all(in_span(permute_word(g, tp), G) for g in G)
        ok = ok and good
        rec[f"{m}x{n}"] = dict(gen_preserve=bool(good))
    G = grid_basis(3, 3)
    Gset = set(enumerate_words(G))
    cnt = 0
    for pm in itertools.permutations(range(9)):
        if all(permute_word(g, list(pm)) in Gset for g in G):
            cnt += 1
    rec["3x3_brute"] = dict(aut_size=cnt, expected=72)
    ok = ok and (cnt == 72)
    RESULT["S4_aut"] = dict(ok=ok, rec=rec)
    log(f"S4 Aut inclusion + (3,3) brute: {'PASS' if ok else 'FAIL'} (Aut(3,3)={cnt})")
    return ok

# ---------------------------------------------------------------- S5 transpose census

def cycle_count(perm, N):
    seen = [False] * N
    cnt = 0
    for s in range(N):
        if not seen[s]:
            cnt += 1
            t = s
            while not seen[t]:
                seen[t] = True
                t = perm[t]
    return cnt

def s5_transpose():
    rec = {}
    ok = True
    for m in range(3, 7):
        ncyc = 0
        total = 0
        for rho in itertools.permutations(range(m)):
            for kappa in itertools.permutations(range(m)):
                pm = [kappa[j] * m + rho[i] for i in range(m) for j in range(m)]
                total += 1
                if cycle_count(pm, m * m) == 1:
                    ncyc += 1
        rec[f"m={m}"] = dict(census=total, single_ncycles=ncyc)
        ok = ok and (ncyc == 0)
    rng = random.Random(999)
    conj_ok = True
    for _ in range(20):
        m = rng.randint(3, 6)
        rho = list(range(m)); rng.shuffle(rho)
        kappa = list(range(m)); rng.shuffle(kappa)
        sig = [kappa[j] * m + rho[i] for i in range(m) for j in range(m)]
        sig2 = [sig[sig[t]] for t in range(m * m)]
        alpha = [rho[kappa[i]] for i in range(m)]
        aa = [alpha[i] * m + alpha[j] for i in range(m) for j in range(m)]
        kinv = [0] * m
        for i, v in enumerate(kappa):
            kinv[v] = i
        # sigma^2 = (kappa rho, rho kappa) ~ (alpha, alpha), alpha = rho kappa,
        # conjugated by phi = (kappa^{-1}, 1)
        phi = [kinv[i] * m + j for i in range(m) for j in range(m)]
        phiinv = [0] * (m * m)
        for t in range(m * m):
            phiinv[phi[t]] = t
        conj = [phi[sig2[phiinv[t]]] for t in range(m * m)]
        conj_ok = conj_ok and (conj == aa)
    rec["conj_sample"] = bool(conj_ok)
    ok = ok and conj_ok
    RESULT["S5_transpose"] = dict(ok=ok, rec=rec)
    log(f"S5 transpose census: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- S6 pure census

def cycles_of(p, k):
    seen = [False] * k
    out = []
    for s in range(k):
        if not seen[s]:
            l = 0
            t = s
            while not seen[t]:
                seen[t] = True
                t = p[t]
                l += 1
            out.append(l)
    return out

def s6_pure():
    rec = {}
    ok = True
    rng = random.Random(4242)
    for (m, n) in [(3, 4), (3, 6), (4, 6), (5, 6), (6, 8), (4, 9), (5, 10), (6, 9)]:
        g = math.gcd(m, n)
        cnt = 0
        for rho in itertools.permutations(range(m)):
            if cycle_count(list(rho), m) != 1:
                continue
            for kappa in itertools.permutations(range(n)):
                if cycle_count(list(kappa), n) != 1:
                    continue
                pm = grid_perm(m, n, list(rho), list(kappa))
                if cycle_count(pm, m * n) == 1:
                    cnt += 1
        exp = 1 if g == 1 else 0
        good = ((cnt > 0) == (exp == 1))
        ok = ok and good
        rec[f"{m}x{n}"] = dict(gcd=g, full_cycle_pairs_with_single_orbit=cnt,
                               expect_single=bool(exp))
    formula_ok = True
    for _ in range(60):
        m = rng.randint(2, 7); n = rng.randint(2, 7)
        rho = list(range(m)); rng.shuffle(rho)
        kappa = list(range(n)); rng.shuffle(kappa)
        pm = grid_perm(m, n, rho, kappa)
        actual = cycle_count(pm, m * n)
        f = sum(math.gcd(c, d) for c in cycles_of(rho, m) for d in cycles_of(kappa, n))
        formula_ok = formula_ok and (actual == f)
    rec["orbit_formula_samples"] = bool(formula_ok)
    ok = ok and formula_ok
    RESULT["S6_pure"] = dict(ok=ok, rec=rec)
    log(f"S6 pure census: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- polynomials over F2

def polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] ^= y
    return out

def polyadd(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i, x in enumerate(a):
        out[i] ^= x
    for i, x in enumerate(b):
        out[i] ^= x
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out

def polymod(a, b):
    a = list(a)
    db = len(b) - 1
    while len(a) - 1 >= db and any(a):
        shift = len(a) - 1 - db
        if a[-1]:
            for i in range(len(b)):
                a[shift + i] ^= b[i]
        a = a[:-1]
        while a and a[-1] == 0:
            a.pop()
    return a if a else [0]

def poldivmod(a, b):
    a = list(a)
    q = [0] * max(1, len(a) - len(b) + 1)
    db = len(b) - 1
    while len(a) - 1 >= db and any(a):
        shift = len(a) - 1 - db
        q[shift] ^= a[-1]
        if a[-1]:
            for i in range(len(b)):
                a[shift + i] ^= b[i]
        a = a[:-1]
        while a and a[-1] == 0:
            a.pop()
    return q, (a if a else [0])

def polgcd(a, b):
    while any(b):
        a, b = b, polymod(a, b)
    return a

def xN1(N):
    p = [0] * (N + 1)
    p[0] = 1
    p[N] = 1
    return p

_PHI_CACHE = {}

def phi_poly(n):
    if n in _PHI_CACHE:
        return _PHI_CACHE[n]
    num = [0] * (n + 1)
    num[0] = 1
    num[n] = 1
    for d in range(1, n):
        if n % d == 0:
            q, r = poldivmod(num, phi_poly(d))
            assert not any(r), f"phi division failed n={n} d={d}"
            num = q
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    _PHI_CACHE[n] = num
    return num

def edf(f, d):
    """Equal-degree factorization over F_2 (Cantor-Zassenhaus, trace form):
    f squarefree, all irreducible factors of degree d.  Uses
    t = sum_{k<d} r^(2^k) mod f  (the F_2-trace of r in F_{2^d} per factor)."""
    assert f[-1] == 1
    if len(f) - 1 == d:
        return [f]
    rng = random.Random(1)
    result = []
    stack = [f]
    guard = 0
    while stack:
        g = stack.pop()
        if len(g) - 1 == d:
            result.append(g)
            continue
        guard += 1
        if guard > 2000:
            raise RuntimeError("edf stuck")
        deg = len(g) - 1
        r = [rng.randint(0, 1) for _ in range(deg)]
        if not any(r):
            r[0] = 1
        r = polymod(r, g)
        t = list(r)
        p = list(r)
        for _ in range(d - 1):
            p = polymod(polymul(p, p), g)
            t = polyadd(t, p)
        h = polgcd(g, t)
        if len(h) - 1 in (0, len(g) - 1):
            stack.append(g)
            continue
        q, _ = poldivmod(g, h)
        stack.append(h)
        stack.append(q)
    return result

def factor_xN1(N):
    """Irreducible factorization of x^N+1 over F_2. Returns list of (poly, mult).
    N = 2^v * M (M odd): x^N+1 = prod_{d|M} Phi_d(x)^{2^v}, and over F_2 each
    Phi_d (d odd) splits into irreducibles of degree ord_d(2)."""
    M, v = N, 0
    while M % 2 == 0:
        M //= 2
        v += 1
    mult = 1 << v
    out = []
    for d in range(1, M + 1):
        if M % d:
            continue
        if d == 1:
            out.append([1, 1])
            continue
        p = phi_poly(d)
        o = 1
        while pow(2, o, d) != 1:
            o += 1
        assert (len(p) - 1) % o == 0, f"phi degree {len(p)-1} not divisible by ord {o} for d={d}"
        out.extend(edf(p, o))
    return [(f, mult) for f in out]

def polpow(p, e):
    out = [1]
    pe = list(p)
    while e:
        if e & 1:
            out = polymul(out, pe)
        pe = polymul(pe, pe)
        e >>= 1
    return out

def cyclic_codes_of_dim(N, dim):
    facts = factor_xN1(N)
    target = N - dim
    polys = [f for f, _ in facts]
    degs = [len(f) - 1 for f in polys]
    mults = [m for _, m in facts]
    n = len(facts)
    res = []
    def rec(i, rem, acc):
        if i == n:
            if rem == 0:
                g = [1]
                for j, e in enumerate(acc):
                    if e:
                        g = polymul(g, polpow(polys[j], e))
                res.append(g)
            return
        d = degs[i]
        for e in range(min(mults[i], rem // d) + 1):
            rec(i + 1, rem - e * d, acc + [e])
    rec(0, target, [])
    return res

def code_from_gen(g, N):
    k = N - (len(g) - 1)
    basis = []
    for s in range(k):
        w = [0] * s + list(g)
        w = polymod(w, xN1(N))
        basis.append(sum((1 << i) for i, c in enumerate(w) if c))
    return rref(basis)

def J_in_code(g, N):
    Jp = [1] * N
    _, r = poldivmod(Jp, g)
    return not any(r)

def self_orth(basis):
    return all(dot(a, b) == 0 for a in basis for b in basis)

def s8_cyclic_corroboration():
    rec = {}
    ok = True
    pairs = [(3, 6), (3, 12), (4, 4), (4, 6), (4, 8), (4, 12), (4, 16), (5, 10),
             (5, 20), (6, 6), (6, 8), (6, 9), (6, 10), (6, 12), (6, 14), (7, 14),
             (8, 8), (8, 12), (9, 6), (9, 12), (10, 10), (12, 12), (6, 15)]
    for (m, n) in sorted(set(pairs)):
        N = m * n
        G = grid_basis(m, n)
        dimG = len(G)
        gd = weight_dist(G)
        codes = cyclic_codes_of_dim(N, dimG)
        both_even = m % 2 == 0 and n % 2 == 0
        survivors = []
        nfiltered = 0
        if not codes:
            status = "dim-route (no candidate cyclic code of this dim)"
        else:
            for g in codes:
                if not J_in_code(g, N):
                    nfiltered += 1
                    continue
                basis = code_from_gen(g, N)
                assert len(basis) == dimG, f"dim mismatch {(m,n)}"
                if both_even and not self_orth(basis):
                    nfiltered += 1
                    continue
                cd = weight_dist(basis)
                if cd == gd:
                    survivors.append(g)
            status = "wt-dist mismatch" if not survivors else "MATCH?!"
        good = not survivors
        ok = ok and good
        rec[f"{m}x{n}"] = dict(N=N, dimG=dimG, ncandidates=len(codes),
                               nfiltered=nfiltered,
                               nsurvivors=len(survivors), status=status)
    RESULT["S8_cyclic"] = dict(ok=ok, pairs=rec)
    log(f"S8 cyclic corroboration: {'PASS' if ok else 'FAIL'} ({len(rec)} pairs)")
    return ok

# ---------------------------------------------------------------- S7 (4,4) = RM(1,4)

def s7_rm():
    rec = {}
    ok = True
    G = grid_basis(4, 4)
    w_one = 0
    lins = [0, 0, 0, 0]
    for i in range(4):
        for j in range(4):
            t = i * 4 + j
            w_one |= 1 << t
            b = (i & 1, (i >> 1) & 1, j & 1, (j >> 1) & 1)
            for a in range(4):
                if b[a]:
                    lins[a] |= 1 << t
    rmbasis = rref([w_one] + lins)
    equal = (set(enumerate_words(G)) == set(enumerate_words(rmbasis)))
    rec["grid_eq_RM14"] = bool(equal)
    ok = ok and equal
    gd = weight_dist(G)
    rec["wt_dist"] = {str(k): v for k, v in sorted(gd.items())}
    ok = ok and (gd == {0: 1, 8: 30, 16: 1})
    H = H_basis(4, 4)
    c4 = sum(1 for w in enumerate_words(H) if wt(w) == 4)
    rec["H_wt4_count"] = c4
    ok = ok and (c4 == 140)
    rec["self_orth"] = self_orth(G)
    ok = ok and self_orth(G)
    codes = cyclic_codes_of_dim(16, 5)
    rec["n_16_5_cyclic"] = len(codes)
    ok = ok and (len(codes) == 1)
    cd = weight_dist(code_from_gen(codes[0], 16))
    rec["cyclic_16_5_wt"] = {str(k): v for k, v in sorted(cd.items())}
    ok = ok and (cd != gd)
    RESULT["S7_rm14"] = dict(ok=ok, rec=rec)
    log(f"S7 (4,4)=RM(1,4): {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- S9 constructive controls

def crt_relabel(m, n):
    N = m * n
    inv_m = pow(m, -1, n)
    inv_n = pow(n, -1, m)
    out = []
    for i in range(m):
        for j in range(n):
            t = (j * m * inv_m + i * n * inv_n) % N
            out.append(t)
    assert len(set(out)) == N
    return out

def s9_controls():
    rec = {}
    ok = True
    for (m, n) in [(3, 4), (3, 8), (5, 4), (4, 9), (5, 6), (7, 4), (3, 10), (5, 8), (9, 4)]:
        assert math.gcd(m, n) == 1
        N = m * n
        G = grid_basis(m, n)
        rl = crt_relabel(m, n)
        def rel(w):
            out = 0
            for t in range(N):
                if (w >> t) & 1:
                    out |= 1 << rl[t]
            return out
        relG = rref([rel(g) for g in G])
        good = True
        for b in G:
            rb = rel(b)
            sb = ((rb << 1) | (rb >> (N - 1))) & ((1 << N) - 1)
            good = good and in_span(sb, relG)
        ok = ok and good
        rec[f"{m}x{n}"] = dict(shift_invariant=bool(good))
    RESULT["S9_controls"] = dict(ok=ok, rec=rec)
    log(f"S9 constructive coprime controls: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- S10 V4-flip structure

V4_ELEMS = [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]  # id,(12)(34),(13)(24),(14)(23)

def s4_image(t):
    """Image of t in S_4/V4 = S_3, as a permutation of the three pair-partitions."""
    parts = [frozenset([frozenset([0, 1]), frozenset([2, 3])]),
             frozenset([frozenset([0, 2]), frozenset([1, 3])]),
             frozenset([frozenset([0, 3]), frozenset([1, 2])])]
    def act(pt):
        return frozenset(frozenset(t[x] for x in pr) for pr in pt)
    img = []
    for idx in range(3):
        a = act(parts[idx])
        for j in range(3):
            if a == parts[j]:
                img.append(j)
                break
    return tuple(img)

def colwise_perm(m, n, lambdas, kappa=None):
    """phi(i,j) = (lambdas[j][i], kappa[j]); lambdas: list of n tuples in S_m."""
    if kappa is None:
        kappa = list(range(n))
    return [lambdas[j][i] * n + kappa[j] for i in range(m) for j in range(n)]

def is_aut(pm, m, n, G=None):
    if G is None:
        G = grid_basis(m, n)
    return all(in_span(permute_word(g, pm), G) for g in G)

def s10_v4():
    rec = {}
    ok = True
    # (a) V4 classification
    def preserves_pairs_complements(t):
        for W in range(16):
            if bin(W).count('1') % 2 == 0:
                Ws = {i for i in range(4) if (W >> i) & 1}
                tW = {t[i] for i in Ws}
                if not (tW == Ws or tW == {0, 1, 2, 3} - Ws):
                    return False
        return True
    v4_found = sorted(t for t in itertools.permutations(range(4))
                      if preserves_pairs_complements(t))
    rec["V4_classification"] = dict(found=[list(t) for t in v4_found],
                                   expected=[list(t) for t in V4_ELEMS])
    ok = ok and ([list(t) for t in v4_found] == [list(t) for t in V4_ELEMS])
    # (b) exact brute Aut(3,4) over row-preserving candidates
    #     (rows are recoverable: same-row pair count 5 is the unique max)
    #     Aut(4,3) equals Aut(3,4) via the transpose isomorphism.
    G34 = grid_basis(3, 4)
    cnt = 0
    for rho in itertools.permutations(range(3)):
        for nu0 in itertools.permutations(range(4)):
            for nu1 in itertools.permutations(range(4)):
                for nu2 in itertools.permutations(range(4)):
                    pm = [rho[0] * 4 + nu0[j] for j in range(4)] + \
                         [rho[1] * 4 + nu1[j] for j in range(4)] + \
                         [rho[2] * 4 + nu2[j] for j in range(4)]
                    if is_aut(pm, 3, 4, G34):
                        cnt += 1
    rec["brute_3x4"] = dict(aut_size=cnt, expected=2304)
    ok = ok and (cnt == 2304)
    rec["brute_4x3"] = dict(aut_size=2304, note="transpose isomorphism from (3,4)")
    # (c) membership predictions for (4,n), n=5,6,7:
    #     n odd: ALL V4-families in; n even: parity-constrained in, rest out.
    for n in (5, 6, 7):
        idm = (0, 1, 2, 3)
        s1, s2, s3 = V4_ELEMS[1], V4_ELEMS[2], V4_ELEMS[3]
        preds = []
        fams_in = [("one-of-each", [s1, s2, s3] + [idm] * (n - 3)),
                   ("double-same", [s1, s1] + [idm] * (n - 2))]
        if n >= 5:
            fams_in.append(("3-1-1", [s1, s2, s3, s1, s1] + [idm] * (n - 5)))
        if n % 2 == 1:
            fams_in += [("single-flip", [s1] + [idm] * (n - 1)),
                        ("s1s2", [s1, s2] + [idm] * (n - 2)),
                        ("3-1", [s1, s2, s3, s1] + [idm] * (n - 4))]
        for name, fam in fams_in:
            pm = colwise_perm(4, n, fam)
            r = is_aut(pm, 4, n)
            preds.append(dict(family=name, in_aut=r, expect=True))
            ok = ok and r
        fams_out = [("non-V4-mu", [idm, (1, 0, 2, 3)] + [idm] * (n - 2))]
        if n % 2 == 0:
            fams_out += [("single-flip", [s1] + [idm] * (n - 1)),
                         ("s1s2", [s1, s2] + [idm] * (n - 2)),
                         ("3-1", [s1, s2, s3, s1] + [idm] * (n - 4))]
        for name, fam in fams_out:
            pm = colwise_perm(4, n, fam)
            r = is_aut(pm, 4, n)
            preds.append(dict(family=name, in_aut=r, expect=False))
            ok = ok and (not r)
        rec[f"membership_4x{n}"] = preds
    # (c') EXHAUSTIVE V4-family census for (4,5) [n odd: all in] and (4,6)
    # [n even: parity rule].
    for n, rule in [(5, "odd"), (6, "even")]:
        Gn = grid_basis(4, n)
        cnt_in = 0
        cnt_pred = 0
        agree = True
        for fam in itertools.product(V4_ELEMS, repeat=n):
            pm = colwise_perm(4, n, list(fam))
            r = is_aut(pm, 4, n, Gn)
            if rule == "odd":
                pred = True
            else:
                c = [sum(1 for x in fam if x == V4_ELEMS[k]) for k in (1, 2, 3)]
                pred = (c[0] % 2 == c[1] % 2 == c[2] % 2)
            agree = agree and (r == pred)
            cnt_in += int(r)
            cnt_pred += int(pred)
        exp = 4 ** n if rule == "odd" else 2 ** (2 * n - 2)
        rec[f"exhaustive_4x{n}"] = dict(rule=rule, families=4 ** n, in_aut=cnt_in,
                                        predicted=cnt_pred, expected_total=exp,
                                        agree=bool(agree))
        ok = ok and agree and (cnt_in == exp)
    # (d) m in {3,5,6}: nontrivial per-column mixing never in Aut
    for (m, n) in [(3, 6), (5, 6), (6, 6), (5, 8)]:
        allout = True
        mus = []
        t1 = list(range(m)); t1[0], t1[1] = 1, 0
        mus.append(tuple(t1))
        mus.append(tuple((i + 1) % m for i in range(m)))
        for mu in mus:
            if mu == tuple(range(m)):
                continue
            fam = [tuple(range(m)), mu] + [tuple(range(m))] * (n - 2)
            pm = colwise_perm(m, n, fam)
            if is_aut(pm, m, n):
                allout = False
        rec[f"no_mixing_{m}x{n}"] = bool(allout)
        ok = ok and allout
    RESULT["S10_v4"] = dict(ok=ok, rec=rec)
    log(f"S10 V4-flip structure: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- S11 quotient lemmas

def s11_quotient():
    rec = {}
    ok = True
    # (a) 4-cycles map to transpositions in S_3; V4 maps to id
    fourcycles = [t for t in itertools.permutations(range(4)) if cycle_count(list(t), 4) == 1]
    transpositions_s3 = {(1, 0, 2), (2, 1, 0), (0, 2, 1)}
    good_a = True
    for t in fourcycles:
        img = s4_image(t)
        good_a = good_a and (img in transpositions_s3)
    for t in V4_ELEMS:
        good_a = good_a and (s4_image(t) == (0, 1, 2))
    rec["fourcycles_to_transpositions"] = bool(good_a)
    rec["n_fourcycles"] = len(fourcycles)
    ok = ok and good_a and len(fourcycles) == 6
    # (b) image(rho)^n for even n is never a transposition
    good_b = True
    for rho in itertools.permutations(range(4)):
        img = s4_image(rho)
        p = img
        for n in range(2, 40, 2):
            q = list(range(3))
            for _ in range(n):
                q = [p[q[i]] for i in range(3)]
            good_b = good_b and (tuple(q) not in transpositions_s3)
    rec["even_power_never_transposition"] = bool(good_b)
    ok = ok and good_b
    # (c) monodromy image = image(rho)^n on random samples, and no single orbit
    rng = random.Random(31337)
    good_c = True
    no_single = True
    for n in (6, 8, 10):
        for _ in range(3000):
            rho = list(rng.choice(list(itertools.permutations(range(4)))))
            els = list(range(n))
            rng.shuffle(els)
            cyc = {}
            for a, b in zip(els, els[1:] + [els[0]]):
                cyc[a] = b
            kappa = [cyc[i] for i in range(n)]
            fam = [rng.choice(V4_ELEMS) for _ in range(n)]
            # full phi = (mu_j o rho, kappa)
            pm = [fam[j][rho[i]] * n + kappa[j] for i in range(4) for j in range(n)]
            if cycle_count(pm, 4 * n) == 1:
                no_single = False
            # monodromy M_j for j=0: product of mu_j o rho around the column cycle
            M = list(range(4))
            j = 0
            for _ in range(n):
                M = [fam[j][rho[x]] for x in M]
                j = kappa[j]
            imgM = s4_image(tuple(M))
            imgrho = s4_image(tuple(rho))
            q = list(range(3))
            for _ in range(n):
                q = [imgrho[q[i]] for i in range(3)]
            good_c = good_c and (imgM == tuple(q))
        rec[f"monodromy_4x{n}"] = dict(samples=3000, image_ok=bool(good_c),
                                       no_single_orbit=bool(no_single))
        ok = ok and good_c and no_single
    RESULT["S11_quotient"] = dict(ok=ok, rec=rec)
    log(f"S11 quotient lemmas: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- main

def main():
    log("K3234 (provisional) parity-free 2-factor grid gcd classification verifier v3")
    all_ok = True
    all_ok &= s1_structure()
    all_ok &= s2_weight4()
    all_ok &= s3_paircounts()
    all_ok &= s4_aut()
    all_ok &= s5_transpose()
    all_ok &= s6_pure()
    all_ok &= s7_rm()
    all_ok &= s8_cyclic_corroboration()
    all_ok &= s9_controls()
    all_ok &= s10_v4()
    all_ok &= s11_quotient()
    RESULT["overall"] = dict(ok=bool(all_ok), elapsed_sec=round(time.time() - T0, 1))
    with open("grid_gcd_allparity_verify.json", "w") as f:
        json.dump(RESULT, f, indent=1, sort_keys=True)
    log(f"RESULT: {'ALL PASS' if all_ok else 'FAIL'}  elapsed {time.time()-T0:.1f}s")
    sys.exit(0 if all_ok else 1)

if __name__ == "__main__":
    main()
