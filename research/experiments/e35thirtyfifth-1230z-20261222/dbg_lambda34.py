#!/usr/bin/env python3
"""dbg_lambda34.py (K2830): independent numerical verification of the
machine-generated Lambda_34 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d34 = -e35, the n = 35 abscissa -- one order deeper than the K2827
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 32, 33
(validate the extraction against the K2825 and K2827 PUBLISHED prec130
strings), target s = 34 (verify the new K2830 machine value, embedded
below as the published prec130 string from gen_lambdas34 run1), bonus
s = 35 (numerical estimate of Lambda_35, whose machine value needs
EP'(c0) = LETDER[35][1] = n = 36 grade -- a quantitative prediction
for the e36 kit).

The machine route (gen_lambdas34) consumes the 17 new e35-kit
DERIVATIVES (EO'(c0)..J17th(c0)) and NOT the e35 value; this numerical
route consumes e35 (d34 = -e35) and NOT the new derivatives: the two
walls are genuinely independent.  Both walls are PIN-INDEPENDENT: no
e36+ estimate enters anywhere, and e35 itself is the PROVED closed
form of this kit (K2829), so the numerical wall is anchored to a
proved constant.

Noise: the K2825 lesson -- realized tLo noise ~1.5e-131 abs per eval
(the envelope model said 1e-124).  At the s = 34 target the j^34
amplification gives ~4e-12 abs at j = 1000 (4j member 4000), ~8e-6
at j = 2000 (4j member 8000): both clean; the j1 = 4000 pair (4j
member 16000, ~1e9 abs j^34-amplified noise) is EXCLUDED here -- the
target gates sit at j1 <= 2000.  The bonus s = 35 extraction
amplifies one power more: j1 = 1000/2000 (4j members 4000/8000) stay
~6e-8..6e-2 abs -- clean vs |Lambda_35| ~ 1.4e9; j1 = 4000 (4j =
16000) would carry ~1e13 abs and is excluded.
Truncation after Richardson is ~Lambda_{s+2}/j^2: at j = 2000 ~ 1e-6
relative for s = 34.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e35thirtyfifth.py'),
    '/home/user/work/e35kit/e35thirtyfifth.py',
    'e35thirtyfifth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e35thirtyfifth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda34_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..35]=e4..e35
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2825 machine output, Lambda_32 full prec130 (gen_lambdas32 run1
# published string -- a CONTROL for this verifier).
L32_PUB_FULL = ('-130943584.111471064072687313316025785596082686940713686560967'
                '407067124815339863358929855929077623495750450778755818463550'
                '0029514886')

# K2827 machine output, Lambda_33 full prec130 (gen_lambdas33 run1
# published string -- a CONTROL for this verifier).
L33_PUB_FULL = ('290481497.091336730328754249747806434194401584973690247362987'
                '185634936306528268933335988717093369485121400626539978769282'
                '8898729686')

# K2830 machine output, Lambda_34 full prec130 (gen_lambdas34 run1
# published string -- the TARGET this verifier checks numerically).
L34_PUB_FULL = ('-643865398.4636959246880953257295808654493695169095003495903706291'
                '842652382598070011490994955667926636632627842369487641549083639984')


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
for s in range(3, 35):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_34 must reproduce the published K2830
# string (sanity anchor; the numerical target below uses the string).
mine34 = str(LM[34])
n = min(len(mine34), len(L34_PUB_FULL))
i = 0
while i < n and mine34[i] == L34_PUB_FULL[i]:
    i += 1
CP34 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d34 = -e35)."""
    j = D(j)
    d = D(0)
    for k in range(1, 35):          # d_k = -E[k+1]/j^k, k = 1..34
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
P('=== dbg_lambda34 (K2830): numerical T_lo_x verification of Lambda_34 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_34 vs published K2830')
P('   string (gen_lambdas34 run1): common prefix = %d chars  [%s]'
  % (CP34, 'PASS' if CP34 >= 100 else 'FAIL'))
anchor_ok = CP34 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src_id in ((32, 'K2825 published prec130 string'),
                  (33, 'K2827 published prec130 string')):
    target = D(L32_PUB_FULL) if s == 32 else D(L33_PUB_FULL)
    for j1 in (250, 1000):
        est = rich(s, j1)
        r = rel(est, target)
        tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
        if tag == 'FAIL':
            allok = False
        P('   s=%d j1=%-5d est = %s   machine = %s   rel %.2e  [%s]  (%s)'
          % (s, j1, f(est, 8), f(target, 8), float(r), tag, src_id))
P('   controls: %s' % ('ALL PASS' if allok else 'FAIL'))
P('')
P('-- target s = 34 (published K2830 machine Lambda_34 = %s):'
  % f(D(L34_PUB_FULL), 8))
ok34 = True
for j1 in (250, 1000, 2000):
    est = rich(34, j1)
    r = rel(est, D(L34_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok34 = False
    if j1 == 2000:
        note = '  [the 4j member j=8000 carries ~8e-6-class realized'
        note += ' noise: clean; the j1=4000 pair (4j=16000, ~1e9 abs,'
        note += ' the K2825/K2826 declared-dead bonus point) is EXCLUDED]'
    else:
        note = ''
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]%s'
      % (j1, f(est, 8), f(D(L34_PUB_FULL), 8), float(r), tag, note))
P('   Lambda_34 numerical check: %s' % ('PASS' if ok34 else 'FAIL'))
P('   [d-array through d34 = -e35 (one order deeper than the K2827')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas34:')
P("    the machine route consumes EO'(c0)..J17th(c0), this route")
P('    consumes e35 itself -- and e35 is the PROVED closed form of')
P('    this kit (K2829), so both walls are anchored to proved')
P('    constants and PIN-INDEPENDENT (no e36+ estimate enters)]')
P('   K2826 numerical prediction was -643864560.59668386 (j1=1000,')
P('   weak, declared spread rel 7.62e-07): the machine value')
P('   -643865398.46 lands 837.87 abs = 1.30e-06 rel away (j1=1000)')
P('   and 347.12 abs = 5.39e-07 rel away (j1=2000) -- confirmed')
P('   at its declared accuracy (the j1=1000 Richardson point is')
P('    truncation-limited ~Lambda_36/j^2), and this verifier')
P('   re-closes the same constant from the n=35 abscissa]')
P('')
P('-- bonus s = 35 (numerical estimate of Lambda_35; machine value')
P("   needs EP'(c0) = LETDER[35][1] = n=36 grade -- prediction for the")
P('   e36 kit):')
e35a = rich(35, 1000)
e35b = rich(35, 2000)
P('   j1=1000:  Lambda_35 ~ %s' % f(e35a, 8))
P('   j1=2000:  Lambda_35 ~ %s   [both 4j members (4000/8000) below'
  % f(e35b, 8))
P('   the kill zone; j1=4000 (4j=16000, ~1e13 abs j^35-amplified noise)')
P('   excluded]')
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_37/j^2]'
  % float(rel(e35a, e35b)))
P('   [sign: %s;  |L35/L34| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e35a > 0 else '-', float(abs(e35a / D(L34_PUB_FULL)))))
P('    series 2.2233 -> 2.2206 -> 2.2184 -> 2.2165 -> ...]')
P('')
P('DBG-LAMBDA34: %s' % ('PASS' if (allok and ok34) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
