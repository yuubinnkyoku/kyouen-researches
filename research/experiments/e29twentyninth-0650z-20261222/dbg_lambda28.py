#!/usr/bin/env python3
"""dbg_lambda28.py (K2817): independent numerical verification of the
machine-generated Lambda_28 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d28 = -e29, the n = 29 abscissa -- one order deeper than the K2815
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 26, 27
(validate the extraction against the K2813 and K2815 PUBLISHED prec130
strings), target s = 28 (verify the new K2817 machine value, embedded
below as the published prec130 string from gen_lambdas28 run1), bonus
s = 29 (numerical estimate of Lambda_29, whose machine value needs
EJ'(c0) = n = 30 grade -- a quantitative prediction for the e30 kit).

The machine route (gen_lambdas28) consumes the 14 new e29-kit
DERIVATIVES (EI'(c0)..X14th(c0)) and NOT the e29 value; this numerical
route consumes e29 (d28 = -e29) and NOT the new derivatives: the two
walls are genuinely independent.

Noise: prec130 tLo arithmetic ~1e-124 absolute; j^28 amplification at
j = 1000 is ~1e-40 -- negligible vs signal ~5.3e6.  Truncation after
Richardson is ~Lambda_{s+2}/j^2: at j = 4000 ~ 1e-7 relative for
s = 28.  Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e29twentyninth.py'),
    '/home/user/work/e29kit/e29twentyninth.py',
    'e29twentyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e29twentyninth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda28_dbg'}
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

# K2817 machine output, Lambda_28 full prec130 (gen_lambdas28 run1
# published string -- the TARGET this verifier checks numerically).
L28_PUB_FULL = ('-5340471.351029218646042996791322605554134002391927758338'
                '552562077100909525312549984038848610014193568402946418112'
                '005701383626534036')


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
for s in range(3, 29):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_28 must reproduce the published K2817
# string (sanity anchor; the numerical target below uses the string).
mine28 = str(LM[28])
n = min(len(mine28), len(L28_PUB_FULL))
i = 0
while i < n and mine28[i] == L28_PUB_FULL[i]:
    i += 1
CP28 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d28 = -e29)."""
    j = D(j)
    d = D(0)
    for k in range(1, 29):          # d_k = -E[k+1]/j^k, k = 1..28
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
P('=== dbg_lambda28 (K2817): numerical T_lo_x verification of Lambda_28 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_28 vs published K2817')
P('   string (gen_lambdas28 run1): common prefix = %d chars  [%s]'
  % (CP28, 'PASS' if CP28 >= 100 else 'FAIL'))
anchor_ok = CP28 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src in ((26, 'K2813 published prec130 string'),
               (27, 'K2815 published prec130 string')):
    target = D(L26_PUB_FULL) if s == 26 else D(L27_PUB_FULL)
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
P('-- target s = 28 (published K2817 machine Lambda_28 = %s):'
  % f(D(L28_PUB_FULL), 8))
ok28 = True
for j1 in (250, 1000, 4000):
    est = rich(28, j1)
    r = rel(est, D(L28_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok28 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L28_PUB_FULL), 8), float(r), tag))
P('   Lambda_28 numerical check: %s' % ('PASS' if ok28 else 'FAIL'))
P('   [d-array through d28 = -e29 (one order deeper than the K2815')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas28:')
P("    the machine route consumes EI'(c0)..X14th(c0), this route")
P('    consumes e29 itself]')
P('   K2815 numerical prediction was -5340470.90 (weak, spread')
P('   rel 1.25e-6): the machine value above CONFIRMS it (diff 0.45)]')
P('')
P('-- bonus s = 29 (numerical estimate of Lambda_29; machine value')
P("   needs EJ'(c0) = n=30 grade -- prediction for the e30 kit):")
e29a = rich(29, 1000)
e29b = rich(29, 4000)
P('   j1=1000:  Lambda_29 ~ %s' % f(e29a, 8))
P('   j1=4000:  Lambda_29 ~ %s' % f(e29b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_31/j^2]'
  % float(rel(e29a, e29b)))
P('   [sign: %s;  |L29/L28| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e29b > 0 else '-', float(abs(e29b / D(L28_PUB_FULL)))))
P('    series 2.2582 -> 2.2489 -> 2.2414 -> 2.2354 -> ...]')
P('')
P('DBG-LAMBDA28: %s' % ('PASS' if (allok and ok28) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
