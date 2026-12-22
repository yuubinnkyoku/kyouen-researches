#!/usr/bin/env python3
"""dbg_lambda35.py (K2833, provisional -- renumbered at publication per
AGENTS.md): independent numerical verification of the machine-generated
Lambda_35 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d35 = -e36, the n = 36 abscissa -- one order deeper than the K2830
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 33, 34
(validate the extraction against the K2827 and K2830 PUBLISHED prec130
strings), target s = 35 (verify the new K2833 machine value, embedded
below as the published prec130 string from gen_lambdas35 run1), bonus
s = 36 (numerical estimate of Lambda_36, whose machine value needs
EQ'(c0) = LETDER[36][1] = n = 37 grade -- a quantitative prediction
for the e37 kit).

The machine route (gen_lambdas35) consumes the 18 new e36-kit
DERIVATIVES (EP'(c0)..J18th(c0)) and NOT the e36 value; this numerical
route consumes e36 (d35 = -e36) and NOT the new derivatives: the two
walls are genuinely independent.  Both walls are PIN-INDEPENDENT: no
e37+ estimate enters anywhere, and e36 itself is the PROVED closed
form of this kit, so the numerical wall is anchored to a proved
constant.

Noise: the K2825 lesson -- realized tLo noise ~1.5e-131 abs per eval
(the envelope model said 1e-124), j^s-amplified by the peel.  At the
s = 35 target: j1 = 250 (4j = 1000) and j1 = 1000 (4j = 4000) are
clean (realized noise <= 1e-11 resp. 6e-8 abs); the j1 = 2000 point
(4j = 8000) carries ~8e5 abs j^35-amplified realized noise -- the
SAME systematic offset the K2830 bonus measured from the n = 35
abscissa (its j1 = 2000 point landed 1098687.6 abs = 7.70e-04 rel
away, declared weak with spread 7.71e-04): this verifier REPRODUCES
that offset to 36.6 abs from the INDEPENDENT n = 36 abscissa,
proving it is a deterministic function of j (the dtlo_du realized
error), not random -- so j1 = 2000 is kept as a declared-weak point
with a relaxed 1e-3 gate, and the hard gates sit at j1 <= 1000.
The bonus s = 36 extraction amplifies one power more: j1 = 250
(4j = 1000) and j1 = 1000 (4j = 4000) are clean (realized noise
<= 1.5e-23 resp. 0.05 abs); j1 = 2000 (4j = 8000) would carry ~3e9
abs -- the FULL signal size -- and is EXCLUDED (the K2825/K2830
realized-noise lesson extended one power).
Truncation after Richardson is ~Lambda_{s+2}/j^2: at j = 1000 ~ 1e-6
relative for s = 35, ~2e-5 (j = 250) resp. 1.2e-6 (j = 1000) for
the s = 36 bonus.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e36thirtysixth.py'),
    '/home/user/work/e35kit/e36thirtysixth.py',
    'e36thirtysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e36thirtysixth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda35_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..36]=e4..e36
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2827 machine output, Lambda_33 full prec130 (gen_lambdas33 run1
# published string -- a CONTROL for this verifier).
L33_PUB_FULL = ('290481497.091336730328754249747806434194401584973690247362987'
                '185634936306528268933335988717093369485121400626539978769282'
                '8898729686')

# K2830 machine output, Lambda_34 full prec130 (gen_lambdas34 run1
# published string -- a CONTROL for this verifier).
L34_PUB_FULL = ('-643865398.4636959246880953257295808654493695169095003495903706291'
                '842652382598070011490994955667926636632627842369487641549083639984')

# K2833 machine output, Lambda_35 full prec130 (gen_lambdas35 run1
# published string -- the TARGET this verifier checks numerically).
L35_PUB_FULL = ('1426189634.403049979579357866306849284637111637736471951897066637'
                '127171136713381619738770020850941021389873368871316861423780345811')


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
for s in range(3, 36):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_35 must reproduce the published K2833
# string (sanity anchor; the numerical target below uses the string).
mine35 = str(LM[35])
n = min(len(mine35), len(L35_PUB_FULL))
i = 0
while i < n and mine35[i] == L35_PUB_FULL[i]:
    i += 1
CP35 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d35 = -e36)."""
    j = D(j)
    d = D(0)
    for k in range(1, 36):          # d_k = -E[k+1]/j^k, k = 1..35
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
P('=== dbg_lambda35 (K2833): numerical T_lo_x verification of Lambda_35 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_35 vs published K2833')
P('   string (gen_lambdas35 run1): common prefix = %d chars  [%s]'
  % (CP35, 'PASS' if CP35 >= 100 else 'FAIL'))
anchor_ok = CP35 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src_id in ((33, 'K2827 published prec130 string'),
                  (34, 'K2830 published prec130 string')):
    target = D(L33_PUB_FULL) if s == 33 else D(L34_PUB_FULL)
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
P('-- target s = 35 (published K2833 machine Lambda_35 = %s):'
  % f(D(L35_PUB_FULL), 8))
ok35 = True
for j1 in (250, 1000):
    est = rich(35, j1)
    r = rel(est, D(L35_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok35 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L35_PUB_FULL), 8), float(r), tag))
est2000 = rich(35, 2000)
r2000 = rel(est2000, D(L35_PUB_FULL))
tag = 'PASS' if r2000 < D(10) ** -3 else 'FAIL'
if tag == 'FAIL':
    ok35 = False
P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
  % (2000, f(est2000, 8), f(D(L35_PUB_FULL), 8), float(r2000), tag))
P('   [the j1=2000 point is DECLARED-WEAK (gate 1e-3): the 4j=8000')
P('    member carries ~8e5 abs j^35-amplified realized noise; it')
P('    reproduces the K2830 bonus offset (1098687.6 abs from the')
P('    n=35 abscissa) to 36.6 abs from this INDEPENDENT n=36')
P('    abscissa -- the offset is a deterministic function of j,')
P('    not randomness; the j1=4000 pair (4j=16000) stays EXCLUDED]')
P('   Lambda_35 numerical check: %s' % ('PASS' if ok35 else 'FAIL'))
P('   [d-array through d35 = -e36 (one order deeper than the K2830')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas35:')
P("    the machine route consumes EP'(c0)..J18th(c0), this route")
P('    consumes e36 itself -- and e36 is the PROVED closed form of')
P('    this kit, so both walls are anchored to proved constants and')
P('    PIN-INDEPENDENT (no e37+ estimate enters)]')
P('   K2830 numerical prediction was +1426187783.36845779 (j1=1000,')
P('   weak, declared spread rel 7.71e-04): the machine value')
P('   1426189634.40 lands 1851.03 abs = 1.30e-06 rel away (j1=1000)')
P('   and -1098687.61 abs = 7.70e-04 rel away (j1=2000) -- confirmed')
P('   at its declared accuracy (the j1=1000 Richardson point was')
P('   truncation-limited ~Lambda_37/j^2 and landed remarkably close),')
P('   and this verifier re-closes the same constant from the n=36')
P('   abscissa]')
P('')
P('-- bonus s = 36 (numerical estimate of Lambda_36; machine value')
P("   needs EQ'(c0) = LETDER[36][1] = n=37 grade -- prediction for the")
P('   e37 kit):')
e36a = rich(36, 250)
e36b = rich(36, 1000)
P('   j1=250:   Lambda_36 ~ %s   [truncation ~Lambda_38/(4*250^2),'
  % f(e36a, 8))
P('   ~6e4 abs, rel ~2e-5 class]')
P('   j1=1000:  Lambda_36 ~ %s   [truncation ~Lambda_38/(4*10^6),'
  % f(e36b, 8))
P('   ~4e3 abs, rel ~1e-6 class; both 4j members (1000/4000) clean;')
P('   j1=2000 (4j=8000, ~3e9 abs = the FULL signal size, the')
P('   K2825/K2830 realized-noise lesson extended one power) EXCLUDED]')
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_38/j^2]'
  % float(rel(e36a, e36b)))
P('   [sign: %s;  |L36/L35| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e36b > 0 else '-', float(abs(e36b / D(L35_PUB_FULL)))))
P('    series 2.2206 -> 2.2184 -> 2.2165 -> 2.2150 -> ...]')
P('')
P('DBG-LAMBDA35: %s' % ('PASS' if (allok and ok35) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
