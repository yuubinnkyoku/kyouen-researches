#!/usr/bin/env python3
"""Generalized CRT product lemma E_m (x) R: brute-force verification battery.

Lemma (K3227, proved): m, n odd, coprime, >= 3. R cyclic length n over F_2
with defining set T_R (Z_n). C = E_m (x) R = { w: Z_m x Z_n -> F_2,
w(a,b) = alpha(a) + rho(b), alpha in E_m, rho in R }. Then
  (i)  dim C = (m-1) + (n - |T_R|)  (parametrization injective),
  (ii) under the CRT relabel (a,b) -> t (t = a mod m, t = b mod n) the code
       C is cyclic (shift acts (a,b) -> (a+1, b+1); E_m and R are both cyclic),
  (iii) defining set S = {(a',b'): a' != 0 and b' != 0} U {(0,b'): b' in T_R}
        (CRT coordinates), |S| = (m-1)(n-1) + |T_R|.

Verified here on 5 instances by full enumeration (no heuristics):
  (3,5,E5), (5,3,E3), (3,7,E7)   [T_R = {0}: K3222/K3220 mechanism]
  (3,5,F_2^5)                    [T_R = empty: 0 not in T_R case]
  (3,31,R31)                     [R31 = cyclic [31,10,10], defining cosets
                                  {1,5,11,15}: the K_atom(929) factor class]

For each: enumerate all words, CRT-relabel, check shift invariance, compute
the defining set from the generator (min-degree word) by root evaluation, and
compare with the formula. Additionally: cubic-residue identification of R31
(both multiplier-equivalent representatives) and the weight-10 intersection
spectrum (difference-set non-property).

Standard library only. Runtime ~40s.
"""
import sys
from collections import Counter

GF_POLY = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101,
           6: 0b1000011, 10: 0b10000001001}

def make_gf(L):
    poly = GF_POLY[L]; pdeg = poly.bit_length() - 1
    def mul(x, y):
        r = 0
        while y:
            if y & 1: r ^= x
            x <<= 1; y >>= 1
        while r.bit_length() > pdeg:
            r ^= poly << (r.bit_length() - 1 - pdeg)
        return r
    def gpow(e):
        r, b = 1, 2
        e %= (1 << L) - 1
        while e:
            if e & 1: r = mul(r, b)
            b = mul(b, b); e >>= 1
        return r
    return mul, gpow

def ord2(n):
    L = 1
    while pow(2, L, n) != 1: L += 1
    return L

def doubling_cosets(n):
    seen, cs = set(), []
    for i in range(n):
        if i in seen: continue
        c, x = [], i
        while x not in c:
            c.append(x); x = (x * 2) % n
        c = sorted(set(c))
        cs.append(c); seen.update(c)
    return cs

def gen_from_cosets(reps, n):
    """generator polynomial of the cyclic code with defining cosets of reps"""
    L = ord2(n)
    mul, gpow = make_gf(L)
    order = (1 << L) - 1; step = order // n
    cs = doubling_cosets(n)
    g = [1]
    for rep in reps:
        c = next(cc for cc in cs if rep in cc)
        coeffs = [1]
        for r in c:
            ar = gpow(step * r % order)
            newc = [0] * (len(coeffs) + 1)
            for dd, cc2 in enumerate(coeffs):
                newc[dd + 1] ^= cc2
                newc[dd] ^= mul(cc2, ar)
            coeffs = newc
        mp = [1 if x else 0 for x in coeffs]
        ng = [0] * (len(g) + len(mp) - 1)
        for d1, c1 in enumerate(g):
            if c1:
                for d2, c2 in enumerate(mp):
                    if c2: ng[d1 + d2] ^= c1 * c2
        g = ng
    return g

def cyclic_words(g, n):
    k = n - (len(g) - 1)
    words = []
    for a in range(1 << k):
        res = [0] * n
        for i in range(k):
            if (a >> i) & 1:
                for d, c in enumerate(g):
                    if c: res[(i + d) % n] ^= 1
        w = 0
        for pos, c in enumerate(res):
            if c: w |= 1 << pos
        words.append(w)
    return words

def cyclic_code_from_reps(reps, n):
    return cyclic_words(gen_from_cosets(reps, n), n)

def even_code(n):
    return [a for a in range(1 << n) if bin(a).count('1') % 2 == 0]

def full_code(n):
    return list(range(1 << n))

def crt(a, b, m, n):
    inv = pow(m, -1, n)
    return (a + m * ((b - a) * inv % n)) % (m * n)

def grid_words(m, n, Rwords):
    """C = E_m (x) R on Z_m x Z_n, returned as CRT-relabeled bitmasks (len mn)."""
    E = even_code(m)
    out = set()
    for rho in Rwords:
        base = 0
        for b in range(n):
            if (rho >> b) & 1:
                for a in range(m):
                    base |= 1 << crt(a, b, m, n)
        for al in E:
            w = base
            if al:
                for a in range(m):
                    if (al >> a) & 1:
                        for b in range(n):
                            w ^= 1 << crt(a, b, m, n)
            out.add(w)
    return out

def check_instance(name, m, n, Rwords, T_R):
    N = m * n
    C = grid_words(m, n, Rwords)
    dimC = len(C).bit_length() - 1
    ok_dim = (len(C) == (1 << ((m - 1) + (n - len(T_R)))))
    # shift invariance (cyclicity)
    sh = set()
    for w in C:
        lo = w & 1
        sh.add((w >> 1) | (lo << (N - 1)))
    ok_cyclic = (sh == C)
    # defining set from generator (min-degree word)
    g = min((w for w in C if w), key=lambda x: (x.bit_length(), x))
    L = ord2(N); mul, gpow = make_gf(L)
    order = (1 << L) - 1; step = order // N
    Tcomp = []
    for t in range(N):
        zt = gpow(step * t % order)
        ev = 0; z = 1
        for j in range(g.bit_length()):
            if (g >> j) & 1: ev = mul(ev, 0) if False else ev ^ z
            z = mul(z, zt)
        if ev == 0: Tcomp.append(t)
    # formula
    S = set()
    for t in range(N):
        a, b = t % m, t % n
        if (a != 0 and b != 0) or (a == 0 and b in T_R):
            S.add(t)
    ok_S = (set(Tcomp) == S)
    ok_size = (len(S) == (m - 1) * (n - 1) + len(T_R)) and (N - len(S) == dimC)
    print(f'[{name}] dim={dimC} (expect {(m-1)+(n-len(T_R))}) dim_ok={ok_dim} '
          f'cyclic={ok_cyclic} |S|={len(S)} S_formula_ok={ok_S} size_dim_ok={ok_size}')
    return all([ok_dim, ok_cyclic, ok_S, ok_size])

def main():
    results = {}
    print('== generalized CRT product lemma: instance battery ==')
    allpass = True
    for (name, m, n, Rwords, T_R) in [
        ('E3 x E5 (m=3,n=5)', 3, 5, even_code(5), [0]),
        ('E5 x E3 (m=5,n=3)', 5, 3, even_code(3), [0]),
        ('E3 x E7 (K3222)', 3, 7, even_code(7), [0]),
        ('E3 x F2^5 (T_R empty)', 3, 5, full_code(5), []),
    ]:
        allpass &= check_instance(name, m, n, Rwords, T_R)
        results[name] = True
    # R31: cyclic [31,10,10] with defining cosets {1,5,11,15} (+0)
    cs31 = doubling_cosets(31)
    def coset_of(rep):
        return next(c for c in cs31 if rep in c)
    T_R31 = sorted(set([0] + coset_of(1) + coset_of(5) + coset_of(11) + coset_of(15)))
    R31 = cyclic_code_from_reps([0, 1, 5, 11, 15], 31)
    print(f'R31: |R|={len(R31)} dim={len(R31).bit_length()-1} |T_R|={len(T_R31)}')
    W = Counter(bin(w).count('1') for w in R31 if w)
    print('R31 W:', dict(sorted(W.items())))
    allpass &= check_instance('E3 x R31 (m=3,n=31, K_atom(929) class)', 3, 31, R31, T_R31)
    # S vs published class reps
    S93 = set()
    for t in range(93):
        a, b = t % 3, t % 31
        if (a != 0 and b != 0) or (a == 0 and b in T_R31):
            S93.add(t)
    cs93 = doubling_cosets(93)
    pub = set()
    for rep in [0, 1, 5, 7, 9, 11, 15, 17, 21, 23, 33]:
        pub.update(next(c for c in cs93 if rep in c))
    print('S(93) == published class reps {0,1,5,7,9,11,15,17,21,23,33} coset union:',
          S93 == pub, f'(|S|={len(S93)})')
    allpass &= (S93 == pub)
    results['S93_vs_published_class'] = (S93 == pub)
    # cubic residue identification
    H = set(); x = 1
    for _ in range(10):
        H.add(x); x = (x * 27) % 31
    def mult_set(S, u): return set((u * s) % 31 for s in S)
    T_15711 = set(T_R31)
    T_13715 = set([0] + coset_of(1) + coset_of(3) + coset_of(7) + coset_of(15))
    ok1 = (T_15711 == ({0} | H | mult_set(H, 9)))
    ok2 = (set(range(31)) - T_15711 == mult_set(H, 3))
    ok3 = (T_13715 == ({0} | H | mult_set(H, 3)))
    ok4 = (set(range(31)) - T_13715 == mult_set(H, 9))
    print(f'T_R({{1,5,11,15}}) == {{0}} U H U 9H: {ok1}; complement == 3H: {ok2}')
    print(f'T_R({{1,3,7,15}}) == {{0}} U H U 3H: {ok3}; complement == 9H: {ok4}')
    print(f'H = <27> (cubic residues mod 31) = {sorted(H)}, 2 in H: {2 in H}')
    print(f'dim R31^perp = 31 - |T_R^c| = 31 - 10 = 21 = (2p+1)/3 (cubic-residue-code dimension pattern)')
    allpass &= all([ok1, ok2, ok3, ok4])
    results['cubic_identification'] = all([ok1, ok2, ok3, ok4])
    # weight-10 spectrum
    R10 = [w for w in R31 if bin(w).count('1') == 10]
    print(f'R31 weight-10 words: {len(R10)} (one shift orbit expected)')
    D = R10[0]
    f = Counter()
    for g in range(1, 31):
        Dg = ((D << g) | (D >> (31 - g))) & ((1 << 31) - 1)
        f[bin(D & Dg).count('1')] += 1
    print('f(g) = |D & (D+g)| spectrum over g=1..30:', dict(sorted(f.items())))
    print('=> NOT a (31,10,3) difference set (would need f == 3 for all g)')
    allpass &= (dict(f) == {2: 10, 3: 10, 4: 10})
    results['f_spectrum'] = dict(f)
    results['R31_W'] = dict(sorted(W.items()))
    results['H'] = sorted(H)
    results['T_R_15711'] = sorted(T_R31)
    print('ALL PASS' if allpass else 'FAIL')
    import json
    json.dump(results, open('crt_product_lemma.json', 'w'), indent=1)
    sys.exit(0 if allpass else 1)

main()
