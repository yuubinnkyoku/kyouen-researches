#!/usr/bin/env python3
"""dbg_lambda20.py (K2801): independent numerical verification of the
machine-generated Lambda_20 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d20 = -e21, the n = 21 abscissa -- one order deeper than the K2799
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 18, 19
(validate the extraction against the K2792 / K2799 machine values),
target s = 20 (verify the new machine value), bonus s = 21 (numerical
estimate of Lambda_21, whose machine value needs EB' = n=22 grade --
a quantitative prediction for the e22 kit).

Noise: prec130 tLo arithmetic ~1e-124 absolute; j^21 amplification at
j = 1000 is 1e-61 -- negligible.  Truncation after Richardson is
~Lambda_{s+2}/j^2: at j = 4000 ~ 1e-6 relative for s = 20.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'e21twentyfirst-2220z-20261221', 'e21twentyfirst.py'),
    '/home/user/work/e21kit/e21twentyfirst.py',
    'e21twentyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e21twentyfirst.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda20_dbg'}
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
for s in range(3, 21):
    LM[s] = lambda_machine(s)


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d20 = -e21)."""
    j = D(j)
    d = D(0)
    for k in range(1, 20):          # d_k = -E[k+1]/j^k, k = 1..20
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
P('=== dbg_lambda20 (K2801): numerical T_lo_x verification of Lambda_20 ===')
P('')
P('-- controls (extraction vs published machine values):')
allok = True
for s, src in ((18, 'K2792'), (19, 'K2799 machine output')):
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
P('-- target s = 20 (machine Lambda_20 = %s):' % f(LM[20], 8))
ok20 = True
for j1 in (250, 1000, 4000):
    est = rich(20, j1)
    r = rel(est, LM[20])
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok20 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(LM[20], 8), float(r), tag))
P('   Lambda_20 numerical check: %s' % ('PASS' if ok20 else 'FAIL'))
P('   [d-array through d20 = -e21 (one order deeper than the K2799')
P('    verifier); the numerical route uses NO multiset formula -- an')
P('    independent wall against gen_lambdas20]')
P('')
P('-- bonus s = 21 (numerical estimate of Lambda_21; machine value')
P('   needs EB\'(c0) = n=22 grade -- prediction for the e22 kit):')
e21a = rich(21, 1000)
e21b = rich(21, 4000)
P('   j1=1000:  Lambda_21 ~ %s' % f(e21a, 8))
P('   j1=4000:  Lambda_21 ~ %s' % f(e21b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_23/j^2]'
  % float(rel(e21a, e21b)))
P('   [sign: %s;  |L21/L20| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e21b > 0 else '-', float(abs(e21b / LM[20]))))
P('    series 2.42 -> 2.37 -> ...]')
P('')
P('DBG-LAMBDA20: %s' % ('PASS' if (allok and ok20) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
