#!/usr/bin/env python3
"""dbg_lambda33.py (K2827): independent numerical verification of the
machine-generated Lambda_33 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d33 = -e34, the n = 34 abscissa -- one order deeper than the K2825
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 31, 32
(validate the extraction against the K2823 and K2825 PUBLISHED prec130
strings), target s = 33 (verify the new K2827 machine value, embedded
below as the published prec130 string from gen_lambdas33 run1), bonus
s = 34 (numerical estimate of Lambda_34, whose machine value needs
EO'(c0) = n = 35 grade -- a quantitative prediction for the e35 kit).

The machine route (gen_lambdas33) consumes the 17 new e34-kit
DERIVATIVES (EN'(c0)..Z17th(c0)) and NOT the e34 value; this numerical
route consumes e34 (d33 = -e34) and NOT the new derivatives: the two
walls are genuinely independent.  Both walls are PIN-INDEPENDENT: no
e35+ estimate enters anywhere (the K2828 pin revision does not touch
this verification), and e34 itself is the PROVED closed form of this
kit, so the numerical wall is anchored to a proved constant.

Noise: the K2825 lesson -- realized tLo noise ~1.5e-131 abs per eval
(the envelope model said 1e-124).  At the s = 33 target the j^33
amplification gives ~1e-15 abs at j = 1000 (4j member 4000), ~1e-9 at
j = 2000 (4j member 8000): both clean; the j1 = 4000 pair (4j member
16000, ~5e7 abs j^33-amplified noise, the declared-dead K2825 bonus
point) is EXCLUDED here -- the target gates sit at j1 <= 2000.  The
bonus s = 34 extraction amplifies one power more: j1 = 1000/2000
(4j members 4000/8000) stay ~1e-8..1e-2 abs -- clean; j1 = 4000
(4j = 16000) would carry ~1e9 abs and is excluded.
Truncation after Richardson is ~Lambda_{s+2}/j^2: at j = 2000 ~ 1e-7
relative for s = 33.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e34thirtyfourth.py'),
    '/home/user/work/e34kit/e34thirtyfourth.py',
    'e34thirtyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e34thirtyfourth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda33_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2823 machine output, Lambda_31 full prec130 (gen_lambdas31 run1
# published string -- a CONTROL for this verifier).
L31_PUB_FULL = ('58967976.299395977846372474129712036769716009002202404538269'
                '076111269147471294451481139218986705780395473799325368665536'
                '86905788926')

# K2825 machine output, Lambda_32 full prec130 (gen_lambdas32 run1
# published string -- a CONTROL for this verifier).
L32_PUB_FULL = ('-130943584.111471064072687313316025785596082686940713686560967'
                '407067124815339863358929855929077623495750450778755818463550'
                '0029514886')

# K2827 machine output, Lambda_33 full prec130 (gen_lambdas33 run1
# published string -- the TARGET this verifier checks numerically).
L33_PUB_FULL = ('290481497.091336730328754249747806434194401584973690247362987'
                '185634936306528268933335988717093369485121400626539978769282'
                '8898729686')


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
for s in range(3, 34):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_33 must reproduce the published K2827
# string (sanity anchor; the numerical target below uses the string).
mine33 = str(LM[33])
n = min(len(mine33), len(L33_PUB_FULL))
i = 0
while i < n and mine33[i] == L33_PUB_FULL[i]:
    i += 1
CP33 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d33 = -e34)."""
    j = D(j)
    d = D(0)
    for k in range(1, 34):          # d_k = -E[k+1]/j^k, k = 1..33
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
P('=== dbg_lambda33 (K2827): numerical T_lo_x verification of Lambda_33 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_33 vs published K2827')
P('   string (gen_lambdas33 run1): common prefix = %d chars  [%s]'
  % (CP33, 'PASS' if CP33 >= 100 else 'FAIL'))
anchor_ok = CP33 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src_id in ((31, 'K2823 published prec130 string'),
                  (32, 'K2825 published prec130 string')):
    target = D(L31_PUB_FULL) if s == 31 else D(L32_PUB_FULL)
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
P('-- target s = 33 (published K2827 machine Lambda_33 = %s):'
  % f(D(L33_PUB_FULL), 8))
ok33 = True
for j1 in (250, 1000, 2000):
    est = rich(33, j1)
    r = rel(est, D(L33_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok33 = False
    if j1 == 2000:
        note = '  [the 4j member j=8000 carries ~1e2-class realized noise:'
        note += ' clean; the j1=4000 pair (4j=16000, ~5e7 abs, the'
        note += ' declared-dead K2825 bonus point) is EXCLUDED]'
    else:
        note = ''
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]%s'
      % (j1, f(est, 8), f(D(L33_PUB_FULL), 8), float(r), tag, note))
P('   Lambda_33 numerical check: %s' % ('PASS' if ok33 else 'FAIL'))
P('   [d-array through d33 = -e34 (one order deeper than the K2825')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas33:')
P("    the machine route consumes EN'(c0)..Z17th(c0), this route")
P('    consumes e34 itself -- and e34 is the PROVED closed form of')
P('    this kit, so both walls are anchored to proved constants and')
P('    PIN-INDEPENDENT (no e35+ estimate enters: the K2828 pin')
P('    revision does not touch this verification)]')
P('   K2825 numerical prediction was +290481117.94780731 (j1=1000,')
P('   weak, declared spread rel 2.03e-1): the machine value')
P('   +290481497.09 lands 379.14 abs = 1.31e-6 rel away -- confirmed')
P('   at its declared accuracy (the j1=1000 Richardson point is')
P('   truncation-limited ~Lambda_35/j^2, rel ~1e-6 class), and this')
P('   verifier re-closes the same constant from the n=34 abscissa]')
P('')
P('-- bonus s = 34 (numerical estimate of Lambda_34; machine value')
P("   needs EO'(c0) = LETDER[34][1] = n=35 grade -- prediction for the")
P('   e35 kit):')
e34a = rich(34, 1000)
e34b = rich(34, 2000)
P('   j1=1000:  Lambda_34 ~ %s' % f(e34a, 8))
P('   j1=2000:  Lambda_34 ~ %s   [both 4j members (4000/8000) below'
  % f(e34b, 8))
P('   the kill zone; j1=4000 (4j=16000, ~1e9 abs j^34-amplified noise)')
P('   excluded]')
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_36/j^2]'
  % float(rel(e34a, e34b)))
P('   [sign: %s;  |L34/L33| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e34a > 0 else '-', float(abs(e34a / D(L33_PUB_FULL)))))
P('    series 2.2266 -> 2.2233 -> 2.2206 -> 2.2184 -> ...]')
P('')
P('DBG-LAMBDA33: %s' % ('PASS' if (allok and ok33) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
