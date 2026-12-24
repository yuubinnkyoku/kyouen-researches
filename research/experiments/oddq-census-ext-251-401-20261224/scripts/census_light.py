#!/usr/bin/env python3
"""dim ker B(E_q) census for odd primes, via the O(q^2) light extractor.

For each odd prime q it records:
  - model constants d, h, |S_r|, |M| (typ(P) = 'S' iff P === d-P mod 3)
  - dim ker B(E_q) over GF(2), atoms (kernel column classes) when dim > 0
  - GF(2) sector functionals f(S), f(M) (K3202/K3207 conventions:
    a_j[i] = [E[j][i] == -1], f_X(j) = sum over X mod 2, P1 constancy)
  - g(S), g(M): TS1 mod-4 constants via A_j = |M| - 2 f_M(j) (mod 4)
  - P2' verdict when 3|h: f(S) = 0  iff  h/3 is an odd prime
  - P3 verdict: (f(M)-f(S)) mod 2 == (0 if dim>0 else 1)
  - mod-24 heuristic verdict: dim>0 predicted iff q % 24 in (11, 17)
  - E3K k-structure when dim>0: k = dim/2, 3k | h test
  - det C via Bareiss (C = E as an integer h x h matrix), with the
    square-class (squarefree part) recorded
  - kernel sector purity: is 1_M (indicator of M columns) in ker B?

Everything is computed (finite census), no universal claims.
"""
import json
import math
import sys
import time

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light


# ---------- small helpers ------------------------------------------------

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def sieve(n):
    flags = [True] * (n + 1)
    flags[0] = flags[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            for j in range(i * i, n + 1, i):
                flags[j] = False
    return [i for i in range(2, n + 1) if flags[i]]


# ---------- GF(2) kernel (bigint rows) ------------------------------------

def gf2_kernel(B, ncols):
    rows = [sum(1 << c for c in range(ncols) if r[c]) for r in B]
    pivots = []
    r0 = 0
    for c in range(ncols):
        mask = 1 << c
        p = None
        for i in range(r0, len(rows)):
            if rows[i] & mask:
                p = i
                break
        if p is None:
            continue
        rows[r0], rows[p] = rows[p], rows[r0]
        for i in range(len(rows)):
            if i != r0 and rows[i] & mask:
                rows[i] ^= rows[r0]
        pivots.append(c)
        r0 += 1
        if r0 == len(rows):
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for f in free:
        v = 1 << f
        for ridx, c in enumerate(pivots):
            if (rows[ridx] >> f) & 1:
                v |= 1 << c
        basis.append(v)
    return basis


def atoms_of(basis, pairs):
    cols = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        cols.setdefault(c, []).append(P)
    return sorted(sorted(v) for c, v in cols.items() if any(c))


def gf2_rank(rows_masks, ncols):
    """rank of the row space given rows as bigint masks."""
    rows = [r for r in rows_masks if r]
    pivots = []
    r0 = 0
    for c in range(ncols):
        mask = 1 << c
        p = None
        for i in range(r0, len(rows)):
            if rows[i] & mask:
                p = i
                break
        if p is None:
            continue
        rows[r0], rows[p] = rows[p], rows[r0]
        for i in range(len(rows)):
            if i != r0 and rows[i] & mask:
                rows[i] ^= rows[r0]
        pivots.append(c)
        r0 += 1
        if r0 == len(rows):
            break
    return r0


def in_span(basis, vec, ncols):
    """is vec (bigint mask) in the GF(2) span of basis? (rank comparison)"""
    if vec == 0:
        return True
    r1 = gf2_rank(list(basis), ncols)
    r2 = gf2_rank(list(basis) + [vec], ncols)
    return r1 == r2


def bareiss_det(Mm):
    n = len(Mm)
    A = [row[:] for row in Mm]
    det = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap = i
                    break
            if swap is None:
                return 0
            A[k], A[swap] = A[swap], A[k]
            det = -det
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
        if prev == 0:
            return 0
    return det * A[n - 1][n - 1]


def squarefree_part(n):
    """squarefree part of |n| with small-prime trial division + MR fallback"""
    if n == 0:
        return 0
    n = abs(n)
    out = 1
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
              53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107,
              109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167,
              173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229,
              233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
              293, 307, 311, 313, 317, 331, 337, 347, 349):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            out *= p
    if n > 1:
        if is_prime(n):
            out *= n
        else:
            # factor remaining composite by Pollard rho
            stack = [n]
            while stack:
                m = stack.pop()
                if m == 1:
                    continue
                if is_prime(m):
                    out *= m  # appears once? need parity; handle below
                    continue
                d = pollard(m)
                stack.append(d)
                stack.append(m // d)
    return out


def pollard(n):
    if n % 2 == 0:
        return 2
    x = 2
    y = 2
    c = 1
    while True:
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        d = abs(x - y)
        g = gcd(d, n) if d else n
        if 1 < g < n:
            return g
        if g == n:
            c += 1
            x = y = 2


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def factor_parity(n):
    """squarefree part via trial division + Pollard rho on the cofactor."""
    if n == 0:
        return 0
    n = abs(n)
    fac = {}
    for p in sieve(100000):
        if p * p > n:
            break
        while n % p == 0:
            n //= p
            fac[p] = fac.get(p, 0) + 1
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
            continue
        d = pollard(m)
        stack.append(d)
        stack.append(m // d)
    out = 1
    for p, e in fac.items():
        if e % 2:
            out *= p
    return out


# ---------- per-q census entry --------------------------------------------

def census_one(q, want_det=True):
    t0 = time.time()
    D = extract_light(q, verbose=False)
    h = D['h']
    d = D['d']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    sec = D['sec']
    row_of_tau = {r['tau']: r for r in rows}
    u = {P: row_of_tau[P]['tang_D'][0] * row_of_tau[P]['tang_D'][1]
         for P in pairs}
    E = []
    for r in rows:
        j, tau = r['j'], r['tau']
        d1 = r['tang_D'][0]
        E.append([d1 if P == tau else
                  sec[f'{j}_{P}'][1] * (1 if sec[f'{j}_{P}'][0] == 1 else u[P])
                  for P in pairs])
    # B over GF(2)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    basis = gf2_kernel(B, h)
    dim = len(basis)

    def typ(P):
        return 'S' if P % 3 == (d - P) % 3 else 'M'

    Sset = [i for i, P in enumerate(pairs) if typ(P) == 'S']
    Mset = [i for i, P in enumerate(pairs) if typ(P) == 'M']
    taus = [r['tau'] for r in rows]
    rows_S = [j for j in range(h) if typ(taus[j]) == 'S']
    rows_M = [j for j in range(h) if typ(taus[j]) == 'M']
    a = [[1 if E[j][i] == -1 else 0 for i in range(h)] for j in range(h)]

    def f(X):
        return [sum(a[j][i] for i in X) % 2 for j in range(h)]

    fM = f(Mset)
    fS_cls = sorted({fM[j] for j in rows_S})
    fM_cls = sorted({fM[j] for j in rows_M})
    p1 = len(fS_cls) == 1 and len(fM_cls) == 1
    fS = fS_cls[0] if len(fS_cls) == 1 else None
    fMv = fM_cls[0] if len(fM_cls) == 1 else None
    # TS1 mod-4 constants
    A = [sum(E[j][i] for i in Mset) for j in range(h)]
    gS = sorted({A[j] % 4 for j in rows_S})
    gM = sorted({A[j] % 4 for j in rows_M})
    g3 = all(A[j] % 4 == (len(Mset) - 2 * fM[j]) % 4 for j in range(h))
    # P3
    p3 = (fS is not None and fMv is not None and
          ((fMv - fS) % 2 == (0 if dim > 0 else 1)))
    # P2'
    p2prime = None
    p2prime_ok = None
    if h % 3 == 0:
        h3 = h // 3
        p2prime = 0 if (h3 > 1 and h3 % 2 == 1 and is_prime(h3)) else 1
        if fS is not None:
            p2prime_ok = (fS == p2prime)
    # old P2
    oldp2 = None
    oldp2_ok = None
    if fS is not None and q >= 11:
        oldp2 = (len(Sset) - 1) % 2
        oldp2_ok = (fS == oldp2)
    # mod-24 heuristic
    m24_pred = 1 if q % 24 in (11, 17) else 0
    m24_ok = (m24_pred == (1 if dim > 0 else 0))
    # E3K
    e3k = None
    if dim > 0:
        assert dim % 2 == 0, f"q={q} dim={dim} odd!"
        k = dim // 2
        e3k = {'k': k, '3k_div_h': h % (3 * k) == 0,
               '6k_div_q1': (q + 1) % (6 * k) == 0}
    # sector purity: 1_M in ker?
    vec_M = sum(1 << i for i in Mset)
    oneM_in_ker = in_span(basis, vec_M, h) if dim > 0 else None
    # atoms
    atoms = atoms_of(basis, pairs) if dim > 0 else []
    # det C (Lemma CR, K3162: det E = ±2^(h-1) det C, C = 0/1 core)
    detE = None
    detC = None
    v2C = None
    gap = None
    odd_square = None
    if want_det:
        detE = bareiss_det(E)
        if detE != 0 and detE % (1 << (h - 1)) == 0:
            detC = abs(detE) // (1 << (h - 1))
            v2C = 0
            t = detC
            while t % 2 == 0:
                t //= 2
                v2C += 1
            gap = v2C - dim
            # odd part a perfect square  <=>  all odd-prime exponents even
            r_ = math.isqrt(t)
            odd_square = (r_ * r_ == t)
    out = {
        'q': q, 'd': d, 'h': h, 'time': round(time.time() - t0, 1),
        'dim_ker_B': dim, 'n_S': len(Sset), 'n_M': len(Mset),
        'n_rows_S': len(rows_S), 'n_rows_M': len(rows_M),
        'f_S': fS, 'f_M': fMv, 'P1': p1, 'P3': p3, 'G3': g3,
        'g_S': gS, 'g_M': gM,
        'h_over_3': (h // 3) if h % 3 == 0 else None,
        'P2prime_pred': p2prime, 'P2prime_ok': p2prime_ok,
        'oldP2_pred': oldp2, 'oldP2_ok': oldp2_ok,
        'q_mod_24': q % 24, 'mod24_pred': m24_pred, 'mod24_ok': m24_ok,
        'E3K': e3k, 'oneM_in_ker': oneM_in_ker,
        'n_atoms': len(atoms), 'atom_sizes': sorted(len(x) for x in atoms),
        'atoms': atoms if dim > 0 and len(atoms) <= 40 else None,
        'det_E': str(detE) if detE is not None else None,
        'det_C': str(detC) if detC is not None else None,
        'v2_detC': v2C, 'gap_v2_dim': gap, 'odd_part_square': odd_square,
    }
    return out


def main():
    lo = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    hi = int(sys.argv[2]) if len(sys.argv) > 2 else 251
    outpath = sys.argv[3] if len(sys.argv) > 3 else None
    want_det = (len(sys.argv) <= 4 or sys.argv[4] != 'nodet')
    qs = [p for p in sieve(hi) if p >= lo and p > 2]
    res = []
    part = (outpath + '.partial') if outpath else None
    for q in qs:
        r = census_one(q, want_det=want_det)
        res.append(r)
        if part:
            with open(part, 'a') as f:
                f.write(json.dumps(r) + '\n')
        flag = ' <<< EXCEPTION' if r['dim_ker_B'] > 0 else ''
        p2s = ''
        if r['P2prime_pred'] is not None:
            p2s = f" P2'={r['P2prime_ok']}"
        print(f"q={q}: dim={r['dim_ker_B']} h={r['h']} q%24={r['q_mod_24']} "
              f"f(S)={r['f_S']} f(M)={r['f_M']} P1={r['P1']} P3={r['P3']}"
              f"{p2s} mod24={r['mod24_ok']} "
              f"detC_sf={r['odd_part_square']} v2={r['v2_detC']} "
              f"gap={r['gap_v2_dim']} ({r['time']}s){flag}", flush=True)
    if outpath:
        json.dump(res, open(outpath, 'w'), indent=1)
        print('->', outpath)
    # summary
    exc = [r['q'] for r in res if r['dim_ker_B'] > 0]
    print('EXCEPTIONS:', exc)
    print('mod-24 heuristic violations:',
          [r['q'] for r in res if not r['mod24_ok']])
    print("P2' violations (3|h only):",
          [r['q'] for r in res if r['P2prime_ok'] is False])
    print('P1 violations (3|h only):',
          [r['q'] for r in res if not r['P1'] and r['h_over_3'] is not None])
    print('P3 violations (3|h only):',
          [r['q'] for r in res if not r['P3'] and r['h_over_3'] is not None])
    print('gap not in {0,2}:',
          [r['q'] for r in res if r['gap_v2_dim'] is not None
           and r['gap_v2_dim'] not in (0, 2)])
    print('det E = 0 (U1 violation):',
          [r['q'] for r in res if r['det_E'] == '0'])


if __name__ == '__main__':
    main()
