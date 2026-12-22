#!/usr/bin/env python3
"""dbg_lambda27.py (K2815): independent numerical verification of the
machine-generated Lambda_27 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d27 = -e28, the n = 28 abscissa -- one order deeper than the K2813
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 25, 26
(validate the extraction against the K2811 and K2813 PUBLISHED prec130
strings), target s = 27 (verify the new K2815 machine value, embedded
below as the published prec130 string from gen_lambdas27 run1), bonus
s = 28 (numerical estimate of Lambda_28, whose machine value needs
EI'(c0) = n = 29 grade -- a quantitative prediction for the e29 kit).

The machine route (gen_lambdas27) consumes the 14 new e28-kit
DERIVATIVES (EH'(c0)..W14th(c0)) and NOT the e28 value; this numerical
route consumes e28 (d27 = -e28) and NOT the new derivatives: the two
walls are genuinely independent.

Noise: prec130 tLo arithmetic ~1e-124 absolute; j^27 amplification at
j = 1000 is ~1e-43 -- negligible vs signal ~2.4e6.  Truncation after
Richardson is ~Lambda_{s+2}/j^2: at j = 4000 ~ 1e-7 relative for
s = 27.  Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e28twentyeighth.py'),
    '/home/user/work/e28kit/e28twentyeighth.py',
    'e28twentyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e28twentyeighth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda27_dbg'}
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

# K2813 machine output, Lambda_26 full prec130 (published string).
L26_PUB_FULL = ('-1065842.896675273270052316253105163784491513483905223964'
                '974323652146841101464340424049296803054803572561490522724'
                '534440448212772814')

# K2815 machine output, Lambda_27 full prec130 (gen_lambdas27 run1
# published string -- the TARGET this verifier checks numerically).
L27_PUB_FULL = ('2389019.804798927446234151043310312756204613868986215821'
                '812112588238074034708431186006361773601793465878632315512'
                '775895594068105752')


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
for s in range(3, 28):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_27 must reproduce the published K2815
# string (sanity anchor; the numerical target below uses the string).
mine27 = str(LM[27])
n = min(len(mine27), len(L27_PUB_FULL))
i = 0
while i < n and mine27[i] == L27_PUB_FULL[i]:
    i += 1
CP27 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d27 = -e28)."""
    j = D(j)
    d = D(0)
    for k in range(1, 28):          # d_k = -E[k+1]/j^k, k = 1..27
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
P('=== dbg_lambda27 (K2815): numerical T_lo_x verification of Lambda_27 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_27 vs published K2815')
P('   string (gen_lambdas27 run1): common prefix = %d chars  [%s]'
  % (CP27, 'PASS' if CP27 >= 100 else 'FAIL'))
anchor_ok = CP27 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src in ((25, 'K2811 published prec130 string'),
               (26, 'K2813 published prec130 string')):
    target = D(L25_PUB_FULL) if s == 25 else D(L26_PUB_FULL)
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
P('-- target s = 27 (published K2815 machine Lambda_27 = %s):'
  % f(D(L27_PUB_FULL), 8))
ok27 = True
for j1 in (250, 1000, 4000):
    est = rich(27, j1)
    r = rel(est, D(L27_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok27 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L27_PUB_FULL), 8), float(r), tag))
P('   Lambda_27 numerical check: %s' % ('PASS' if ok27 else 'FAIL'))
P('   [d-array through d27 = -e28 (one order deeper than the K2813')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas27:')
P("    the machine route consumes EH'(c0)..W14th(c0), this route")
P('    consumes e28 itself]')
P('   K2813 numerical prediction was +2389019.60335438 (weak, spread')
P('   rel 1.26e-6): the machine value above CONFIRMS it (diff 0.20)]')
P('')
P('-- bonus s = 28 (numerical estimate of Lambda_28; machine value')
P("   needs EI'(c0) = n=29 grade -- prediction for the e29 kit):")
e28a = rich(28, 1000)
e28b = rich(28, 4000)
P('   j1=1000:  Lambda_28 ~ %s' % f(e28a, 8))
P('   j1=4000:  Lambda_28 ~ %s' % f(e28b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_30/j^2]'
  % float(rel(e28a, e28b)))
P('   [sign: %s;  |L28/L27| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e28b > 0 else '-', float(abs(e28b / D(L27_PUB_FULL)))))
P('    series 2.2701 -> 2.2582 -> 2.2489 -> 2.2414 -> ...]')
P('')
P('DBG-LAMBDA27: %s' % ('PASS' if (allok and ok27) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
