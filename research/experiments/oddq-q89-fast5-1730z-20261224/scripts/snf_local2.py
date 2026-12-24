"""snf_local2: exact integer SNF via local Smith elimination over Z/p^E.

Motivation (q89 fastlane): the corank-profile method
(analyze_q67_post.py / analyze_q83_post.py) is rigorous only for
det exponents <= 2 per prime.  q = 89 with dim ker B = 6 (the E3K
k=3 prediction) needs v2(det C) = 12, i.e. 2-adic exponents
[1,1,2,2,3,3] - six nonunit invariant factors at p=2 alone.  This
module computes the SNF of an integer matrix EXACTLY for arbitrary
exponents:

  local_snf_vals(M, p, E): the p-adic valuations of the invariant
  factors of M over the chain ring Z/p^E, by Smith elimination with
  minimum-valuation pivots.  Working modulus E = e+1 (e = v_p(det M))
  is enough: every invariant-factor valuation is <= e < E, so the
  local valuations over Z/p^E coincide with those over Z_p.

  Algorithm (per step, on the remaining submatrix A):
    1. find the entry with minimal p-adic valuation v (entries with
       valuation >= E are 0 and never pivot);
    2. swap it to the top-left;
    3. clear the pivot ROW by column operations: for each column
       c, A[0][c] has valuation >= v, so A[0][c] = pivot * k_c
       (mod p^E) for an integral k_c (pivot = unit * p^v); subtract
       k_c times the pivot COLUMN from column c.  This UPDATES the
       trailing block (this is the only trailing-block update).
    4. clear the pivot COLUMN by row operations: after step 3 the
       pivot row is [pivot, 0, ..., 0], so subtracting k_r times the
       pivot ROW from row r changes only the pivot-column entry -
       the trailing block needs NO update.
    5. record v, recurse on the trailing block.
  Correctness of the pivot choice: the minimum valuation in the
  whole submatrix is <= the valuation of every invariant factor of
  the submatrix (standard), so greedy min-pivot elimination yields
  the invariant-factor valuations in nondecreasing order.

  snf_of(M): det by the Bareiss algorithm (exact integers), then
  for each prime p | det with exponent e: local_snf_vals(M mod
  p^(e+1), p, e+1).  The per-prime valuation lists (padded with
  zeros to the rank and sorted) reconstruct the invariant factors
  d_i = prod_p p^{v_{p,i}} (sorted per-prime lists give the unique
  multiset of invariant factors; the sorted order is consistent
  because d_i | d_{i+1} forces coordinatewise ordering after
  sorting).

Self-verification (main): known nonunit SNF tails from the
published q <= 83 items:
  SNF(M'_59) tail = [2, 2, 17900, 17900]      (e2 = [1,1,2,2])
  SNF(M'_71) tail = [95, 95, 6935, 6935]
  SNF(M'_83) tail = [2150066, 2150066]        (e2 = [1,1])
  SNF(C_67)  tail = [3262569, 3262569]
  SNF(C_83)  tail = [2150066, 2150066]
plus a synthetic check with a large 2-adic exponent (exponents > 2,
the regime the corank-profile method cannot certify).

Usage: python3 scripts/snf_local2.py   (runs the self-verification)
"""
import sys


def vp(x, p):
    """p-adic valuation of a nonnegative integer."""
    v = 0
    while x and x % p == 0:
        x //= p
        v += 1
    return v


def det_bareiss(M):
    """Exact integer determinant (Bareiss, fraction-free)."""
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if A[r][k]), None)
            if sw is None:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def factorize(n):
    n = abs(n)
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def local_snf_vals(M, p, E, mod=None):
    """p-adic valuations of the invariant factors of M over Z/p^E.

    M: integer matrix (entries reduced mod p^E internally).
    Returns the sorted list of valuations (length = rank of M mod p,
    i.e. the number of invariant factors not divisible by p^E).
    Entries with valuation >= E are treated as 0.
    """
    if mod is None:
        mod = p ** E
    n = len(M)
    A = [[x % mod for x in row] for row in M]
    vals = []
    r = 0
    for step in range(n):
        # 1. minimum-valuation pivot in the trailing block
        best = None
        bi = bj = -1
        for i in range(r, n):
            row = A[i]
            for j in range(r, n):
                x = row[j]
                if x:
                    v = vp(x, p)
                    if v >= E:
                        row[j] = 0        # dead entry, kill it
                        x = 0
                    elif best is None or v < best:
                        best, bi, bj = v, i, j
                        if v == 0:
                            break
            if best == 0:
                break
        if best is None:
            break
        # 2. swap to (r, r)
        if bi != r:
            A[r], A[bi] = A[bi], A[r]
        if bj != r:
            for i in range(n):
                A[i][r], A[i][bj] = A[i][bj], A[i][r]
        piv = A[r][r]
        v_piv = best
        inv_unit = pow(piv // p ** v_piv, -1, mod) if v_piv < E else None
        # 3. clear the pivot row by COLUMN ops (updates trailing block)
        for j in range(r + 1, n):
            x = A[r][j]
            if x:
                vx = vp(x, p)
                if vx >= E:
                    A[r][j] = 0
                    continue
                # k = x / piv mod p^E  (integral since vx >= v_piv)
                k = (x // p ** v_piv * inv_unit) % mod
                for i in range(r, n):
                    A[i][j] = (A[i][j] - k * A[i][r]) % mod
        # 4. clear the pivot column by ROW ops (trailing block
        #    untouched: pivot row is [piv, 0, ...] after step 3)
        for i in range(r + 1, n):
            x = A[i][r]
            if x:
                vx = vp(x, p)
                if vx >= E:
                    A[i][r] = 0
                    continue
                k = (x // p ** v_piv * inv_unit) % mod
                for j in range(r, r + 1):     # only the pivot column
                    A[i][j] = (A[i][j] - k * A[r][j]) % mod
                A[i][r] = 0
        vals.append(v_piv)
        r += 1
    return sorted(vals)


def snf_of(M):
    """Exact SNF of a nonsingular integer matrix.

    Returns {'det': int, 'factorization': {p: e},
             'snf': [d_1, ..., d_n] (all n invariant factors,
             including the 1s), 'nonunit': [d_i > 1],
             'per_prime': {p: sorted valuation list}}.
    """
    n = len(M)
    det = det_bareiss(M)
    assert det != 0, 'singular matrix (extend to valuations of 0 first)'
    facs = factorize(det)
    per_prime = {}
    rank = n
    for p, e in facs.items():
        E = e + 1
        vals = local_snf_vals(M, p, E)
        assert sum(vals) == e, (p, e, vals)
        assert len(vals) <= rank
        # pad with zeros to the rank (unit invariant factors)
        per_prime[p] = sorted(vals + [0] * (rank - len(vals)))
    snf = []
    for i in range(rank):
        d = 1
        for p, vals in per_prime.items():
            d *= p ** vals[i]
        snf.append(d)
    snf.sort()
    return {'det': det,
            'factorization': {p: e for p, e in facs.items()},
            'snf': snf,
            'nonunit': [d for d in snf if d > 1],
            'per_prime': per_prime}


def build_Mp(E):
    """M' = [E[0]; (E[i] - E[0])/2] (K3178 construction)."""
    h = len(E)
    return [E[0][:]] + [[(E[i][c] - E[0][c]) // 2 for c in range(h)]
                        for i in range(1, h)]


def main():
    sys.path.insert(0, 'scripts')
    import json
    from cprime_shadow_kernel import build_Efull
    from cprime_core import core_C

    def load(q):
        return json.load(open(f'outputs/cprime_data_q{q}.json'))

    expected = {
        ('Mp', 59): [2, 2, 17900, 17900],
        ('Mp', 71): [95, 95, 6935, 6935],
        ('Mp', 83): [2150066, 2150066],
        ('C', 67): [3262569, 3262569],
        ('C', 83): [2150066, 2150066],
    }
    ok = True
    cache = {}
    for q in [59, 67, 71, 83]:
        D = load(q)
        E, pairs, u = build_Efull(D)
        cache[q] = E
    for (kind, q), exp in sorted(expected.items()):
        E = cache[q]
        M = build_Mp(E) if kind == 'Mp' else core_C(E)
        r = snf_of(M)
        got = r['nonunit']
        match = got == exp
        ok = ok and match
        print(f"{kind}_{q}: det={r['det']} nonunit={got} "
              f"{'OK' if match else 'FAIL (expected ' + str(exp) + ')'}",
              flush=True)
    # synthetic large-exponent check: diag(2,4,8,16,32,64,3,9)
    # conjugated by a random unimodular matrix.  SNF by the sorted
    # per-prime merge: 2-exps [1,2,3,4,5,6,0,0] -> [0,0,1,2,3,4,5,6];
    # 3-exps [0,0,0,0,0,0,1,2] -> [0,0,0,0,0,0,1,2]; coordinatewise
    # [1,1,2,4,8,16,96,576] -> nonunit [2,4,8,16,96,576].
    import random
    random.seed(89)
    base = [[1 if i == j else 0 for j in range(8)] for i in range(8)]
    for i, d in enumerate([2, 4, 8, 16, 32, 64, 3, 9]):
        base[i][i] = d
    U = [[1 if i == j else 0 for j in range(8)] for i in range(8)]
    for _ in range(40):
        i = random.randrange(8)
        j = random.randrange(8)
        if i != j:
            k = random.choice([-2, -1, 1, 2])
            for c in range(8):
                U[i][c] += k * U[j][c]
    M = [[sum(U[i][t] * base[t][j] for t in range(8)) for j in range(8)]
         for i in range(8)]
    r = snf_of(M)
    exp2 = [2, 4, 8, 16, 96, 576]
    match = r['nonunit'] == exp2
    ok = ok and match
    print(f"synthetic diag(2,4,8,16,32,64,3,9) conjugated: "
          f"nonunit={r['nonunit']} "
          f"{'OK' if match else 'FAIL (expected ' + str(exp2) + ')'}",
          flush=True)
    print('ALL OK' if ok else 'FAILURES')
    return ok


if __name__ == '__main__':
    main()
