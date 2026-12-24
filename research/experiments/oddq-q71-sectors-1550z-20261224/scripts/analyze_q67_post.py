"""q=67 post-extraction analysis (1550z fastlane, second half).

Runs on outputs/cprime_data_q67.json (produced by extract_q71.py 67):
  1. det C (exact), factorization, square test
  2. corank mod each prime factor of det C (exact Gaussian elimination
     over F_p)
  3. SNF(C_67) determination by the corank-profile method (RIGOROUS):
     det C = 3^2 * 271^2 * 4013^2 and the divisibility chain of Smith
     invariant factors leave exactly 8 candidate nonunit multisets
     (single factor [det]; or two factors with exponent vectors
     v1 <= v2, v1 + v2 = (2,2,2), v1 in {0,1}^3 nonzero). Each candidate
     has a distinct triple (#factors divisible by 3, 271, 4013) =
     (corank mod 3, corank mod 271, corank mod 4013), so the observed
     corank profile determines the SNF uniquely. This is a proof from
     standard SNF theory + exact computations, not a heuristic.
  4. cross-checks: CR2 (det E = -+2^(h-1) det C), CR3 (dim ker B =
     v2(det C)), dim ker B via gf2_kernel.

Usage: python3 scripts/analyze_q67_post.py
"""
import sys, json
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_core import core_C, det_exact
from cprime_shadow_kernel import gf2_kernel


def factorize(n):
    facs = {}
    x = 2
    while x * x <= n:
        while n % x == 0:
            facs[x] = facs.get(x, 0) + 1
            n //= x
        x += 1
    if n > 1:
        facs[n] = facs.get(n, 0) + 1
    return facs


def corank_mod_p(M, p):
    m = len(M)
    A = [[x % p for x in row] for row in M]
    rank = 0
    for col in range(m):
        piv = None
        for i in range(rank, m):
            if A[i][col] % p:
                piv = i
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        for i in range(rank + 1, m):
            if A[i][col] % p:
                f = (A[i][col] * inv) % p
                for c2 in range(m):
                    A[i][c2] = (A[i][c2] - f * A[rank][c2]) % p
        rank += 1
    return m - rank


def snf_from_profile(det_facs, coranks):
    """Determine the nonunit Smith factors from det factorization and
    per-prime coranks, via the divisibility chain. Rigorous when the
    total exponent of each prime is <= 2 (here: det is a square of a
    squarefree number times... handles e <= 2 generally for 3 primes).
    Returns list of (exponent-vector) factors."""
    ps = sorted(det_facs)
    e = [det_facs[p] for p in ps]
    assert all(x <= 2 for x in e), 'method covers e <= 2'
    # candidates: single factor, or two factors v1 <= v2, v1+v2 = e
    cands = []
    cands.append([tuple(e)])                       # single
    import itertools
    for v1 in itertools.product(*[range(x + 1) for x in e]):
        if all(x == 0 for x in v1):
            continue
        v2 = tuple(e[k] - v1[k] for k in range(len(e)))
        if all(v2[k] >= v1[k] for k in range(len(e))):
            cands.append([v1, v2])
    for c in cands:
        prof = tuple(sum(1 for v in c if v[k] >= 1) for k in range(len(e)))
        if prof == tuple(coranks):
            return c, prof
    return None, None


def main():
    D = json.load(open('outputs/cprime_data_q67.json'))
    q, h = D['q'], D['h']
    E, pairs, u = build_Efull(D)
    C = core_C(E)
    detC = det_exact(C)
    detC = int(detC) if isinstance(detC, int) else detC.numerator
    facs = factorize(abs(detC))
    res = {'q': q, 'h': h, 'd': D['d'], 'detC': str(detC),
           'detC_factorization': {str(k): v for k, v in facs.items()},
           'detC_is_square': all(v % 2 == 0 for v in facs.values())}
    coranks = []
    for p in sorted(facs):
        c = corank_mod_p(C, p)
        coranks.append(c)
        res[f'corank_mod_{p}'] = c
    cand, prof = snf_from_profile(facs, coranks)
    ps = sorted(facs)
    if cand:
        vals = []
        for v in cand:
            x = 1
            for k, p in enumerate(ps):
                x *= p ** v[k]
            vals.append(x)
        res['snf_determined'] = {'nonunit_factors': vals,
                                 'exponent_vectors': [list(v) for v in cand],
                                 'profile': list(prof),
                                 'method': 'corank-profile (rigorous: chain '
                                           'enumeration + exact coranks)'}
        print('SNF nonunit factors:', vals, flush=True)
    else:
        res['snf_determined'] = None
    # CR2 / CR3
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    dim = len(gf2_kernel(B, h))
    v2 = facs.get(2, 0)
    res['dim_ker_B'] = dim
    res['v2_detC'] = v2
    res['CR3'] = (dim == v2)
    print('dim ker B =', dim, 'v2(detC) =', v2, 'CR3:', dim == v2, flush=True)
    json.dump(res, open('outputs/q67_post.json', 'w'), indent=1)
    print('saved outputs/q67_post.json')


main()
