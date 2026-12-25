#!/usr/bin/env python3
"""
K3235 (provisional): k=3 grid gcd classification, ALL multiplicities, with
full Aut determination for repeated sizes (odd n_r >= 3).

THEOREM B (paper proof; finite ingredients machine-checked here).
  For all odd n_1, n_2, n_3 >= 3 (ANY multiplicity pattern):
    grid_3(E_{n_1}, E_{n_2}, E_{n_3}) is cyclic of length N = n_1 n_2 n_3
    <=>  n_1, n_2, n_3 are pairwise coprime.
  and
    Aut(grid_3) = (S_{n_1} x S_{n_2} x S_{n_3}) : (prod over size-classes of
                   S_{multiplicity of that size})
  (equal-size axes may be permuted; e.g. (3,3,5): (S_3 x S_3 x S_5):C_2,
   (3,3,3): (S_3)^3 : S_3, (n,n,m): (S_n)^2 x S_m : C_2).

  This closes the two questions K3236 left open for k=3 (multiplicity >= 3
  uniform non-cyclicity; Aut for repeated sizes), superseding its k=3 slice.

  Key new ingredients beyond K3236 (which is cited, not reproved):
  (i)  weight-4 words of H_3 for odd sizes are exactly the affine F_2
       planes inside 2x2x2 boxes (14 per box: 6 box-planes + 8 diagonals);
       pair counts: differ-1-coordinate pairs (axis r):
       c = prod_{s != r} n_s - 1 (EVEN values; box-planes plus diagonal
       planes with free pairs); differ-2 (same coordinate t):
       c = 2 n_t - 1 (ODD); differ-3: c = 3 (ODD).  Parity separates
       delta=1 from delta>=2; delta=1 values collide exactly between
       equal-size axes.  [Matches K3236's Lemma 4 formula.]
  (ii) Line reconstruction without distinctness: maximal cliques of the
       c-relation (merging equal-size axes) are exactly the axis-parallel
       lines; the DISJOINTNESS graph on these lines has connected components
       = the axis classes (lines of one axis are pairwise disjoint; lines of
       different axes meet in exactly one cell).  Equal-size components may
       be swapped by an automorphism, giving the S_{mult} factor; consistency
       of the three line-bijections forces coordinate permutations.
  (iii) Uniform orbit exclusion for axis-permuted elements:
       tau = transposition: sigma^2 ~ (alpha, alpha, beta) has
       n * gcd(n, m) >= 3 orbits; tau = 3-cycle: sigma^3 ~ (alpha,alpha,alpha)
       has >= 3n orbits; pure products need pairwise coprimality.

Checks (deterministic, stdlib only, writes JSON to CWD):
  T1  G_3 / H_3 / Z_3 structure for odd tuples: dims, J-facts, orthogonality,
      H_3 = Z_3 + span{J} (direct for odd sizes), J not in G_3.
  T2  weight-4 classification, FULL brute force over all C(N,4) for
      (3,3,3), (3,3,5), (3,3,7), (3,5,5): families = boxes (per fixed axis)
      and diagonals, nothing else; counts match the closed formulas.
  T3  pair counts: tier 1 = full brute word sweep (C(N,4)), every pair
      for larger: verify c-formulas; collision structure (delta=1 values
      collide exactly for equal sizes; delta=1 even, delta=2 odd).
  T4  reconstruction: from BRUTE pair counts only, maximal cliques of the
      delta=1 relation = axis-parallel lines; axis classes recovered as the
      components of "disjoint AND (#common crossing lines != 1)" (same-axis
      disjoint pairs: 0 or n_r >= 3 common crossings; cross-axis disjoint
      pairs: exactly 1); verified for (3,3,3), (3,3,5), (5,5,3), (3,5,5),
      (3,5,7).
  T5  Aut membership: product permutations and equal-size axis swaps
      preserve G_3; random permutations are not automorphisms (samples).
  T6  census: EXHAUSTIVE over the claimed Aut for (3,3,3) (1296),
      (3,3,5) (8640), (5,5,3) (172800), (3,3,7) (362880): no single N-cycle;
      random samples for (3,7,7), (5,5,5); exact power identities
      sigma^2 = (rho2rho1, rho1rho2, rho3^2) and
      sigma^3 = (rho2rho3rho1, rho3rho1rho2, rho1rho2rho3) on samples, with
      with the orbit-size bound max orbit < N resp. < N/gcd(3,N) that rules
      out N-cycles.
  T7  constructive coprime controls: CRT relabeling is shift-invariant for
      (3,5,7), (3,5,11), (5,7,9); exhaustive: ALL full-cycle pure products
      of (3,5,7) (34560) are single 105-cycles.
  T8  pure-product orbit formula sum |C1||C2||C3|/lcm on random samples.

Runtime: ~3-6 minutes. Exit 0 iff ALL PASS. Deterministic (JSON byte-identical
across runs except the elapsed_sec field).
"""

import itertools, json, math, random, sys, time
from collections import Counter

RESULT = {}
T0 = time.time()

def log(msg):
    print(msg, flush=True)

# ---------------------------------------------------------------- F2 linear algebra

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

def dot(u, v):
    return bin(u & v).count('1') % 2

def in_span(word, rref_basis):
    v = word
    for b in rref_basis:
        p = b.bit_length() - 1
        if (v >> p) & 1:
            v ^= b
    return v == 0

# ---------------------------------------------------------------- grid_3 construction
# cells (i,j,k) -> i*n2*n3 + j*n3 + k

def cell(i, j, k, n2, n3):
    return i * n2 * n3 + j * n3 + k

def grid3_basis(n1, n2, n3):
    """G_3 = span of two-hyperplane-slice words, per axis."""
    basis = []
    for r in range(3):
        na = (n1, n2, n3)[r]
        for a in range(na):
            for b in range(a + 1, na):
                w = 0
                for x in range(n1):
                    for y in range(n2):
                        for z in range(n3):
                            c = (x, y, z)
                            if c[r] in (a, b):
                                w |= 1 << cell(x, y, z, n2, n3)
                basis.append(w)
    return rref(basis)

def H3_basis(n1, n2, n3):
    """{x : all axis-r hyperplane sums equal, for each r} = G_3^perp."""
    N = n1 * n2 * n3
    cons = []
    for r in range(3):
        nr = (n1, n2, n3)[r]
        for a in range(1, nr):
            c = 0
            for x in range(n1):
                for y in range(n2):
                    for z in range(n3):
                        p = (x, y, z)
                        if p[r] == 0 or p[r] == a:
                            c |= 1 << cell(x, y, z, n2, n3)
            cons.append(c)
    return kernel(cons, N)

def Z3_basis(n1, n2, n3):
    """{x : all axis-r hyperplane sums are 0}."""
    N = n1 * n2 * n3
    cons = []
    for r in range(3):
        nr = (n1, n2, n3)[r]
        for a in range(nr):
            c = 0
            for x in range(n1):
                for y in range(n2):
                    for z in range(n3):
                        if (x, y, z)[r] == a:
                            c |= 1 << cell(x, y, z, n2, n3)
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

def J_word(n1, n2, n3):
    return (1 << (n1 * n2 * n3)) - 1

# ---------------------------------------------------------------- H_3 membership for 4-sets

def in_H3_cells(cells, n1, n2, n3):
    m1 = [0] * n1
    m2 = [0] * n2
    m3 = [0] * n3
    for i, j, k in cells:
        m1[i] += 1
        m2[j] += 1
        m3[k] += 1
    p1 = {v % 2 for v in m1}
    p2 = {v % 2 for v in m2}
    p3 = {v % 2 for v in m3}
    return len(p1) == 1 and len(p2) == 1 and len(p3) == 1

def classify_4set(cells):
    """box-fixed-r / diagonal / OTHER (assumes in H_3)."""
    vals = [set(), set(), set()]
    for i, j, k in cells:
        vals[0].add(i); vals[1].add(j); vals[2].add(k)
    nd = [len(v) for v in vals]
    if sorted(nd) == [1, 2, 2]:
        return "box-fixed-" + str(nd.index(1))
    if nd == [2, 2, 2]:
        return "diagonal"
    return "OTHER"

# ---------------------------------------------------------------- fast 4-set H_3 check
# For a 4-set, H_3 membership (all axis-r hyperplane sums equal mod 2,
# including untouched hyperplanes with sum 0) holds iff per axis the value
# multiset is "all equal" or "exactly two values, each twice": any value with
# an odd count forces ALL n_r >= 3 hyperplane counts odd, impossible for
# total 4; hence all counts are even, i.e. 4 or 2+2.  T2 binds this fast
# check against the ground-truth in_H3_cells on random samples.

def decode_tables(n1, n2, n3):
    N = n1 * n2 * n3
    I = [0] * N
    J = [0] * N
    K = [0] * N
    for t in range(N):
        I[t] = t // (n2 * n3)
        J[t] = (t // n3) % n2
        K[t] = t % n3
    return I, J, K

def axis_ok4(w, x, y, z):
    a, b, c, d = sorted((w, x, y, z))
    return a == d or (a == b and c == d)

def in_H3_4fast(a, b, c, d, I, J, K):
    return (axis_ok4(I[a], I[b], I[c], I[d])
            and axis_ok4(J[a], J[b], J[c], J[d])
            and axis_ok4(K[a], K[b], K[c], K[d]))

_WORD_CACHE = {}

def enumerate_words3(n1, n2, n3):
    """All wt-4 H_3 words (as sorted 4-tuples of cell indices), full C(N,4)
    brute sweep with the fast (proven-equivalent) membership check."""
    key = (n1, n2, n3)
    if key in _WORD_CACHE:
        return _WORD_CACHE[key]
    N = n1 * n2 * n3
    I, J, K = decode_tables(n1, n2, n3)
    words = []
    ap = words.append
    for comb in itertools.combinations(range(N), 4):
        a, b, c, d = comb
        if (axis_ok4(I[a], I[b], I[c], I[d])
                and axis_ok4(J[a], J[b], J[c], J[d])
                and axis_ok4(K[a], K[b], K[c], K[d])):
            ap(comb)
    _WORD_CACHE[key] = words
    return words

_PC_CACHE = {}

def full_pair_counts(n1, n2, n3):
    """pair (i<j) -> number of wt-4 H_3 words containing both, from the
    full brute word enumeration."""
    key = (n1, n2, n3)
    if key in _PC_CACHE:
        return _PC_CACHE[key]
    pc = {}
    for w in enumerate_words3(n1, n2, n3):
        a, b, c, d = w
        for pr in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)):
            pc[pr] = pc.get(pr, 0) + 1
    _PC_CACHE[key] = pc
    return pc

# ---------------------------------------------------------------- T1 structure

def s_t1_structure():
    rec = {}
    ok = True
    tuples = [(3, 3, 3), (3, 3, 5), (3, 3, 7), (3, 5, 5), (3, 5, 7), (5, 5, 5),
              (3, 3, 9), (5, 7, 9), (3, 5, 11), (3, 3, 11), (7, 7, 3)]
    for (n1, n2, n3) in tuples:
        N = n1 * n2 * n3
        G = grid3_basis(n1, n2, n3)
        H = H3_basis(n1, n2, n3)
        Z = Z3_basis(n1, n2, n3)
        J = J_word(n1, n2, n3)
        dimG = len(G)
        c1 = (dimG == n1 + n2 + n3 - 3)
        c2 = (len(H) == N - dimG)
        c3 = (len(Z) == N - (n1 + n2 + n3 - 3) - 1)
        c4 = all(dot(g, h) == 0 for g in G for h in H)
        c5 = (not in_span(J, Z)) and in_span(J, H) and (len(H) == len(Z) + 1)
        c6 = not in_span(J, G)  # all odd: J not in G
        allok = all([c1, c2, c3, c4, c5, c6])
        ok = ok and allok
        rec[f"{n1}x{n2}x{n3}"] = dict(dimG=dimG, dimH=len(H), dimZ=len(Z),
                                      checks=dict(dims=c1, dual=c2, zdim=c3,
                                                  orth=c4, hzj=c5, jG=c6))
    RESULT["T1_structure"] = dict(ok=ok, tuples=rec)
    log(f"T1 structure: {'PASS' if ok else 'FAIL'} ({len(rec)} tuples)")
    return ok

# ---------------------------------------------------------------- T2 weight-4 classification

def s_t2_weight4():
    rec = {}
    ok = True
    # bind the fast 4-set check to the ground-truth definition on samples
    rng = random.Random(7)
    bind_ok = True
    n1, n2, n3 = 3, 5, 7
    I, J, K = decode_tables(n1, n2, n3)
    for _ in range(3000):
        q = rng.sample(range(n1 * n2 * n3), 4)
        cells = [(I[t], J[t], K[t]) for t in q]
        bind_ok = bind_ok and (in_H3_4fast(*q, I, J, K)
                               == in_H3_cells(cells, n1, n2, n3))
    ok = ok and bind_ok
    rec["fastcheck_bind"] = dict(samples=3000, match=bool(bind_ok))
    tuples = [(3, 3, 3), (3, 3, 5), (3, 3, 7), (3, 5, 5)]
    for (n1, n2, n3) in tuples:
        words = enumerate_words3(n1, n2, n3)
        I, J, K = decode_tables(n1, n2, n3)
        # ground-truth confirmation on every survivor (no false positives)
        gt_ok = all(in_H3_cells([(I[t], J[t], K[t]) for t in w], n1, n2, n3)
                    for w in words)
        counts = Counter()
        for w in words:
            cells = [(I[t], J[t], K[t]) for t in w]
            counts[classify_4set(cells)] += 1
        nbox = [n1 * math.comb(n2, 2) * math.comb(n3, 2),
                n2 * math.comb(n1, 2) * math.comb(n3, 2),
                n3 * math.comb(n1, 2) * math.comb(n2, 2)]
        ndiag = 8 * math.comb(n1, 2) * math.comb(n2, 2) * math.comb(n3, 2)
        good = (gt_ok
                and counts.get("box-fixed-0") == nbox[0]
                and counts.get("box-fixed-1") == nbox[1]
                and counts.get("box-fixed-2") == nbox[2]
                and counts.get("diagonal") == ndiag
                and counts.get("OTHER", 0) == 0
                and sum(counts.values()) == sum(nbox) + ndiag)
        ok = ok and good
        rec[f"{n1}x{n2}x{n3}"] = dict(counts=dict(counts),
                                      expect=dict(box=nbox, diag=ndiag),
                                      ground_truth_confirm=bool(gt_ok),
                                      match=bool(good))
    RESULT["T2_weight4"] = dict(ok=ok, tuples=rec)
    log(f"T2 weight-4 classification: {'PASS' if ok else 'FAIL'} ({len(tuples)} tuples, full brute)")
    return ok

# ---------------------------------------------------------------- T3 pair counts

def pair_count_brute3(n1, n2, n3, p1, p2):
    N = n1 * n2 * n3
    I, J, K = decode_tables(n1, n2, n3)
    c1 = cell(p1[0], p1[1], p1[2], n2, n3)
    c2 = cell(p2[0], p2[1], p2[2], n2, n3)
    cnt = 0
    for a, b in itertools.combinations((t for t in range(N)
                                       if t != c1 and t != c2), 2):
        if in_H3_4fast(c1, c2, a, b, I, J, K):
            cnt += 1
    return cnt

def predicted_count3(n1, n2, n3, p1, p2):
    sizes = (n1, n2, n3)
    diff = [p1[r] != p2[r] for r in range(3)]
    d = sum(diff)
    if d == 1:
        r = diff.index(True)
        prod = 1
        for x in range(3):
            if x != r:
                prod *= sizes[x]
        return prod - 1
    if d == 2:
        t = diff.index(False)
        return 2 * sizes[t] - 1
    return 3

def s_t3_paircounts():
    rec = {}
    ok = True
    # tier 1: full brute word sweep (C(N,4)); EVERY pair of the tuple checked
    full = [(3, 3, 3), (3, 3, 5), (3, 3, 7), (3, 5, 5), (5, 5, 3)]
    for (n1, n2, n3) in full:
        N = n1 * n2 * n3
        I, J, K = decode_tables(n1, n2, n3)
        pc = full_pair_counts(n1, n2, n3)
        nwords = len(enumerate_words3(n1, n2, n3))
        nbox_total = (n1 * math.comb(n2, 2) * math.comb(n3, 2)
                      + n2 * math.comb(n1, 2) * math.comb(n3, 2)
                      + n3 * math.comb(n1, 2) * math.comb(n2, 2))
        exp_words = nbox_total + 8 * math.comb(n1, 2) * math.comb(n2, 2) * math.comb(n3, 2)
        words_ok = (nwords == exp_words)
        mism = 0
        total = 0
        for t1 in range(N):
            for t2 in range(t1 + 1, N):
                p1 = (I[t1], J[t1], K[t1])
                p2 = (I[t2], J[t2], K[t2])
                total += 1
                if pc.get((t1, t2), 0) != predicted_count3(n1, n2, n3, p1, p2):
                    mism += 1
        good = words_ok and (mism == 0)
        ok = ok and good
        rec[f"{n1}x{n2}x{n3}"] = dict(pairs=total, mismatches=mism,
                                      words=nwords, expected_words=exp_words,
                                      full_sweep=True)
    # tier 2: larger tuples, representative pairs per diff type,
    # independent per-pair brute count
    rng = random.Random(11)
    for (n1, n2, n3) in [(3, 5, 7), (5, 5, 5), (3, 3, 9), (5, 7, 9), (3, 3, 11), (7, 7, 3)]:
        mism = 0
        total = 0
        for diff in itertools.product([False, True], repeat=3):
            if not any(diff):
                continue
            made = 0
            tries = 0
            while made < 8 and tries < 500:
                tries += 1
                p1 = (rng.randrange(n1), rng.randrange(n2), rng.randrange(n3))
                p2 = [rng.randrange(n1), rng.randrange(n2), rng.randrange(n3)]
                for r in range(3):
                    if not diff[r]:
                        p2[r] = p1[r]
                p2 = tuple(p2)
                if p1 == p2:
                    continue
                made += 1
                total += 1
                c = pair_count_brute3(n1, n2, n3, p1, p2)
                if c != predicted_count3(n1, n2, n3, p1, p2):
                    mism += 1
        good = (mism == 0)
        ok = ok and good
        rec[f"{n1}x{n2}x{n3}"] = dict(pairs=total, mismatches=mism, full_sweep=False)
    # collision structure: delta=1 values collide exactly for equal sizes;
    # delta=1 values even; delta=2 values odd (sizes all odd); delta=3 odd
    coll_ok = True
    for (n1, n2, n3) in [(3, 3, 5), (3, 3, 3), (5, 5, 3), (3, 5, 7), (3, 7, 7), (5, 5, 5)]:
        sizes = [n1, n2, n3]
        v = []
        for r in range(3):
            p2 = [0, 0, 0]
            p2[r] = 1
            v.append(predicted_count3(n1, n2, n3, (0, 0, 0), tuple(p2)))
        for r in range(3):
            if v[r] % 2 != 0:
                coll_ok = False
            for s2 in range(r + 1, 3):
                if (v[r] == v[s2]) != (sizes[r] == sizes[s2]):
                    coll_ok = False
    rec["collision_structure"] = bool(coll_ok)
    ok = ok and coll_ok
    RESULT["T3_paircounts"] = dict(ok=ok, tuples=rec)
    log(f"T3 pair counts: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- T4 reconstruction

def all_pair_counts(n1, n2, n3):
    return full_pair_counts(n1, n2, n3)

def maximal_cliques(N, rel):
    """All maximal cliques of the graph given by rel (set of frozenset pairs).
    Standard Bron-Kerbosch with Tomita pivoting."""
    adj = [set() for _ in range(N)]
    for e in rel:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    cliques = []
    def bk(clq, cand, excl):
        if not cand and not excl:
            cliques.append(frozenset(clq))
            return
        pivot = max(cand | excl, key=lambda u: len(adj[u] & cand))
        for v in sorted(cand - adj[pivot]):
            bk(clq + [v], cand & adj[v], excl & adj[v])
            cand.remove(v)
            excl.add(v)
    bk([], set(range(N)), set())
    return cliques

def s_t4_reconstruction():
    rec = {}
    ok = True
    for (n1, n2, n3) in [(3, 3, 3), (3, 3, 5), (5, 5, 3), (3, 5, 5), (3, 5, 7)]:
        sizes = [n1, n2, n3]
        counts = all_pair_counts(n1, n2, n3)
        vals = sorted(set(counts.values()))
        d1vals = {v for v in vals if v % 2 == 0}
        rel = set()
        for (t1, t2), c in counts.items():
            if c in d1vals:
                rel.add(frozenset((t1, t2)))
        N = n1 * n2 * n3
        lines = maximal_cliques(N, rel)
        # expected lines: axis-r lines: fix coords s,t
        expected = set()
        for r in range(3):
            s, t = [x for x in range(3) if x != r]
            for a in range(sizes[s]):
                for b in range(sizes[t]):
                    ln = set()
                    for x in range(sizes[r]):
                        p = [0, 0, 0]
                        p[r] = x; p[s] = a; p[t] = b
                        ln.add(cell(p[0], p[1], p[2], n2, n3))
                    expected.add(frozenset(ln))
        match = (set(lines) == expected)
        # axis recovery: L R L' iff disjoint AND (#lines crossing both) != 1.
        # same-axis disjoint pairs have 0 (both fixed coords differ) or
        # n_r >= 3 (one fixed coord shared) common crossing lines; disjoint
        # cross-axis pairs have EXACTLY 1 (the third-axis line through the
        # two fixed coordinates).  Hence R-edges exist exactly within axis
        # classes and R-components are the axis classes.
        parent = list(range(len(lines)))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def common_crossings(La, Lb):
            cnt = 0
            for M in lines:
                if (M & La) and (M & Lb):
                    cnt += 1
            return cnt
        axis_ok = True
        for a in range(len(lines)):
            for b in range(a + 1, len(lines)):
                if lines[a] & lines[b]:
                    continue  # crossing pairs are never R-adjacent
                cc = common_crossings(lines[a], lines[b])
                same_axis_expected = None  # filled below via expected sets
                # R-edge iff cc != 1
                if cc != 1:
                    ra, rb = find(a), find(b)
                    if ra != rb:
                        parent[ra] = rb
        # expected axis classes as sets of line indices
        exp_axis_sets = []
        for r in range(3):
            s_ax, t_ax = [x for x in range(3) if x != r]
            cls = set()
            for a2 in range(sizes[s_ax]):
                for b2 in range(sizes[t_ax]):
                    ln = set()
                    for x in range(sizes[r]):
                        p = [0, 0, 0]
                        p[r] = x; p[s_ax] = a2; p[t_ax] = b2
                        ln.add(cell(p[0], p[1], p[2], n2, n3))
                    cls.add(frozenset(ln))
            exp_axis_sets.append(cls)
        # group recovered lines by component
        comp_of = {}
        for i, ln in enumerate(lines):
            comp_of.setdefault(find(i), set()).add(ln)
        recovered = sorted(sorted(map(sorted, c)) for c in comp_of.values())
        expected = sorted(sorted(map(sorted, c)) for c in exp_axis_sets)
        axis_ok = (recovered == expected)
        # additionally: every R-edge must be within one expected axis class
        for a in range(len(lines)):
            for b in range(a + 1, len(lines)):
                if lines[a] & lines[b]:
                    continue
                cc = common_crossings(lines[a], lines[b])
                same = any((lines[a] in c and lines[b] in c) for c in exp_axis_sets)
                if (cc != 1) != same:
                    axis_ok = False
        good = match and axis_ok
        ok = ok and good
        rec[f"{n1}x{n2}x{n3}"] = dict(nlines=len(lines), lines_match=bool(match),
                                      axis_recovery_ok=bool(axis_ok),
                                      n_axis_classes=len(comp_of))
    RESULT["T4_reconstruction"] = dict(ok=ok, tuples=rec)
    log(f"T4 reconstruction: {'PASS' if ok else 'FAIL'} (5 tuples)")
    return ok

# ---------------------------------------------------------------- T5 Aut membership

def permute_word(w, perm):
    out = 0
    for t in range(len(perm)):
        if (w >> t) & 1:
            out |= 1 << perm[t]
    return out

def coord_perm3(n1, n2, n3, rho1, rho2, rho3, axis_swap=None):
    """phi(i,j,k) = (rho1(i), rho2(j), rho3(k)), then optional axis swap."""
    out = [0] * (n1 * n2 * n3)
    for i in range(n1):
        for j in range(n2):
            for k in range(n3):
                p = (rho1[i], rho2[j], rho3[k])
                if axis_swap is not None:
                    p = tuple(p[axis_swap[x]] for x in range(3))
                out[cell(i, j, k, n2, n3)] = cell(p[0], p[1], p[2], n2, n3)
    return out

def is_aut3(pm, G):
    return all(in_span(permute_word(g, pm), G) for g in G)

def s_t5_aut_membership():
    rec = {}
    ok = True
    rng = random.Random(2024)
    cases = [(3, 3, 3, (0, 1, 2)), (3, 3, 3, (0, 2, 1)), (3, 3, 3, (1, 0, 2)),
             (3, 3, 5, (0, 1, 2)), (3, 3, 5, (1, 0, 2)),
             (5, 5, 3, (0, 1, 2)), (5, 5, 3, (1, 0, 2)),
             (3, 5, 7, (0, 1, 2))]
    for (n1, n2, n3, swap) in cases:
        G = grid3_basis(n1, n2, n3)
        good = True
        for _ in range(3):
            rho1 = list(range(n1)); rng.shuffle(rho1)
            rho2 = list(range(n2)); rng.shuffle(rho2)
            rho3 = list(range(n3)); rng.shuffle(rho3)
            pm = coord_perm3(n1, n2, n3, rho1, rho2, rho3,
                             swap if swap != (0, 1, 2) else None)
            good = good and is_aut3(pm, G)
        rec[f"{n1}x{n2}x{n3}_swap{swap}"] = dict(in_aut=bool(good))
        ok = ok and good
    for (n1, n2, n3) in [(3, 3, 5), (3, 5, 7), (3, 3, 3)]:
        G = grid3_basis(n1, n2, n3)
        allbad = True
        for _ in range(5):
            pm = list(range(n1 * n2 * n3))
            rng.shuffle(pm)
            if is_aut3(pm, G):
                allbad = False
        rec[f"random_nonaut_{n1}x{n2}x{n3}"] = dict(none_in_aut=bool(allbad))
        ok = ok and allbad
    RESULT["T5_aut_membership"] = dict(ok=ok, rec=rec)
    log(f"T5 Aut membership: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- T6 census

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

def orbit_sizes(perm, N):
    seen = [False] * N
    out = Counter()
    for s in range(N):
        if not seen[s]:
            l = 0
            t = s
            while not seen[t]:
                seen[t] = True
                t = perm[t]
                l += 1
            out[l] += 1
    return out

def s_t6_census():
    rec = {}
    ok = True
    exhaustive = [(3, 3, 3), (3, 3, 5), (5, 5, 3), (3, 3, 7)]
    for (n1, n2, n3) in exhaustive:
        N = n1 * n2 * n3
        sizes = [n1, n2, n3]
        swaps = [p for p in itertools.permutations(range(3))
                 if all(sizes[p[x]] == sizes[x] for x in range(3))]
        cnt_single = 0
        total = 0
        for swap in swaps:
            for rho1 in itertools.permutations(range(n1)):
                for rho2 in itertools.permutations(range(n2)):
                    for rho3 in itertools.permutations(range(n3)):
                        pm = coord_perm3(n1, n2, n3, list(rho1), list(rho2),
                                         list(rho3),
                                         swap if swap != (0, 1, 2) else None)
                        total += 1
                        if cycle_count(pm, N) == 1:
                            cnt_single += 1
        good = (cnt_single == 0)
        ok = ok and good
        rec[f"{n1}x{n2}x{n3}"] = dict(exhaustive=True, total=total, single_ncycles=cnt_single)
    rng = random.Random(555)
    for (n1, n2, n3) in [(3, 7, 7), (5, 5, 5)]:
        N = n1 * n2 * n3
        sizes = [n1, n2, n3]
        swaps = [p for p in itertools.permutations(range(3))
                 if all(sizes[p[x]] == sizes[x] for x in range(3))]
        cnt_single = 0
        total = 20000
        for _ in range(total):
            swap = rng.choice(swaps)
            rho1 = list(range(n1)); rng.shuffle(rho1)
            rho2 = list(range(n2)); rng.shuffle(rho2)
            rho3 = list(range(n3)); rng.shuffle(rho3)
            pm = coord_perm3(n1, n2, n3, rho1, rho2, rho3,
                             swap if swap != (0, 1, 2) else None)
            if cycle_count(pm, N) == 1:
                cnt_single += 1
        good = (cnt_single == 0)
        ok = ok and good
        rec[f"{n1}x{n2}x{n3}"] = dict(exhaustive=False, total=total, single_ncycles=cnt_single)
    # structure identities used in the non-cyclicity proof, on samples:
    # sigma with transposition swap (1,0,2): sigma(i,j,k) = (rho2(j), rho1(i), rho3(k)),
    #   sigma^2 = pure product (rho2.rho1, rho1.rho2, rho3^2)  [exact identity]
    #   every orbit of sigma^2 has size lcm(|c1|,|c2|,|c3|) <= n*m < N = n^2*m,
    #   so sigma^2 is never an N-cycle; N odd hence sigma N-cycle would force
    #   sigma^2 to be an N-cycle.  Contradiction.
    conj_ok = True
    for _ in range(30):
        n = rng.choice([3, 5])
        m = rng.choice([3, 5, 7])
        rho1 = list(range(n)); rng.shuffle(rho1)
        rho2 = list(range(n)); rng.shuffle(rho2)
        rho3 = list(range(m)); rng.shuffle(rho3)
        pm = coord_perm3(n, n, m, rho1, rho2, rho3, (1, 0, 2))
        N = n * n * m
        pm2 = [pm[pm[t]] for t in range(N)]
        a1 = [rho2[rho1[i]] for i in range(n)]
        a2 = [rho1[rho2[i]] for i in range(n)]
        b = [rho3[rho3[k]] for k in range(m)]
        aa = coord_perm3(n, n, m, a1, a2, b)
        osz = orbit_sizes(pm2, N)
        conj_ok = conj_ok and (pm2 == aa)
        # every orbit of the pure product has size lcm(|c1|,|c2|,|c3|) with
        # |c1|,|c2| <= n, |c3| <= m; lcm = n^2 m would force |c1| = |c2| = n
        # pairwise coprime, impossible (gcd(n, n) = n >= 3).  Hence max orbit
        # < N: sigma^2 is never an N-cycle, so neither is sigma (N odd).
        conj_ok = conj_ok and (max(osz) < N)
    rec["sigma2_transposition_identity"] = bool(conj_ok)
    ok = ok and conj_ok
    # sigma with 3-cycle swap (1,2,0): sigma(i,j,k) = (rho2(j), rho3(k), rho1(i)),
    #   sigma^3 = pure product (rho2.rho3.rho1, rho3.rho1.rho2, rho1.rho2.rho3)
    #   every orbit of sigma^3 has size <= n.  If sigma were an N-cycle (N=n^3),
    #   all orbits of sigma^3 would have size N/gcd(3,N) in {n^3, n^3/3};
    #   both exceed n for n >= 3.  Contradiction.
    conj3_ok = True
    for _ in range(20):
        n = rng.choice([3, 5])
        rho1 = list(range(n)); rng.shuffle(rho1)
        rho2 = list(range(n)); rng.shuffle(rho2)
        rho3 = list(range(n)); rng.shuffle(rho3)
        pm = coord_perm3(n, n, n, rho1, rho2, rho3, (1, 2, 0))
        N = n ** 3
        pm3 = [pm[pm[pm[t]]] for t in range(N)]
        g1 = [rho2[rho3[rho1[i]]] for i in range(n)]
        g2 = [rho3[rho1[rho2[i]]] for i in range(n)]
        g3 = [rho1[rho2[rho3[i]]] for i in range(n)]
        aa = coord_perm3(n, n, n, g1, g2, g3)
        osz = orbit_sizes(pm3, N)
        need = N // math.gcd(3, N)
        conj3_ok = conj3_ok and (pm3 == aa)
        # orbit sizes are lcm(|c1|,|c2|,|c3|) with each |c_r| <= n.  If sigma
        # were an N-cycle, ALL orbits of sigma^3 would have size exactly
        # N/gcd(3,N) in {n^3, n^3/3}.  But n^3 needs lcm = n.n.n with
        # |c_r| = n pairwise coprime (impossible), and n^3/3 needs some
        # |c_r| carrying a prime-power p^(3 v_p(n) - [p=3]) > p^v_p(n).
        # Both impossible: max orbit < N/gcd(3, N) always.
        conj3_ok = conj3_ok and (max(osz) < need)
    rec["sigma3_3cycle_identity"] = bool(conj3_ok)
    ok = ok and conj3_ok
    RESULT["T6_census"] = dict(ok=ok, rec=rec)
    log(f"T6 census: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- T7 constructive controls

def crt_relabel3(n1, n2, n3):
    N = n1 * n2 * n3
    m = [n1, n2, n3]
    out = []
    for i in range(n1):
        for j in range(n2):
            for k in range(n3):
                t = 0
                for r, c in enumerate((i, j, k)):
                    Mr = N // m[r]
                    t += c * Mr * pow(Mr, -1, m[r])
                out.append(t % N)
    assert len(set(out)) == N
    return out

def s_t7_controls():
    rec = {}
    ok = True
    for (n1, n2, n3) in [(3, 5, 7), (3, 5, 11), (5, 7, 9)]:
        for p in [(n1, n2), (n1, n3), (n2, n3)]:
            assert math.gcd(*p) == 1, (n1, n2, n3)
        N = n1 * n2 * n3
        G = grid3_basis(n1, n2, n3)
        rl = crt_relabel3(n1, n2, n3)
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
        rec[f"{n1}x{n2}x{n3}"] = dict(shift_invariant=bool(good))
    n1, n2, n3 = 3, 5, 7
    N = 105
    cnt = 0
    single = 0
    for rho1 in itertools.permutations(range(3)):
        if cycle_count(list(rho1), 3) != 1:
            continue
        for rho2 in itertools.permutations(range(5)):
            if cycle_count(list(rho2), 5) != 1:
                continue
            for rho3 in itertools.permutations(range(7)):
                if cycle_count(list(rho3), 7) != 1:
                    continue
                pm = coord_perm3(n1, n2, n3, list(rho1), list(rho2), list(rho3))
                cnt += 1
                if cycle_count(pm, N) == 1:
                    single += 1
    good = (cnt == 2 * 24 * 720) and (single == cnt)
    ok = ok and good
    rec["fullcycle_3x5x7"] = dict(total=cnt, single=single)
    RESULT["T7_controls"] = dict(ok=ok, rec=rec)
    log(f"T7 constructive controls: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- T8 orbit formula

def s_t8_orbit_formula():
    rec = {}
    rng = random.Random(88)
    ok = True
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
    for _ in range(80):
        ns = [rng.randint(2, 6) for _ in range(3)]
        rhos = []
        for n in ns:
            r = list(range(n)); rng.shuffle(r)
            rhos.append(r)
        pm = coord_perm3(ns[0], ns[1], ns[2], rhos[0], rhos[1], rhos[2])
        actual = cycle_count(pm, ns[0] * ns[1] * ns[2])
        cs = [cycles_of(rhos[i], ns[i]) for i in range(3)]
        f = 0
        for c1 in cs[0]:
            for c2 in cs[1]:
                for c3 in cs[2]:
                    f += c1 * c2 * c3 // math.lcm(c1, c2, c3)
        ok = ok and (actual == f)
    rec["orbit_formula_samples"] = bool(ok)
    RESULT["T8_orbit_formula"] = dict(ok=ok, samples=80)
    log(f"T8 orbit formula: {'PASS' if ok else 'FAIL'}")
    return ok

# ---------------------------------------------------------------- main

def main():
    log("K3235 (provisional) k=3 grid gcd classification verifier v1")
    all_ok = True
    all_ok &= s_t1_structure()
    all_ok &= s_t2_weight4()
    all_ok &= s_t3_paircounts()
    all_ok &= s_t4_reconstruction()
    all_ok &= s_t5_aut_membership()
    all_ok &= s_t6_census()
    all_ok &= s_t7_controls()
    all_ok &= s_t8_orbit_formula()
    RESULT["overall"] = dict(ok=bool(all_ok), elapsed_sec=round(time.time() - T0, 1))
    with open("grid3_gcd_k3_verify.json", "w") as f:
        json.dump(RESULT, f, indent=1, sort_keys=True)
    log(f"RESULT: {'ALL PASS' if all_ok else 'FAIL'}  elapsed {time.time()-T0:.1f}s")
    sys.exit(0 if all_ok else 1)

if __name__ == "__main__":
    main()
