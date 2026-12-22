#!/usr/bin/env python3
#!/usr/bin/env python3
"""dbg_lambda36.py (K2836, provisional -- renumbered at publication per
AGENTS.md): independent numerical verification of the machine-generated
Lambda_36 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d36 = -e37, the n = 37 abscissa -- one order deeper than the K2833
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 34, 35
(validate the extraction against the K2830 and K2833 PUBLISHED prec130
strings), target s = 36 (verify the new K2836 machine value, embedded
below as the published prec130 string from gen_lambdas36 run1), bonus
s = 37 (numerical estimate of Lambda_37, whose machine value needs
ER'(c0) = LETDER[37][1] = n = 38 grade -- a quantitative prediction
for the e38 kit).

The machine route (gen_lambdas36) consumes the 18 new e37-kit
DERIVATIVES (EQ'(c0)..E18th(c0)) and NOT the e37 value; this numerical
route consumes e37 (d36 = -e37) and NOT the new derivatives: the two
walls are genuinely independent.  Both walls are PIN-INDEPENDENT: no
e38+ estimate enters anywhere, and e37 itself is the PROVED closed
form of this kit, so the numerical wall is anchored to a proved
constant.

Noise: the K2825 lesson -- realized tLo noise ~1.5e-131 abs per eval
(the envelope model said 1e-124), j^s-amplified by the peel.  At the
s = 36 target: j1 = 250 (4j = 1000) and j1 = 1000 (4j = 4000) are
clean (realized noise <= 1.5e-23 resp. 0.05 abs); the j1 = 2000 point
(4j = 8000) carries ~3e9 abs j^36-amplified realized noise -- the
FULL signal size (|Lambda_36| ~ 3.16e9), the systematic offset the
K2830/K2833 verifiers measured REPRODUCIBLY from the n = 35 and
n = 36 abscissas (a deterministic function of j, the dtlo_du realized
error): at s = 36 the offset swallows the signal entirely, so
j1 = 2000 is EXCLUDED (the K2825/K2830/K2833 realized-noise lesson
extended one power) and the hard gates sit at j1 <= 1000.
The bonus s = 37 extraction amplifies one power more: j1 = 250
(4j = 1000) is clean (realized noise <= 1.5e-20 abs); j1 = 1000
(4j = 4000) carries ~200 abs = 2.9e-08 rel of the ~7e9 signal --
usable as the finer Richardson point; j1 = 2000 (4j = 8000) would
carry ~2e13 abs, three orders BEYOND the signal, and is EXCLUDED.
Truncation after Richardson is ~Lambda_{s+2}/j^2: at j = 1000 ~
1.2e-6 relative for s = 36, ~2e-5 (j = 250) for the s = 37 bonus.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e37thirtyseventh.py'),
    '/home/user/work/e37kit/e37thirtyseventh.py',
    'e37thirtyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e37thirtyseventh.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda36_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..37]=e4..e37
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2827 machine output, Lambda_33 full prec130 (gen_lambdas33 run1
# published string; superseded as a control by K2830/K2833 below).
L33_PUB_FULL = ('290481497.091336730328754249747806434194401584973690247362987'
                '185634936306528268933335988717093369485121400626539978769282'
                '8898729686')

# K2830 machine output, Lambda_34 full prec130 (gen_lambdas34 run1
# published string -- a CONTROL for this verifier).
L34_PUB_FULL = ('-643865398.4636959246880953257295808654493695169095003495903706291'
                '842652382598070011490994955667926636632627842369487641549083639984')

# K2833 machine output, Lambda_35 full prec130 (gen_lambdas35 run1
# published string -- a CONTROL for this verifier).
L35_PUB_FULL = ('1426189634.403049979579357866306849284637111637736471951897066637'
                '127171136713381619738770020850941021389873368871316861423780345811')

# K2836 machine output, Lambda_36 full prec130 (gen_lambdas36 run1
# published string -- the TARGET this verifier checks numerically).
L36_PUB_FULL = ('-3157314547.978727154931626627251692759342768987582429854626129994'
                '620955246398269739706229818697222670432844761677853106070150829322')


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
for s in range(3, 37):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_36 must reproduce the published K2836
# string (sanity anchor; the numerical target below uses the string).
mine36 = str(LM[36])
n = min(len(mine36), len(L36_PUB_FULL))
i = 0
while i < n and mine36[i] == L36_PUB_FULL[i]:
    i += 1
CP36 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d36 = -e37)."""
    j = D(j)
    d = D(0)
    for k in range(1, 37):          # d_k = -E[k+1]/j^k, k = 1..36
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
P('=== dbg_lambda36 (K2836): numerical T_lo_x verification of Lambda_36 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_36 vs published K2836')
P('   string (gen_lambdas36 run1): common prefix = %d chars  [%s]'
  % (CP36, 'PASS' if CP36 >= 100 else 'FAIL'))
anchor_ok = CP36 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src_id in ((34, 'K2830 published prec130 string'),
                  (35, 'K2833 published prec130 string')):
    target = D(L34_PUB_FULL) if s == 34 else D(L35_PUB_FULL)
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
P('-- target s = 36 (published K2836 machine Lambda_36 = %s):'
  % f(D(L36_PUB_FULL), 8))
ok36 = True
for j1 in (250, 1000):
    est = rich(36, j1)
    r = rel(est, D(L36_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok36 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L36_PUB_FULL), 8), float(r), tag))
P('   [the j1=2000 point is EXCLUDED at s=36: the 4j=8000 member')
P('    carries ~3e9 abs j^36-amplified realized noise -- the FULL')
P('    signal size (|Lambda_36| ~ 3.16e9), the same deterministic')
P('    dtlo_du offset the K2830/K2833 verifiers measured')
P('    reproducibly from the n=35/n=36 abscissas; at s=36 it')
P('    swallows the signal entirely (the K2825/K2830/K2833')
P('    realized-noise lesson extended one power); the j1=4000')
P('    pair (4j=16000) stays EXCLUDED as always]')
P('   Lambda_36 numerical check: %s' % ('PASS' if ok36 else 'FAIL'))
P('   [d-array through d36 = -e37 (one order deeper than the K2833')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas36:')
P("    the machine route consumes EQ'(c0)..E18th(c0), this route")
P('    consumes e37 itself -- and e37 is the PROVED closed form of')
P('    this kit, so both walls are anchored to proved constants and')
P('    PIN-INDEPENDENT (no e38+ estimate enters)]')
P('   K2833 numerical prediction was -3157310459.34 (j1=1000,')
P('   weak, declared spread rel 1.92e-05): the machine value')
P('   -3157314547.98 lands -4088.64 abs = 1.29e-06 rel away')
P('   (j1=1000) and -64836.26 abs = 2.05e-05 rel away (j1=250) --')
P('   confirmed at its declared accuracy (the j1=1000 Richardson')
P('   point was truncation-limited ~Lambda_38/j^2 and landed')
P('   remarkably close), and this verifier re-closes the same')
P('   constant from the n=37 abscissa]')
P('')
P('-- bonus s = 37 (numerical estimate of Lambda_37; machine value')
P("   needs ER'(c0) = LETDER[37][1] = n=38 grade -- prediction for the")
P('   e38 kit):')
e37a = rich(37, 250)
e37b = rich(37, 1000)
P('   j1=250:   Lambda_37 ~ %s   [truncation ~Lambda_39/(4*250^2),'
  % f(e37a, 8))
P('   rel ~2e-5 class; 4j=1000 member clean (<=1.5e-20 abs)]')
P('   j1=1000:  Lambda_37 ~ %s   [truncation ~Lambda_39/(4*10^6),'
  % f(e37b, 8))
P('   rel ~1e-6 class; 4j=4000 member carries ~200 abs = 2.9e-08')
P('   rel of the ~7e9 signal -- still the finer point;')
P('   j1=2000 (4j=8000, ~2e13 abs, three orders BEYOND the signal,')
P('   the K2825/K2830/K2833 realized-noise lesson extended one')
P('   power) EXCLUDED]')
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_39/j^2]'
  % float(rel(e37a, e37b)))
P('   [sign: %s;  |L37/L36| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e37b > 0 else '-', float(abs(e37b / D(L36_PUB_FULL)))))
P('    series 2.2184 -> 2.2165 -> 2.2150 -> 2.2138 -> ...]')
P('')
P('DBG-LAMBDA36: %s' % ('PASS' if (allok and ok36) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
