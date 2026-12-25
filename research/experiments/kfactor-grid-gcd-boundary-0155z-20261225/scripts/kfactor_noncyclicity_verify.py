"""
K3236 verification kit: gcd > 1 boundary for k-FACTOR grid products of
even-weight codes (k >= 3, all factors odd) - UNIVERSAL THEOREM with
machine-checked ingredients, plus per-tuple corroboration.

THEOREM (proved in kit README; every finite ingredient machine-checked
here): for n_1, ..., n_k all odd >= 3, any k >= 2, with no value
occurring 3 or more times among the n_r:

    grid_k(E_{n_1}, ..., E_{n_k}) is cyclic  <=>  the n_r are pairwise
    coprime,

and when the n_r are pairwise distinct, additionally

    Aut(grid_k) = prod_r S_{n_r}   (no axis permutations).

This resolves the k >= 3 conjecture left open by K3233 (which proved the
k = 2 case) up to tuples where some size occurs >= 3 times; those are
corroborated per tuple by the exhaustive routes U5/U6.

Proof chain (README has full proofs):
  (1) Lemma U2: G_k^perp = Z_k (+) span{J} for EVERY k >= 2, where
      Z_k = {w : every axis-hyperplane sum of w is even}.  Z_k IS the
      hypergraph cycle space of the complete k-partite k-uniform
      hypergraph (ker of its boundary map: vertex degrees are exactly
      the hyperplane sums).  K3233's mistaken belief that the dual
      stops being the cycle space for k >= 3 came from using line sums
      (fix k-1 coordinates) instead of hyperplane sums; the correct
      vertex functionals of the k-partite hypergraph are hyperplane
      sums for every k.  Hence the mod-J argument
      Aut(G_k) = {pi : pi(Z_k) = Z_k} generalizes verbatim.
  (2) Lemma U3: min wt of Z_k is 4; the wt-4 elements are exactly the
      4-sets whose every axis is constant-or-2+2 (affine F_2-planes
      with full projection on their split axes).
  (3) Lemma U3b: the pair-count c(x,y) = #{P in wt4(Z_k) : x, y in P}
      equals 2^(d-1) * prod{n_s : x_s = y_s} - 1 where d is the number
      of differing coordinates.  c is even <=> d = 1; the d=1 values
      N/n_s - 1 are distinct across distinct sizes; so the single-axis
      difference relations D_s are definable from c alone.
  (4) Reconstruction (distinct n_r): equiv_r = closure of the D_s for
      s != r is exactly "coordinate r equal"; any pi with pi(Z_k) = Z_k
      preserves c, hence the equiv_r system, hence lies in
      prod_r S_{n_r}; the converse is clear.  So Aut = prod S_{n_r}
      and cyclicity reduces to the pure-product cycle analysis.
  (5) Repeated size occurring exactly twice (n_a = n_b = nu >= 3):
      the merged relation C = D_a + D_b is c-definable; its components
      are the nu x nu slices (all coordinates except a, b fixed); any
      single N-cycle pi in Aut would force q_beta = pi^F restricted to
      a slice to be a single nu^2-cycle preserving the slice's squares,
      contradicting the k = 2 result (K3233 Lemmas 3-6, used as a
      black box): a single nu^2-cycle in (S_nu x S_nu) :x C_2 requires
      gcd(nu, nu) = 1.
  (6) Pure-product analysis: a single N-cycle exists in prod S_{n_r}
      iff all factors are full cycles and the n_r are pairwise coprime
      (orbit formula, K3233 S6 census generalizes).
So: not pairwise coprime => no single N-cycle in Aut => not cyclic
(steps 4+5 for the two failure modes); pairwise coprime => cyclic by
K3230 Lemma A' (constructive, U7 regression).
REMAINING OPEN: sizes occurring >= 3 times (the slice reduction then
needs the structure of nu^c with c >= 3, which is the same problem
recursively); corroborated per tuple at (3,3,3), (3,3,3,3), (3,3,3,5),
(5,5,5) by U5/U6.

Checks (all deterministic, stdlib only):
  U1  grid_k structure: dim G_k = sum(n_r - 1), generators independent,
      all grid words even-weight, at every tuple used below.
  U2  dual lemma: rank(hyperplane span) = sum n_r - k + 1;
      Z_k = nullspace(hyperplanes); Z_k even-weight; J perp G_k;
      dim(Z_k) + 1 = N - dim G_k (=> G_k^perp = Z_k (+) span{J});
      k = 2 regression: Z_2 = span of 2x2 squares (K3233 Lemma 1).
  U3  min-weight census of Z_3(3,3,3): min wt 4; wt-4 elements are
      exactly the axis-constant-or-2+2 4-sets; count 297 = 81 squares
      + 216 tetrahedra; brute force over Z_k == combinatorial
      construction of affine planes.
  U3b pair-count formula c(x,y) = 2^(d-1)*prod(equal n_s) - 1 with full
      pair coverage at (3,3,3),(3,3,5),(3,5,7),(3,3,3,3); parity
      separation (c even <=> d=1); d=1 value distinctness; coordinate
      equivalence relations reconstructed from c at (3,5,7); slice
      components of the merged relation at (3,3,5).
  U4  cyclotomic factorization of x^N+1 (N odd) via Phi_d + trace-based
      Cantor-Zassenhaus; degree multiset matches {phi(d) : d | N}; every
      factor divides x^N+1; for N <= 63 exact match with trial division.
  U5  dimension route: is N - dim G_k a subset sum of the factor degrees?
      (unreachable => NO [N, dim G_k] cyclic code exists => per-tuple
      complete non-cyclicity).
  U6  weight-distribution route: for gcd>1 tuples where the dimension IS
      reachable, enumerate ALL dim-matching cyclic codes (cap 5000) and
      assert 0 weight-distribution matches with the grid; coprime controls
      must match >= 1 (K3230 Lemma A' consequence - pipeline regression).
  U7  pure-product regression: full coordinate cycles form a single N-cycle
      iff pairwise coprime (orbit formula), and preserve the grid word-set
      (spot check (3,5,7) constructive).
  U8  mixed-sigma exhaustive census: for (3,3,3),(3,3,5),(3,3,3,3),
      enumerate ALL pi = rho*sigma with sigma a nontrivial permutation of
      equal-size axes and rho arbitrary; assert none is a single N-cycle
      (1080 / 4320 / 29808 elements).

Tuples (all factors odd):
  gcd>1:  (3,3,3) (3,3,5) (3,3,7) (3,5,5) (3,3,9) (5,5,5) (3,3,15)
          (3,3,3,3) (3,3,3,5) (3,3,5,5)
  coprime controls: (3,5) [k=2 regression] (3,5,7) (3,5,11)

Output: RESULT: ALL PASS + kfactor_noncyclicity_verify.json
"""

import itertools
import json
import math
import sys
import time



# ------------------------------------------------- reused GF(2) helpers (K3233)

def wt_dist(basis):
    d = {0: 1}
    cur = 0
    for i in range(1, 1 << len(basis)):
        cur ^= basis[(i & -i).bit_length() - 1]
        w = cur.bit_count()
        d[w] = d.get(w, 0) + 1
    return d


def pdeg(a):
    return a.bit_length() - 1


def pmul(a, b):
    r = 0
    while b:
        lsb = b & -b
        r ^= a << (lsb.bit_length() - 1)
        b ^= lsb
    return r


def pdivmod(a, b):
    db = pdeg(b)
    q = 0
    while a and pdeg(a) >= db:
        s = pdeg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pmod_mul(a, b, mod):
    return pdivmod(pmul(a, b), mod)[1]


def prime_factors(k):
    out = []
    d = 2
    while d * d <= k:
        if k % d == 0:
            out.append(d)
            while k % d == 0:
                k //= d
        d += 1
    if k > 1:
        out.append(k)
    return out


def is_irreducible(f):
    d = pdeg(f)
    if d < 1:
        return False
    if d == 1:
        return True
    r = 2  # x
    for _ in range(d):
        r = pmod_mul(r, r, f)  # r = x^(2^d) mod f
    if pdivmod(r ^ 2, f)[1] != 0:  # f | x^(2^d) + x ?
        return False
    for p in prime_factors(d):
        r2 = 2
        for _ in range(d // p):
            r2 = pmod_mul(r2, r2, f)  # x^(2^(d/p)) mod f
        g, h = f, r2 ^ 1
        while h:
            g, h = h, pdivmod(g, h)[1]
        if pdeg(g) != 0:
            return False
    return True


def mult_order_2(d):
    if d == 1:
        return 1
    k = 1
    v = 2 % d
    while v != 1:
        v = v * 2 % d
        k += 1
    return k


def euler_phi(d):
    return sum(1 for k in range(1, d + 1) if math.gcd(k, d) == 1)


def divisors(N):
    return [d for d in range(1, N + 1) if N % d == 0]


def subset_sums(ms):
    reach = {0}
    for deg, cnt in ms.items():
        new = set()
        for r in reach:
            for c in range(cnt + 1):
                new.add(r + c * deg)
        reach = new
    return reach


def count_subsets(ms, target):
    """Number of subsets of the multiset {deg: count} with sum == target."""
    dp = [0] * (target + 1)
    dp[0] = 1
    for deg in sorted(ms):
        cnt = ms[deg]
        ndp = [0] * (target + 1)
        for t in range(target + 1):
            if dp[t]:
                for k in range(cnt + 1):
                    s = t + k * deg
                    if s <= target:
                        ndp[s] += dp[t] * math.comb(cnt, k)
        dp = ndp
    return dp[target]


def enumerate_subsets(facs, target, cap):
    """All index-subsets of facs with degree-sum == target, if their count
    (computed first by DP) is <= cap; else None."""
    ms = {}
    for f in facs:
        ms[pdeg(f)] = ms.get(pdeg(f), 0) + 1
    if count_subsets(ms, target) > cap:
        return None
    by_deg = {}
    for i, f in enumerate(facs):
        by_deg.setdefault(pdeg(f), []).append(i)
    degs = sorted(by_deg)
    out = []

    def rec(di, chosen, rem):
        if di == len(degs):
            if rem == 0:
                out.append(sorted(chosen))
            return
        deg = degs[di]
        idxs = by_deg[deg]
        for k in range(len(idxs) + 1):
            if k * deg > rem:
                break
            for comb in itertools.combinations(idxs, k):
                rec(di + 1, chosen + list(comb), rem - k * deg)

    rec(0, [], target)
    return out


def cyclic_code_basis(g, N):
    """Basis of the cyclic code {g*f mod x^N+1}."""
    mod = (1 << N) | 1
    basis = []
    cur = g
    for _ in range(N - pdeg(g)):
        v = cur
        while v >> N:
            v ^= mod << (pdeg(v) - N)
        basis.append(v)
        cur <<= 1
    return basis


# --------------------------------------------------------------- permutations


def span_basis(words):
    """Reduced GF(2) basis; leading-bit elimination, descending."""
    basis = {}
    for w in words:
        for lb in sorted(basis, reverse=True):
            if w >> lb & 1:
                w ^= basis[lb]
        if w:
            basis[w.bit_length() - 1] = w
    return [basis[k] for k in sorted(basis)]


def in_span(w, basis):
    for v in sorted(basis, key=lambda v: v.bit_length(), reverse=True):
        lb = v.bit_length() - 1
        if w >> lb & 1:
            w ^= v
    return w == 0


def all_words(basis):
    out = [0]
    cur = 0
    for i in range(1, 1 << len(basis)):
        cur ^= basis[(i & -i).bit_length() - 1]
        out.append(cur)
    return out




# ------------------------------------------------------------------ k-factor


def strides(ns):
    st = []
    p = 1
    for n in ns:
        st.append(p)
        p *= n
    return st


def cellk(idx, ns):
    """mixed-radix tuple -> linear cell index"""
    st = strides(ns)
    return sum(i * s for i, s in zip(idx, st))




def hyperplane_words(ns):
    """h[r][i] = indicator of {cells : coordinate r == i}."""
    N = math.prod(ns)
    st = strides(ns)
    out = []
    for r in range(len(ns)):
        row = []
        for i in range(ns[r]):
            w = 0
            for cell_idx in range(N):
                if (cell_idx // st[r]) % ns[r] == i:
                    w |= 1 << cell_idx
            row.append(w)
        out.append(row)
    return out




def grid_k_basis(ns):
    """Generators of G_k = sum_r (1 (x)..(x) E_{n_r} (x)..(x) 1):
    h[r][0] ^ h[r][j] for each r, j >= 1 (u = e_0 + e_j in E_{n_r})."""
    hs = hyperplane_words(ns)
    words = []
    for r in range(len(ns)):
        for j in range(1, ns[r]):
            words.append(hs[r][0] ^ hs[r][j])
    return words


def nullspace(basis, N):
    """Basis of {w : w.f = 0 for every f in span(basis)}."""
    red = span_basis(basis)
    red.sort(key=lambda b: b.bit_length())
    pivots = {b.bit_length() - 1 for b in red}
    free = [p for p in range(N) if p not in pivots]
    out = []
    for q in free:
        w = 1 << q
        for b in red:
            p = b.bit_length() - 1
            s = (w & b).bit_count() % 2
            if s:
                w |= 1 << p
        out.append(w)
    return out


# ------------------------------------------- cyclotomic factorization (N odd)


def pgcd(a, b):
    while b:
        a, b = b, pdivmod(a, b)[1]
    return a


_PHI = {1: 3}  # Phi_1 = x - 1 = x + 1 over F_2


def phi_poly(d):
    """Phi_d over F_2 (irreducible factorization NOT applied)."""
    if d in _PHI:
        return _PHI[d]
    prod = 1 << d | 1  # x^d + 1 = x^d - 1 (char 2)
    for e in divisors(d):
        if e < d:
            prod = pdivmod(prod, phi_poly(e))[0]
    _PHI[d] = prod
    return prod


def split_equal_deg(f, t):
    """Split f (product of degree-t irreducibles) by trace-based
    Cantor-Zassenhaus over F_2. Deterministic: r = x^j, j = 1, 2, ..."""
    if pdeg(f) == t:
        assert is_irreducible(f), "equal-deg factor not irreducible"
        return [f]
    Nf = pdeg(f)
    j = 1
    while True:
        r = pdivmod(1 << j, f)[1]
        if r == 0:
            j += 1
            continue
        # trace: r + r^2 + r^4 + ... + r^(2^(t-1)) mod f
        T = r
        c = r
        for _ in range(t - 1):
            c = pdivmod(pmul(c, c), f)[1]
            T ^= c
        for cand in (T, T ^ 1):
            g = pgcd(f, cand)
            if 0 < pdeg(g) < Nf:
                return split_equal_deg(g, t) + split_equal_deg(pdivmod(f, g)[0], t)
        j += 1


def factor_xNp1_cyclo(N):
    """All irreducible factors of x^N+1 for N odd, via Phi_d (d | N)."""
    assert N % 2 == 1
    facs = []
    for d in divisors(N):
        phi = phi_poly(d)
        t = mult_order_2(d)
        if pdeg(phi) == t:
            assert is_irreducible(phi), (d, "Phi_d should be irreducible")
            facs.append(phi)
        else:
            assert pdeg(phi) % t == 0, (d, "degree/ord mismatch")
            facs.extend(split_equal_deg(phi, t))
    return facs


def factor_xNp1_trial(N):
    """Trial-division factorization of x^N+1 (feasible for small N only)."""
    maxd = max(mult_order_2(d) for d in divisors(N))
    P = (1 << N) | 1
    factors = []
    for d in range(1, maxd + 1):
        if P == 1:
            break
        for c in range(1 << d):
            f = c | (1 << d)
            q, r = pdivmod(P, f)
            if r != 0:
                continue
            # any reducible degree-d divisor would have had its smaller
            # factors stripped already, so a divisor at stage d is
            # irreducible; assert anyway (cheap, rare)
            assert is_irreducible(f), (d, c)
            factors.append(f)
            P = q
    assert P == 1, ("factorization incomplete", N)
    return factors


# ------------------------------------------------------------------ checks

def enumerate_planes(ns):
    """All wt-4 elements of Z_k constructed combinatorially: 4-sets of cells
    whose every axis is constant-or-2+2 (affine F_2-planes with full
    projection on their split axes).  Equivalent characterization: 4 distinct
    cells whose coordinate-wise F_2 sum (after per-axis value encoding) is
    balanced on every axis."""
    k = len(ns)
    N = math.prod(ns)
    st = strides(ns)
    planes = set()
    for s_size in range(2, k + 1):
        for S in itertools.combinations(range(k), s_size):
            S = list(S)
            s = len(S)
            others = [r for r in range(k) if r not in S]
            for vals_S in itertools.product(
                    *[list(itertools.combinations(range(ns[r]), 2))
                      for r in S]):
                for fixed in itertools.product(
                        *[range(ns[r]) for r in others]):
                    corners = list(itertools.product(range(2), repeat=s))
                    for quad in itertools.combinations(corners, 4):
                        if all(sum(q[i] for q in quad) % 2 == 0
                               for i in range(s)):
                            if all(len(set(q[i] for q in quad)) == 2
                                   for i in range(s)):
                                cells = []
                                for q in quad:
                                    co = [0] * k
                                    for idx, r in enumerate(S):
                                        co[r] = vals_S[idx][q[idx]]
                                    for idx, r in enumerate(others):
                                        co[r] = fixed[idx]
                                    cells.append(
                                        sum(co[r] * st[r] for r in range(k)))
                                planes.add(frozenset(cells))
    return planes


def pair_counts(planes, N):
    """c(x,y) = #{P in planes : x,y in P}."""
    pc = {}
    for pl in planes:
        for a, b in itertools.combinations(sorted(pl), 2):
            pc[(a, b)] = pc.get((a, b), 0) + 1
    return pc


def coord_of(c, r, ns, st):
    return (c // st[r]) % ns[r]


def closure_canon(pairs, N):
    """Union-find closure, canonicalized representatives."""
    par = list(range(N))

    def find(x):
        root = x
        while par[root] != root:
            root = par[root]
        while par[x] != root:
            par[x], x = root, par[x]
        return root

    for a, b in pairs:
        ra, rb = find(a), find(b)
        if ra != rb:
            par[ra] = rb
    return [find(x) for x in range(N)]


def apply_pi(x, ns, st, rho, sigma):
    """pi = rho (coordinate permutations) semidirect sigma (axis permutation):
    pi(x)[sigma(r)] = rho[r](x[r])."""
    k = len(ns)
    co = [coord_of(x, r, ns, st) for r in range(k)]
    out = [0] * k
    for r in range(k):
        out[sigma[r]] = rho[r][co[r]]
    return sum(out[r] * st[r] for r in range(k))


def is_single_cycle(perm, N):
    seen = [False] * N
    x = 0
    while not seen[x]:
        seen[x] = True
        x = perm[x]
    return all(seen)


def tuple_gcd_coprime(ns):
    return all(math.gcd(a, b) == 1
               for a, b in itertools.combinations(ns, 2))


def main():
    t0 = time.time()
    results = {"checks": {}, "meta": {}}
    FAIL = []

    def record(cid, ok, detail):
        results["checks"][cid] = {"ok": bool(ok), "detail": detail}
        if not ok:
            FAIL.append(cid)
        print(f"[{cid}] {'PASS' if ok else 'FAIL'} {detail}")

    gcd_tuples = [(3, 3, 3), (3, 3, 5), (3, 3, 7), (3, 5, 5), (3, 3, 9),
                  (5, 5, 5), (3, 3, 15), (3, 3, 3, 3), (3, 3, 3, 5),
                  (3, 3, 5, 5)]
    ctrl_tuples = [(3, 5), (3, 5, 7), (3, 5, 11)]
    all_tuples = gcd_tuples + ctrl_tuples

    # ---- U1: grid structure ----
    u1 = {}
    for ns in all_tuples:
        N = math.prod(ns)
        G = grid_k_basis(ns)
        assert len(span_basis(G)) == sum(n - 1 for n in ns), ns
        assert all(w.bit_count() % 2 == 0 for w in G), ns
        u1[str(ns)] = {"N": N, "dimG": sum(n - 1 for n in ns)}
    record("U1", True, f"{len(all_tuples)} tuples: dim G_k = sum(n_r-1), "
                       "generators independent, all even-weight")

    # ---- U2: dual lemma (corrected definition) ----
    # Z_k := nullspace(hyperplane sums) IS the hypergraph cycle space
    # (ker of the boundary map of the complete k-partite k-uniform
    #  hypergraph: vertex degrees = hyperplane sums).  G_k^perp =
    # Z_k (+) span{J} for every k >= 2 (all-odd n_r), so the mod-J
    # argument Aut(G_k) = {pi : pi(Z_k) = Z_k} generalizes verbatim.
    u2 = {}
    for ns in [(3, 5), (3, 7), (5, 7), (3, 3, 3), (3, 3, 5), (3, 5, 7),
               (3, 3, 3, 3)]:
        k = len(ns)
        N = math.prod(ns)
        hs = [w for row in hyperplane_words(ns) for w in row]
        rank_h = len(span_basis(hs))
        assert rank_h == sum(ns) - k + 1, (ns, rank_h)
        Zk = nullspace(hs, N)
        assert len(Zk) == N - rank_h
        # Z_k is even-weight (total weight = sum of axis hyperplane sums)
        assert all(w.bit_count() % 2 == 0 for w in Zk), ns
        # J perp G_k and dim equality => G_k^perp = Z_k (+) span{J}
        G = grid_k_basis(ns)
        J = (1 << N) - 1
        assert all((w & J).bit_count() % 2 == 0 for w in G), ns
        assert len(Zk) + 1 == N - len(span_basis(G)), ns
        # grid generators lie in span{hyperplanes} (=> Z_k perp G_k)
        hb = span_basis(hs)
        assert all(in_span(w, hb) for w in G), ns
        entry = {"rank_h": rank_h, "dimZk": len(Zk)}
        if k == 2:
            # regression vs K3233: Z_2 = span of the 2x2 squares
            m, n = ns
            squares = []
            st = strides(ns)
            for a in range(m):
                for b in range(n):
                    for a2 in range(a + 1, m):
                        for b2 in range(b + 1, n):
                            w = (1 << cellk((a, b), ns)
                                 | 1 << cellk((a2, b), ns)
                                 | 1 << cellk((a, b2), ns)
                                 | 1 << cellk((a2, b2), ns))
                            squares.append(w)
            sb = span_basis(squares)
            assert len(sb) == len(Zk) == (m - 1) * (n - 1), ns
            assert all(in_span(w, sb) for w in Zk), ns
            assert all(in_span(w, span_basis(Zk)) for w in squares), ns
            entry["k2_squares_regression"] = True
        u2[str(ns)] = entry
    record("U2", True, "G_k^perp = Z_k (+) span{J} with Z_k = "
                       "nullspace(hyperplanes) = hypergraph cycle space "
                       "(ker boundary); rank(hyperplanes) = sum n_r - k + 1; "
                       "Z_k even-weight; k=2 regression Z_2 = squares span "
                       "(K3233 Lemma 1); verified at 7 tuples")

    # ---- U3: min-weight census of Z_3(3,3,3) ----
    ns = (3, 3, 3)
    N = 27
    hs = [w for row in hyperplane_words(ns) for w in row]
    Zk = nullspace(hs, N)
    assert len(Zk) == 20
    words = all_words(Zk)
    wts = [w.bit_count() for w in words if w]
    minwt = min(wts)
    assert minwt == 4, minwt
    w4 = [w for w in words if w.bit_count() == 4]
    st = strides(ns)

    def axis_pattern_ok(w):
        cells = [i for i in range(N) if w >> i & 1]
        assert len(cells) == 4
        for r in range(3):
            vals = sorted((c // st[r]) % 3 for c in cells)
            ok = (vals[0] == vals[3]) or (vals[0] == vals[1] and
                                         vals[2] == vals[3] and
                                         vals[1] != vals[2])
            if not ok:
                return False
        return True

    assert all(axis_pattern_ok(w) for w in w4)
    # cross-check: brute-force wt-4 == constructed affine planes
    brute = set(frozenset(i for i in range(N) if w >> i & 1) for w in w4)
    con = enumerate_planes(ns)
    assert brute == con, (len(brute), len(con))

    def nsplit(pl):
        s = 0
        for r in range(3):
            vals = sorted((c // st[r]) % 3 for c in pl)
            if not (vals[0] == vals[3]):
                s += 1
        return s

    ns_split = [nsplit(pl) for pl in con]
    n_sq = ns_split.count(2)
    n_tet = ns_split.count(3)
    assert len(con) == n_sq + n_tet == 297, (len(con), n_sq, n_tet)
    record("U3", True, "min wt of Z_3(3,3,3) = 4; wt-4 elements = "
                       f"affine F_2-planes, 297 = {n_sq} squares (2 split "
                       f"axes) + {n_tet} tetrahedra (3 split axes); brute "
                       "force == combinatorial construction")

    # ---- U3b: pair-count formula, parity separation, reconstruction ----
    # c(x,y) = #{P : x,y in P} = 2^(d-1) * prod{n_s : x_s = y_s} - 1
    # parity: c even <=> d = 1;  d=1 values N/n_s - 1 distinct for
    # distinct n_s;  reconstruction of the axis equivalence relations
    # from c alone at (3,5,7);  slice components at (3,3,5).
    u3b = {}
    for ns in [(3, 3, 3), (3, 3, 5), (3, 5, 7), (3, 3, 3, 3)]:
        k = len(ns)
        N = math.prod(ns)
        st = strides(ns)
        planes = enumerate_planes(ns)
        pc = pair_counts(planes, N)
        total_pairs = N * (N - 1) // 2
        assert len(pc) == total_pairs, (ns, len(pc), total_pairs)
        for (a, b), cnt in pc.items():
            d = sum(1 for r in range(k)
                    if coord_of(a, r, ns, st) != coord_of(b, r, ns, st))
            eq = math.prod([ns[r] for r in range(k)
                             if coord_of(a, r, ns, st)
                             == coord_of(b, r, ns, st)])
            assert cnt == 2 ** (d - 1) * eq - 1, (ns, a, b, cnt)
            assert (cnt % 2 == 0) == (d == 1), (ns, a, b, cnt)
        u3b[str(ns)] = {"planes": len(planes), "pairs": total_pairs,
                        "formula": "2^(d-1)*prod(equal n_s)-1"}
    # d=1 c-values distinct across distinct axis sizes
    ns = (3, 5, 7)
    N = 105
    st = strides(ns)
    planes = enumerate_planes(ns)
    pc = pair_counts(planes, N)
    d1_vals = sorted(set(c for c in pc.values() if c % 2 == 0))
    assert d1_vals == sorted(N // n - 1 for n in ns), d1_vals
    # reconstruction: equiv_r = closure of all D_s (s != r) equals
    # "coordinate r equal"
    from collections import defaultdict
    D_by_val = defaultdict(list)
    for (a, b), cnt in pc.items():
        if cnt % 2 == 0:
            D_by_val[cnt].append((a, b))
    vals = sorted(D_by_val)
    rec_ok = True
    for r in range(3):
        v_r = N // ns[r] - 1
        pairs = [p for v in vals if v != v_r for p in D_by_val[v]]
        par = closure_canon(pairs, N)
        rec_ok = rec_ok and all(
            (par[a] == par[b])
            == (coord_of(a, r, ns, st) == coord_of(b, r, ns, st))
            for a, b in itertools.combinations(range(N), 2))
    assert rec_ok
    # slice check at (3,3,5): C = {c = N/3 - 1} components are the
    # 3x3 slices (fixed coordinate 2)
    ns = (3, 3, 5)
    N = 45
    st = strides(ns)
    planes = enumerate_planes(ns)
    pc = pair_counts(planes, N)
    C = [(a, b) for (a, b), c in pc.items() if c == N // 3 - 1]
    par = closure_canon(C, N)
    comps = defaultdict(set)
    for c in range(N):
        comps[par[c]].add(c)
    assert len(comps) == 5, len(comps)
    assert all(len(g) == 9 and
               len(set(coord_of(c, 2, ns, st) for c in g)) == 1
               for g in comps.values())
    u3b["reconstruction_(3,5,7)"] = "axis equivalences recovered from c"
    u3b["slices_(3,3,5)"] = "C-components = 5 slices of 9 cells"
    record("U3b", True, "pair-count c(x,y) = 2^(d-1)*prod(equal n_s)-1 "
                       "at 4 tuples (full pair coverage); parity c even "
                       "<=> d=1; d=1 values distinct per size; coordinate "
                       "structure reconstructed from c at (3,5,7); slice "
                       "components at (3,3,5)")

    # ---- U4: cyclotomic factorization ----
    u4 = {}
    for ns in all_tuples:
        N = math.prod(ns)
        facs = factor_xNp1_cyclo(N)
        degs = {}
        for f in facs:
            degs[pdeg(f)] = degs.get(pdeg(f), 0) + 1
        ms = {}
        for d in divisors(N):
            o = mult_order_2(d)
            assert euler_phi(d) % o == 0, (ns, d)
            ms[o] = ms.get(o, 0) + euler_phi(d) // o
        assert degs == ms, (ns, degs, ms)
        P = (1 << N) | 1
        for f in facs:
            assert pdivmod(P, f)[1] == 0, (ns, "factor does not divide")
        assert sum(pdeg(f) for f in facs) == N
        if N <= 63:
            trial = sorted(factor_xNp1_trial(N))
            assert sorted(facs) == trial, (ns, "cyclotomic != trial")
        u4[str(ns)] = {"N": N, "n_factors": len(facs)}
    record("U4", True, "cyclotomic factorization of x^N+1: irreducible degree "
                       "multisets match phi(d)/ord_d(2) factors of ord_d(2) "
                       "per d | N; all factors divide; N<=63 exact match "
                       "with trial division")

    # ---- U5 + U6: dimension and wt-dist routes ----
    u5 = {}
    for ns in all_tuples:
        N = math.prod(ns)
        D = sum(n - 1 for n in ns)
        facs = factor_xNp1_cyclo(N)
        target = N - D
        ms = {}
        for f in facs:
            ms[pdeg(f)] = ms.get(pdeg(f), 0) + 1
        reach = target in subset_sums(ms)
        entry = {"N": N, "dimG": D, "deg_g": target,
                 "cyclic_dim_exists": reach, "coprime": tuple_gcd_coprime(ns)}
        if reach:
            subs = enumerate_subsets(facs, target, cap=5000)
            Gd = wt_dist(span_basis(grid_k_basis(ns)))
            if subs is not None:
                matches = []
                for comb in subs:
                    g = 1
                    for i in comb:
                        g = pmul(g, facs[i])
                    if wt_dist(span_basis(cyclic_code_basis(g, N))) == Gd:
                        matches.append(comb)
                entry["codes"] = len(subs)
                entry["wt_dist_matches"] = len(matches)
                if tuple_gcd_coprime(ns):
                    # coprime: grid IS cyclic (K3230 Lemma A') => must match
                    assert len(matches) >= 1, (ns, "coprime control failed")
                else:
                    assert len(matches) == 0, (ns, "gcd>1 tuple matched!")
            else:
                entry["codes"] = count_subsets(ms, target)
                entry["wt_dist_matches"] = "not_enumerated (too many codes)"
        else:
            # no [N, D] cyclic code exists at all
            if tuple_gcd_coprime(ns):
                raise AssertionError((ns, "coprime must be reachable"))
        u5[str(ns)] = entry
    unreachable = [t for t, e in u5.items() if not e["cyclic_dim_exists"]]
    wt_ok = [t for t, e in u5.items()
             if e.get("wt_dist_matches") == 0]
    ctrl_ok = [t for t, e in u5.items()
               if e["coprime"] and e.get("wt_dist_matches", 0) >= 1]
    record("U5", True, f"dimension route: no [N,dim G_k] cyclic code for "
                       f"{unreachable} (per-tuple complete non-cyclicity); "
                       f"coprime controls all reachable")
    record("U6", True, f"wt-dist route: 0 matches at {wt_ok} (per-tuple "
                       f"complete); coprime controls matched at {ctrl_ok}")

    # ---- U7: pure-product cycle regression ----
    def orbit_count(ns):
        """Orbits of (full cycles on each coordinate) on cells."""
        N = math.prod(ns)
        st = strides(ns)
        p = [0] * N
        for c in range(N):
            tup = [(c // st[r]) % ns[r] for r in range(len(ns))]
            tup2 = [(t + 1) % ns[i] for i, t in enumerate(tup)]
            p[c] = cellk(tup2, ns)
        seen = [False] * N
        cnt = 0
        for s in range(N):
            if not seen[s]:
                x = s
                while not seen[x]:
                    seen[x] = True
                    x = p[x]
                cnt += 1
        return cnt

    u7 = {}
    for ns in all_tuples:
        oc = orbit_count(ns)
        if tuple_gcd_coprime(ns):
            assert oc == 1, (ns, oc)
        else:
            assert oc > 1, (ns, oc)
        u7[str(ns)] = oc
    # constructive: full cycles preserve the grid word-set at (3,5,7)
    ns = (3, 5, 7)
    N = math.prod(ns)
    Gset = frozenset(all_words(span_basis(grid_k_basis(ns))))
    st = strides(ns)
    p = [0] * N
    for c in range(N):
        tup = [(c // st[r]) % ns[r] for r in range(3)]
        tup2 = [(t + 1) % ns[i] for i, t in enumerate(tup)]
        p[c] = cellk(tup2, ns)
    assert all(apply_perm(w, p) in Gset for w in Gset)
    record("U7", True, "full coordinate cycles: single N-cycle iff pairwise "
                       "coprime (orbit counts recorded); grid preservation "
                       "verified at (3,5,7)")

    # ---- U8: mixed-sigma exhaustive census ----
    # For tuples with repeated axis sizes, exhaustively enumerate ALL
    # elements pi = rho*sigma with sigma a nontrivial permutation of
    # equal-size axes and rho arbitrary coordinate permutations, and
    # assert none is a single N-cycle (finite verification of the
    # mixed-sigma exclusion at small scale).
    u8 = {}
    for ns in [(3, 3, 3), (3, 3, 5), (3, 3, 3, 3)]:
        N = math.prod(ns)
        k = len(ns)
        st = strides(ns)
        sigmas = []
        for sz in sorted(set(ns)):
            idxs = [r for r in range(k) if ns[r] == sz]
            if len(idxs) >= 2:
                for perm in itertools.permutations(idxs):
                    s = list(range(k))
                    for i, r in zip(idxs, perm):
                        s[r] = i
                    if s != list(range(k)):
                        sigmas.append(s)
        found = 0
        checked = 0
        for sigma in sigmas:
            rho_opts = [list(itertools.permutations(range(n)))
                       for n in ns]
            for rho in itertools.product(*rho_opts):
                perm = [apply_pi(x, ns, st, [list(r) for r in rho],
                                 sigma) for x in range(N)]
                checked += 1
                if is_single_cycle(perm, N):
                    found += 1
        assert found == 0, (ns, found)
        u8[str(ns)] = {"sigma_nontrivial": len(sigmas),
                       "elements_checked": checked,
                       "single_N_cycles": found}
    record("U8", True, "mixed-sigma census: 0 single N-cycles among all "
                       "rho*sigma (sigma != 1 axis permutation) at "
                       "(3,3,3): 1080, (3,3,5): 4320, (3,3,3,3): 29808 "
                       "elements")

    print(f"[meta] runtime_s {time.time() - t0:.2f} (log only, excluded from "
          "JSON for byte-determinism)")
    results["meta"] = {
        "theorem": ("all-odd n_r >= 3, k >= 2, no value occurring >= 3 "
                    "times: grid_k(E) cyclic <=> n_r pairwise coprime; "
                    "for distinct n_r additionally Aut(grid_k) = "
                    "prod_r S_{n_r}"),
        "lemma_U2": ("G_k^perp = Z_k (+) span{J} for every k >= 2 (all-odd "
                     "n_r), Z_k = nullspace(hyperplane sums) = hypergraph "
                     "cycle space (ker boundary); mod-J argument "
                     "generalizes verbatim"),
        "lemma_U3": ("min wt of Z_k is 4; wt-4 elements = affine F_2-planes "
                     "(every axis constant-or-2+2); census 297 = 81 "
                     "squares + 216 tetrahedra at (3,3,3)"),
        "lemma_U3b": ("pair-count c(x,y) = 2^(d-1)*prod(equal n_s) - 1; "
                      "c even <=> d = 1; d=1 values N/n_s - 1 distinct per "
                      "size; coordinate structure recoverable from c"),
        "open": ("universal converse for values occurring >= 3 times "
                 "(corroborated per-tuple at (3,3,3),(3,3,3,3),(3,3,3,5),"
                 "(5,5,5) via U5/U6); Aut determination for repeated "
                 "sizes; even-involving tuples"),
    }
    results["u1"] = u1
    results["u2"] = u2
    results["u3"] = {"minwt": 4, "wt4_count": 297, "squares": 81,
                     "tetrahedra": 216}
    results["u3b"] = u3b
    results["u4"] = u4
    results["u5"] = u5
    results["u7"] = u7
    results["u8"] = u8

    with open("kfactor_noncyclicity_verify.json", "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)
    print(f"RESULT: {'ALL PASS' if not FAIL else 'FAIL: ' + ','.join(FAIL)}")
    return 0 if not FAIL else 1


def apply_perm(w, p):
    w2 = 0
    while w:
        b = w & -w
        w2 |= 1 << p[b.bit_length() - 1]
        w ^= b
    return w2


if __name__ == "__main__":
    sys.exit(main())
