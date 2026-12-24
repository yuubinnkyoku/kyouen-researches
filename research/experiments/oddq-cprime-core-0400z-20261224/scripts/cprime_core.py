"""
0400z session: core reduction (Lemma CR) verification and analysis.

Lemma CR (proved, elementary): for any h x h +-1 matrix E, normalize the
first row and column to +1 by sign flips (Enorm), define the (h-1)x(h-1)
0/1 core C[i][j] = (1 - Enorm[i+1][j+1]) / 2.  Then

    det E = ± 2^(h-1) * det(C).

Combined with Lemma SNF (K3138: v2(det M) >= h-1 + dim ker2 B(M)) this gives
the proved inequality dim ker2 B(E) <= v2(det C); equality is checked
empirically per q (CR3 below).

Checks per q (all exact):
  CR1  normalization well-defined (first row/col of Enorm all +1)
  CR2  det E = ± 2^(h-1) * det(C)  (Fraction determinants)
  CR3  dim ker2 B(E) == v2(det C)  (computed equality, not proved)
  CR4  odd(det E) == ± odd(det C)
  plus: det C value, factorization (trial division), and for each odd prime
  p | det C the corank of C mod p.

Usage: python3 cprime_core.py OUT.json DATA1.json [DATA2.json ...]
"""
import sys
import json
from fractions import Fraction

sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel


def det_exact(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        pv = A[c][c]
        for i in range(c + 1, n):
            if A[i][c] != 0:
                f = A[i][c] / pv
                for j in range(c, n):
                    A[i][j] -= f * A[c][j]
    return det


def norm_E(E):
    """Sign flips: first row and column all +1."""
    h = len(E)
    A = [row[:] for row in E]
    for i in range(h):
        if A[i][0] == -1:
            A[i] = [-x for x in A[i]]
    for j in range(h):
        if A[0][j] == -1:
            for i in range(h):
                A[i][j] = -A[i][j]
    return A


def core_C(E):
    Enorm = norm_E(E)
    h = len(E)
    return [[(1 - Enorm[i + 1][j + 1]) // 2 for j in range(h - 1)]
            for i in range(h - 1)]


def v2_int(n):
    n = abs(n)
    v = 0
    while n and n % 2 == 0:
        n //= 2
        v += 1
    return v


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


def corank_modp(C, p):
    """corank of C over F_p (Gaussian elimination)."""
    n = len(C)
    A = [[x % p for x in row] for row in C]
    rank = 0
    for c in range(n):
        piv = None
        for i in range(rank, n):
            if A[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][c], p - 2, p)
        for i in range(rank + 1, n):
            if A[i][c] % p:
                f = A[i][c] * inv % p
                for j in range(c, n):
                    A[i][j] = (A[i][j] - f * A[rank][j]) % p
        rank += 1
    return n - rank


def analyze(D):
    q = D['q']
    h = D['h']
    E, pairs, u = build_Efull(D)
    Enorm = norm_E(E)
    cr1 = (all(x == 1 for x in Enorm[0]) and
           all(Enorm[i][0] == 1 for i in range(h)))
    C = core_C(E)
    detE = det_exact(E)
    detC = det_exact(C)
    # CR2: det E = ± 2^(h-1) det C
    ratio = detE / detC if detC != 0 else None
    cr2 = (ratio is not None and abs(ratio) == 2 ** (h - 1))
    v2C = v2_int(detC.numerator) if detC != 0 else None
    # B(E) and kernel
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    dimker = len(ker)
    cr3 = (v2C == dimker)
    oddE = abs(detE.numerator) >> v2_int(detE.numerator)
    oddC = abs(detC.numerator) >> (v2C or 0)
    cr4 = (oddE == oddC)
    fac = factorize(detC.numerator) if detC != 0 else {}
    coranks = {}
    for p in fac:
        if p != 2:
            coranks[str(p)] = corank_modp(C, p)
    return {
        'q': q, 'h': h, 'core_order': h - 1,
        'CR1_normalization': cr1,
        'detE': str(detE), 'detC': str(detC),
        'CR2_det_ratio_2pow': cr2,
        'v2_detC': v2C, 'dim_ker_B': dimker,
        'CR3_dimker_eq_v2detC': cr3,
        'CR4_odd_parts_match': cr4,
        'odd_detC': oddC,
        'factorization_detC': {str(k): v for k, v in fac.items()},
        'corank_mod_p': coranks,
        'ker_supports_P': [sorted(pairs[i] for i in range(h) if v[i])
                           for v in ker if any(v)],
    }


def main():
    outp = sys.argv[1]
    datas = []
    for fn in sys.argv[2:]:
        d = json.load(open(fn))
        if isinstance(d, list):
            datas.extend(d)
        else:
            datas.append(d)
    res = []
    for D in datas:
        r = analyze(D)
        res.append(r)
        print(f"q={r['q']}: detC={r['detC']} v2={r['v2_detC']} "
              f"dimkerB={r['dim_ker_B']} CR2={r['CR2_det_ratio_2pow']} "
              f"CR3={r['CR3_dimker_eq_v2detC']} CR4={r['CR4_odd_parts_match']}",
              flush=True)
    json.dump({'results': res}, open(outp, 'w'), indent=1)
    print("wrote", outp, flush=True)


if __name__ == '__main__':
    main()
