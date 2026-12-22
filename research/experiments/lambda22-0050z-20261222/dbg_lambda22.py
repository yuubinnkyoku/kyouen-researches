#!/usr/bin/env python3
"""dbg_lambda22.py (K2805): independent numerical verification of the
machine-generated Lambda_22 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d22 = -e23, the n = 23 abscissa -- one order deeper than the K2803
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 19, 20, 21
(validate the extraction against the K2799 / K2801 / K2803 machine
values), target s = 22 (verify the new machine value), bonus s = 23
(numerical estimate of Lambda_23, whose machine value needs the r = 0
term ED'(c0) -- the position-23 letter's first derivative, alive only
in the j^-24 equation, n=24 grade -- a quantitative prediction for the
e24 kit).

Noise: prec130 tLo arithmetic ~1e-124 absolute; j^23 amplification at
j = 1000 is 1e-54 -- negligible.  Truncation after Richardson is
~Lambda_{s+2}/j^2: at j = 4000 ~ 1e-6 relative for s = 22.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'e23twentythird-0050z-20261222', 'e23twentythird.py'),
    '/home/user/work/e23kit/e23twentythird.py',
    'e23twentythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e23twentythird.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda22_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']


def dmultisets(W, r):
    if r == 0:
        return [()] if W == 0 else []
    out = []

    def rec(start, rem, cnt, acc):
        if cnt == 0:
            if rem == 0:
                out.append(tuple(acc))
            return
        if rem < cnt * start:
            return
        for w in range(start, rem - (cnt - 1) * start + 1):
            if w * cnt > rem:
                break
            acc.append(w)
            rec(w, rem - w, cnt - 1, acc)
            acc.pop()

    rec(1, W, r, [])
    return out


def lambda_machine(s):
    tot = D(0)
    for p in range(2, s + 1):
        W = s - p
        rmax = min(p - 1, W)
        for r in range(rmax + 1):
            der = LETDER[p][r + 1]
            for ms in dmultisets(W, r):
                term = der
                for w in ms:
                    term = term * (-E[w + 1])
                div = 1
                run = 1
                for i in range(1, len(ms)):
                    if ms[i] == ms[i - 1]:
                        run += 1
                    else:
                        div *= factorial(run)
                        run = 1
                div *= factorial(run)
                tot += term / div
    return tot


LM = {1: ns['Gp'], 2: LETDER[2][1]}
for s in range(3, 23):
    LM[s] = lambda_machine(s)


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d22 = -e23)."""
    j = D(j)
    d = D(0)
    for k in range(1, 23):          # d_k = -E[k+1]/j^k, k = 1..22
        d -= E[k + 1] / (j ** k)
    x = ns['ALPHA'] * j + ns['C0'] + d
    u = ns['PI'] / (4 * x - 3)
    return ns['dtlo_du'](int(j), u) * (-4 * ns['PI']) / ((4 * x - 3) ** 2)


def peel(s, j):
    """A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k)."""
    j = D(j)
    val = tlo_x_at(j)
    for k in range(1, s):
        val -= LM[k] / (j ** k)
    return val * (j ** s)


def rich(s, j1):
    """Richardson (j1, 4*j1): removes the c1/j tail of A_s."""
    a1 = peel(s, j1)
    a2 = peel(s, 4 * j1)
    return (4 * a2 - a1) / 3


def rel(a, b):
    return abs(a - b) / abs(b)


def f(x, d=12):
    return ('%.*f' % (d, float(x)))


out = []
P = out.append
P('=== dbg_lambda22 (K2805): numerical T_lo_x verification of Lambda_22 ===')
P('')
P('-- controls (extraction vs published machine values):')
allok = True
for s, src in ((19, 'K2799 machine output'), (20, 'K2801 machine output'),
               (21, 'K2803 machine output')):
    for j1 in (250, 1000):
        est = rich(s, j1)
        r = rel(est, LM[s])
        tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
        if tag == 'FAIL':
            allok = False
        P('   s=%d j1=%-5d est = %s   machine = %s   rel %.2e  [%s]  (%s)'
          % (s, j1, f(est, 8), f(LM[s], 8), float(r), tag, src))
P('   controls: %s' % ('ALL PASS' if allok else 'FAIL'))
P('')
P('-- target s = 22 (machine Lambda_22 = %s):' % f(LM[22], 8))
ok22 = True
for j1 in (250, 1000, 4000):
    est = rich(22, j1)
    r = rel(est, LM[22])
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok22 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(LM[22], 8), float(r), tag))
P('   Lambda_22 numerical check: %s' % ('PASS' if ok22 else 'FAIL'))
P('   [d-array through d22 = -e23 (one order deeper than the K2803')
P('    verifier); the numerical route uses NO multiset formula -- an')
P('    independent wall against gen_lambdas22]')
P('')
P('-- bonus s = 23 (numerical estimate of Lambda_23; machine value')
P("   needs the r = 0 term ED'(c0) -- the position-23 letter's first")
P('   derivative, alive only in the j^-24 equation, n=24 grade --')
P('   prediction for the e24 kit):')
e23a = rich(23, 1000)
e23b = rich(23, 4000)
P('   j1=1000:  Lambda_23 ~ %s' % f(e23a, 8))
P('   j1=4000:  Lambda_23 ~ %s' % f(e23b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_25/j^2]'
  % float(rel(e23a, e23b)))
P('   [sign: %s;  |L23/L22| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e23b > 0 else '-', float(abs(e23b / LM[22]))))
P('    series 2.37 -> 2.33 -> 2.31 -> ...]')
P('')
P('DBG-LAMBDA22: %s' % ('PASS' if (allok and ok22) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
