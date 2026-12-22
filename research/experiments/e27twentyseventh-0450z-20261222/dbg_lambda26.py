#!/usr/bin/env python3
"""dbg_lambda26.py (K2813): independent numerical verification of the
machine-generated Lambda_26 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d26 = -e27, the n = 27 abscissa -- one order deeper than the K2811
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 24, 25
(validate the extraction against the K2809 machine value and the
K2811 PUBLISHED prec130 string), target s = 26 (verify the new K2813
machine value, embedded below as the published prec130 string from
gen_lambdas26 run1), bonus s = 27 (numerical estimate of Lambda_27,
whose machine value needs EH'(c0) = n = 28 grade -- a quantitative
prediction for the e28 kit).

The machine route (gen_lambdas26) consumes the 13 new e27-kit
DERIVATIVES (EG'(c0)..W13th(c0)) and NOT the e27 value; this numerical
route consumes e27 (d26 = -e27) and NOT the new derivatives: the two
walls are genuinely independent.

Noise: prec130 tLo arithmetic ~1e-124 absolute; j^26 amplification at
j = 1000 is ~1e-46 -- negligible vs signal ~1e6.  Truncation after
Richardson is ~Lambda_{s+2}/j^2: at j = 4000 ~ 3e-7 relative for
s = 26.  Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e27twentyseventh.py'),
    '/home/user/work/e27kit/e27twentyseventh.py',
    'e27twentyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e27twentyseventh.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda26_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2811 machine output, Lambda_25 full prec130 (published string; the
# control below extracts numerically against THIS string, not an
# in-process recompute).
L25_PUB_FULL = ('473940.396260871855267737908305455677879980226209354345'
                '065906093245770670409805643893632052291489667647860997286'
                '9503360201186638077')

# K2813 machine output, Lambda_26 full prec130 (gen_lambdas26 run1
# published string -- the TARGET this verifier checks numerically).
L26_PUB_FULL = ('-1065842.896675273270052316253105163784491513483905223964'
                '974323652146841101464340424049296803054803572561490522724'
                '534440448212772814')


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
for s in range(3, 27):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_26 must reproduce the published K2813
# string (sanity anchor; the numerical target below uses the string).
mine26 = str(LM[26])
n = min(len(mine26), len(L26_PUB_FULL))
i = 0
while i < n and mine26[i] == L26_PUB_FULL[i]:
    i += 1
CP26 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d26 = -e27)."""
    j = D(j)
    d = D(0)
    for k in range(1, 27):          # d_k = -E[k+1]/j^k, k = 1..26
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
P('=== dbg_lambda26 (K2813): numerical T_lo_x verification of Lambda_26 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_26 vs published K2813')
P('   string (gen_lambdas26 run1): common prefix = %d chars  [%s]'
  % (CP26, 'PASS' if CP26 >= 100 else 'FAIL'))
anchor_ok = CP26 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src in ((24, 'K2809 machine output'), (25, 'K2811 published prec130 string')):
    target = LM[s] if s == 24 else D(L25_PUB_FULL)
    for j1 in (250, 1000):
        est = rich(s, j1)
        r = rel(est, target)
        tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
        if tag == 'FAIL':
            allok = False
        P('   s=%d j1=%-5d est = %s   machine = %s   rel %.2e  [%s]  (%s)'
          % (s, j1, f(est, 8), f(target, 8), float(r), tag, src))
P('   controls: %s' % ('ALL PASS' if allok else 'FAIL'))
P('')
P('-- target s = 26 (published K2813 machine Lambda_26 = %s):'
  % f(D(L26_PUB_FULL), 8))
ok26 = True
for j1 in (250, 1000, 4000):
    est = rich(26, j1)
    r = rel(est, D(L26_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok26 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L26_PUB_FULL), 8), float(r), tag))
P('   Lambda_26 numerical check: %s' % ('PASS' if ok26 else 'FAIL'))
P('   [d-array through d26 = -e27 (one order deeper than the K2811')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas26:')
P("    the machine route consumes EG'(c0)..W13th(c0), this route")
P('    consumes e27 itself]')
P('   K2811 numerical prediction was -1065842.81 (weak, spread rel')
P('   1.27e-6): the machine value above CONFIRMS it]')
P('')
P('-- bonus s = 27 (numerical estimate of Lambda_27; machine value')
P("   needs EH'(c0) = n=28 grade -- prediction for the e28 kit):")
e27a = rich(27, 1000)
e27b = rich(27, 4000)
P('   j1=1000:  Lambda_27 ~ %s' % f(e27a, 8))
P('   j1=4000:  Lambda_27 ~ %s' % f(e27b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_29/j^2]'
  % float(rel(e27a, e27b)))
P('   [sign: %s;  |L27/L26| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e27b > 0 else '-', float(abs(e27b / D(L26_PUB_FULL)))))
P('    series 2.2853 -> 2.2701 -> 2.2582 -> 2.2489 -> ...]')
P('')
P('DBG-LAMBDA26: %s' % ('PASS' if (allok and ok26) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
