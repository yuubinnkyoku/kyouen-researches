#!/usr/bin/env python3
"""D2 numeric cross-validation (independent leg of the universal proof).

For ALL units (A,B) with p = A^2+B^2 prime <= Pmax (default 5000), opposite
parity, gcd(A,B)=1, and u in {1,3}: recompute the rotated 10 points and
d1/d2 with the repo's integer formulas (same as k2dverify.py) AND with the
t-polynomial parameterization used by d2verify.py (exact Fractions), then:
  (a) coordinate identities: peval(poly, A/B)*u*B^4 == integer value
  (b) domination: all C(10,5)=252 subset spans >= min(d1,d2)
  (c) witnesses: span(W1) <= d1, span(W2) <= d2
  (d) brute D == min(d1,d2)
All arithmetic exact (Fraction/integer). Output: one summary line.
"""
import sys
import os
from fractions import Fraction
from itertools import combinations
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from d2verify import region_data, NAMES
from poly import peval


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def main(Pmax=5000):
    units = []
    A = 2
    while A * A + 1 <= 2 * Pmax:
        for B in range(1 + (A % 2 == 1), A, 2):
            if A * A + B * B > Pmax:
                break
            if gcd(A, B) != 1:
                continue
            p = A * A + B * B
            if is_prime(p):
                units.append((A, B, p))
        A += 1
    rdata = {}
    for reg in ('Rminus', 'Rplus'):
        _, _, _, _, ex = region_data(reg)
        rdata[reg] = ex
    n_checked = n_dom = n_wit = n_D = n_id = 0
    for (A, B, p) in units:
        t = Fraction(A, B)
        sval = A ** 4 - 6 * A * A * B * B + B ** 4
        reg = 'Rminus' if sval < 0 else 'Rplus'
        ex = rdata[reg]
        for u in (1, 3):
            M2 = p * p * u
            x1 = 2 * A * B * p * u
            h1 = (A * A - B * B) * p * u
            x2 = 4 * A * B * (A * A - B * B) * u
            h2 = abs(sval) * u
            scale = u * B ** 4
            ok_id = (peval(ex['M'], t) * scale == M2 and
                     peval(ex['alpha'], t) * scale == x1 - h1 and
                     peval(ex['beta'], t) * scale == x1 + h1 and
                     peval(ex['gamma'], t) * scale == x2 - h2 and
                     peval(ex['delta'], t) * scale == x2 + h2)
            if not ok_id:
                n_id += 1
            M, al, be, ga, de = (peval(ex[k], t) * scale
                                 for k in ('M', 'alpha', 'beta', 'gamma', 'delta'))
            coord = {
                'a+': (-M, M), 'a-': (M, -M),
                '1a': (al, be), '1b': (be, al),
                '1a-': (-al, -be), '1b-': (-be, -al),
                '2a': (ga, de), '2b': (de, ga),
                '2a-': (-ga, -de), '2b-': (-de, -ga),
            }
            X = [al + M, al + be, al + de, ga + M, ga + be, ga + de, 2 * de, 2 * M]
            d1 = max(X[:6])
            d2 = max(2 * de, 2 * M)
            Dmin = min(d1, d2)
            Dbrute = None
            for S in combinations(NAMES, 5):
                us = [coord[q][0] for q in S]
                vs = [coord[q][1] for q in S]
                sp = max(max(us) - min(us), max(vs) - min(vs))
                if sp < Dmin:
                    n_dom += 1
                if Dbrute is None or sp < Dbrute:
                    Dbrute = sp
            if Dbrute != Dmin:
                n_D += 1
            W1 = ['a+', '1a', '1b-', '2a', '2b-']
            W2 = ['a+', 'a-', '2a', '2b', '2b-']
            for W_, bound in ((W1, d1), (W2, d2)):
                us = [coord[q][0] for q in W_]
                vs = [coord[q][1] for q in W_]
                sp = max(max(us) - min(us), max(vs) - min(vs))
                if sp > bound:
                    n_wit += 1
            n_checked += 1
    print(f'units (p<={Pmax}): {len(units)}  unit-tests: {n_checked} (x u in {{1,3}})')
    print(f'coordinate identity failures: {n_id}')
    print(f'domination failures (252 subsets x units): {n_dom}')
    print(f'witness failures: {n_wit}')
    print(f'brute D == min(d1,d2) failures: {n_D}')
    return 0 if (n_id + n_dom + n_wit + n_D) == 0 else 1


if __name__ == '__main__':
    Pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    sys.exit(main(Pmax))
