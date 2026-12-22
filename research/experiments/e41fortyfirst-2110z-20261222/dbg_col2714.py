#!/usr/bin/env python3
"""dbg_col2714.py -- third-route adjudication of the K2848 column
(p=27, k=14) = EH14th(c0).

The e41 module (NMAX=41, prec62) says ...306306[0]81240..., the
published K2848 lightweight route (e40 kit, prec130) says
...306306[8]81240...  This script adjudicates with INDEPENDENT
computations:

  (A) rerun the K2848 extension itself (e40 kit LET[27], pderiv x14,
      peval at B0) at prec62 AND prec300 -- does the published string
      reproduce from K2848's own code?
  (B) TAYLOR-SHIFT route on the SAME poly LET[27] (e40 kit): expand
      P(B0 + x) by repeated synthetic division (a completely different
      code path from pderiv+peval); the x^14 coefficient IS
      P^(14)(B0)/14!.
  (C) the same Taylor-shift route on the e41 module's LET[27]
      (NMAX=41) -- are the two kits' LET[27] polys identical?
  (D) coefficient-level diff of LET[27] between the two kits.

Pure Decimal, deterministic.
"""
import os
from decimal import getcontext

HERE = os.path.dirname(os.path.abspath(__file__))


def load(src_path, prec, tol_exp, big_exp):
    SRC = open(src_path).read()
    SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
    SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
    SRC = (SRC.replace('getcontext().prec = 62',
                       'getcontext().prec = %d' % prec)
              .replace('TOL = D(10) ** -56',
                       'TOL = D(10) ** -%d' % tol_exp)
              .replace('BIG = D(10) ** -50',
                       'BIG = D(10) ** -%d' % big_exp))
    ns = {'__name__': 'adjudicate'}
    exec(SRC, ns)
    return ns


def extder(ns, p, k):
    """the kit's own formula (K2848 extension): pderiv^k then peval."""
    D = ns['D']
    poly = ns['LET'][p]
    for _ in range(k):
        poly = ns['pderiv'](poly)
    return ns['peval'](poly, ns['B0']) * (D(-1) ** k) / (ns['ALPHA'] ** k)


def taylor_shift(ns, p, c):
    """coefficients of P(c + x) via repeated synthetic division by
    (x - c), collecting remainders: t[r] is the coefficient of x^r in
    P(c + x), i.e. P^(r)(c)/r!.  Completely independent of
    pderiv/peval."""
    D = ns['D']
    a = [D(x) for x in ns['LET'][p]]
    t = []
    while len(a) > 1:
        n = len(a)
        q = [D(0)] * (n - 1)
        acc = a[n - 1]
        q[n - 2] = acc
        for i in range(n - 3, -1, -1):
            acc = a[i + 1] + c * acc
            q[i] = acc
        rem = a[0] + c * acc
        t.append(rem)
        a = q
    t.append(a[0])
    return t


PUB = '44727735687.33560330630608124077593543661733138735'  # the REPO file string (grep-verified)

print('=== dbg_col2714: adjudication of K2848 column (p=27,k=14) ===')
print('published (K2848, 50 chars):', PUB)

# (A) K2848's own extension, e40 kit, at prec62 and prec300
for prec, tol, big in ((62, 56, 50), (300, 290, 284)):
    ns = load(os.path.join(HERE, 'e40fortieth.py'), prec, tol, big)
    v = extder(ns, 27, 14)
    s = str(v)
    print('(A) e40 kit extder(27,14) prec%d: %s' % (prec, s[:60]))
    print('    startswith published? %s' % s.startswith(PUB))

# (C)/(B) Taylor-shift route
ns = load(os.path.join(HERE, 'e40fortieth.py'), 130, 124, 118)
D = ns['D']
t = taylor_shift(ns, 27, ns['B0'])
fact14 = D(1)
for i in range(2, 15):
    fact14 *= i
v_b = t[14] * fact14 * (D(-1) ** 14) / (ns['ALPHA'] ** 14)
print('(B) e40 kit Taylor-shift x^14 * 14! route prec130:')
print('    %s' % str(v_b)[:60])
print('    startswith published? %s' % str(v_b).startswith(PUB))

# (D) e41 module LET[27] vs e40 kit LET[27]
ns41 = load(os.path.join(HERE, 'e41fortyfirst.py'), 62, 56, 50)
ns40 = load(os.path.join(HERE, 'e40fortieth.py'), 62, 56, 50)
p2740 = ns40['LET'][27]
p2741 = ns41['LET'][27]
print('(D) LET[27] coefficient count: e40=%d e41=%d'
      % (len(p2740), len(p2741)))
worst, wi = D(0), -1
for i, (a, b) in enumerate(zip(p2740, p2741)):
    d = abs(a - b)
    if d > worst:
        worst, wi = d, i
print('    worst |coeff diff| = %s at index %d' % (str(worst)[:8], wi))

# Taylor-shift on the e41 module's poly too
t41 = taylor_shift(ns41, 27, ns41['B0'])
v_c = t41[14] * fact14 * (D(-1) ** 14) / (ns41['ALPHA'] ** 14)
print('(C) e41 module Taylor-shift route prec62:')
print('    %s' % str(v_c)[:60])
print('    startswith published? %s' % str(v_c).startswith(PUB))
mod = extder(ns41, 27, 14)
print('    e41 module LETDER[27][14] = %s' % str(mod)[:60])
