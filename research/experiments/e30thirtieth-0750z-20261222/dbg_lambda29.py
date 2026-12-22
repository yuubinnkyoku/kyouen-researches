#!/usr/bin/env python3
"""dbg_lambda29.py (K2819): independent numerical verification of the
machine-generated Lambda_29 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d29 = -e30, the n = 30 abscissa -- one order deeper than the K2817
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 27, 28
(validate the extraction against the K2815 and K2817 PUBLISHED prec130
strings), target s = 29 (verify the new K2819 machine value, embedded
below as the published prec130 string from gen_lambdas29 run1), bonus
s = 30 (numerical estimate of Lambda_30, whose machine value needs
EK'(c0) = n = 31 grade -- a quantitative prediction for the e31 kit).

The machine route (gen_lambdas29) consumes the 15 new e30-kit
DERIVATIVES (EJ'(c0)..X15th(c0)) and NOT the e30 value; this numerical
route consumes e30 (d29 = -e30) and NOT the new derivatives: the two
walls are genuinely independent.

Noise: prec130 tLo arithmetic ~1e-124 absolute; j^29 amplification at
j = 1000 is ~1e-34 -- negligible vs signal ~1.2e7.  Truncation after
Richardson is ~Lambda_{s+2}/j^2: at j = 4000 ~ 1e-7 relative for
s = 29.  Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e30thirtieth.py'),
    '/home/user/work/e30kit/e30thirtieth.py',
    'e30thirtieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e30thirtieth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda29_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2813 machine output, Lambda_26 full prec130 (published string).
L26_PUB_FULL = ('-1065842.896675273270052316253105163784491513483905223964'
                '974323652146841101464340424049296803054803572561490522724'
                '534440448212772814')

# K2815 machine output, Lambda_27 full prec130 (published string).
L27_PUB_FULL = ('2389019.804798927446234151043310312756204613868986215821'
                '812112588238074034708431186006361773601793465878632315512'
                '775895594068105752')

# K2817 machine output, Lambda_28 full prec130 (published string).
L28_PUB_FULL = ('-5340471.351029218646042996791322605554134002391927758338'
                '552562077100909525312549984038848610014193568402946418112'
                '005701383626534036')

# K2819 machine output, Lambda_29 full prec130 (gen_lambdas29 run1
# published string -- the TARGET this verifier checks numerically).
L29_PUB_FULL = ('11912134.427910050164816481936024179432882373671863158252'
                '186535026401312592266945743907822906639467783312327114297'
                '05311969364204342')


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
for s in range(3, 30):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_29 must reproduce the published K2819
# string (sanity anchor; the numerical target below uses the string).
mine29 = str(LM[29])
n = min(len(mine29), len(L29_PUB_FULL))
i = 0
while i < n and mine29[i] == L29_PUB_FULL[i]:
    i += 1
CP29 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d29 = -e30)."""
    j = D(j)
    d = D(0)
    for k in range(1, 30):          # d_k = -E[k+1]/j^k, k = 1..29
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
P('=== dbg_lambda29 (K2819): numerical T_lo_x verification of Lambda_29 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_29 vs published K2819')
P('   string (gen_lambdas29 run1): common prefix = %d chars  [%s]'
  % (CP29, 'PASS' if CP29 >= 100 else 'FAIL'))
anchor_ok = CP29 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src in ((27, 'K2815 published prec130 string'),
               (28, 'K2817 published prec130 string')):
    target = D(L27_PUB_FULL) if s == 27 else D(L28_PUB_FULL)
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
P('-- target s = 29 (published K2819 machine Lambda_29 = %s):'
  % f(D(L29_PUB_FULL), 8))
ok29 = True
for j1 in (250, 1000, 4000):
    est = rich(29, j1)
    r = rel(est, D(L29_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok29 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L29_PUB_FULL), 8), float(r), tag))
P('   Lambda_29 numerical check: %s' % ('PASS' if ok29 else 'FAIL'))
P('   [d-array through d29 = -e30 (one order deeper than the K2817')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas29:')
P("    the machine route consumes EJ'(c0)..X15th(c0), this route")
P('    consumes e30 itself]')
P('   K2817 numerical prediction was +11912133.44 (weak, spread')
P('   rel 1.24e-6): the machine value above CONFIRMS it (diff 0.99)]')
P('')
P('-- bonus s = 30 (numerical estimate of Lambda_30; machine value')
P("   needs EK'(c0) = n=31 grade -- prediction for the e31 kit):")
e30a = rich(30, 1000)
e30b = rich(30, 4000)
P('   j1=1000:  Lambda_30 ~ %s' % f(e30a, 8))
P('   j1=4000:  Lambda_30 ~ %s' % f(e30b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_32/j^2]'
  % float(rel(e30a, e30b)))
P('   [sign: %s;  |L30/L29| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e30b > 0 else '-', float(abs(e30b / D(L29_PUB_FULL)))))
P('    series 2.2489 -> 2.2414 -> 2.2354 -> 2.2305 -> ...]')
P('')
P('DBG-LAMBDA29: %s' % ('PASS' if (allok and ok29) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
