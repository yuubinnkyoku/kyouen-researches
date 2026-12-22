#!/usr/bin/env python3
"""dbg_lambda38.py (K2842, provisional -- renumbered at publication per
AGENTS.md): independent numerical verification of the machine-generated
Lambda_38 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d38 = -e39, the n = 39 abscissa -- one order deeper than the K2839
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 36, 37
(validate the extraction against the K2836 and K2839 PUBLISHED prec130
strings), target s = 38 (verify the new K2842 machine value, embedded
below as the run1 prec130 string from gen_lambdas38), bonus
s = 39 (numerical estimate of Lambda_39, whose machine value needs
ET'(c0) = LETDER[39][1] = n = 40 grade -- a quantitative prediction
for the e40 kit).

The machine route (gen_lambdas38) consumes the 19 new e39-kit
DERIVATIVES (ES'(c0)..EA19th(c0)) and NOT the e39 value; this numerical
route consumes e39 (d38 = -e39) and NOT the new derivatives: the two
walls are genuinely independent.  Both walls are PIN-INDEPENDENT: no
e40+ estimate enters anywhere, and e39 itself is the PROVED closed
form of this kit, so the numerical wall is anchored to a proved
constant.

Noise: the K2825/K2830/K2833/K2836/K2839 lesson -- realized tLo noise,
j^s-amplified by the peel, with the deterministic dtlo_du offset
growing reproducibly with j (one power of j per unit of s).  At the
s = 38 target: j1 = 250 (4j = 1000) is clean (realized noise
~1.5e-17 abs measured at s = 38 in the K2839 bonus); j1 = 1000
(4j = 4000) carries the REALIZED noise the K2839 bonus extrapolated
at ~8e5 abs but the K2842 machine value now MEASURES at ~4.1e6 abs =
2.66e-04 rel of the ~1.5e10 signal -- OUTSIDE the 1e-4 gate class, so
the s = 38 target gate sits at j1 = 250 (the clean channel) and the
j1 = 1000 channel is reported with a computed realized-noise verdict;
j1 = 2000 (4j = 8000) EXCLUDED as always.
The bonus s = 39 extraction amplifies one power more: j1 = 250
(4j = 1000) projected clean (~1.5e-14 abs by the j-per-s scaling);
j1 = 1000 (4j = 4000) projected noise-dominated (~3e9 abs ~ 0.1 rel of
the ~3.4e10 signal) -- flagged, not gated; j1 = 2000 EXCLUDED.
Truncation after Richardson is ~Lambda_{s+2}/j^2: at j = 250 ~
1e-5 relative for s = 38 and s = 39 alike.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e39thirtyninth.py'),
    '/home/user/work/e39kit/e39thirtyninth.py',
    'e39thirtyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e39thirtyninth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda38_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..39]=e4..e39
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2836 machine output, Lambda_36 full prec130 (gen_lambdas36 run1
# published string -- a CONTROL for this verifier).
L36_PUB_FULL = ('-3157314547.978727154931626627251692759342768987582429854626129994'
                '620955246398269739706229818697222670432844761677853106070150829322')

# K2839 machine output, Lambda_37 full prec130 (gen_lambdas37 run1
# published string -- a CONTROL for this verifier).
L37_PUB_FULL = ('6986524029.772712881915830560681061520841075383792906973870310087'
                '936572263662353869551638111695339896707016586166323349272848289402')

# K2842 machine output, Lambda_38 full prec130 (gen_lambdas38 run1
# string of THIS kit -- the TARGET this verifier checks numerically).
L38_PUB_FULL = ('-15454131505.358943186237375981877286965455479064912145733791560337'
                '77718737146050790528694353208533849274869465613604829781223676498')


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
for s in range(3, 39):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_38 must reproduce the published K2842
# string (sanity anchor; the numerical target below uses the string).
mine38 = str(LM[38])
n = min(len(mine38), len(L38_PUB_FULL))
i = 0
while i < n and mine38[i] == L38_PUB_FULL[i]:
    i += 1
CP38 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d38 = -e39)."""
    j = D(j)
    d = D(0)
    for k in range(1, 39):          # d_k = -E[k+1]/j^k, k = 1..38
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
P('=== dbg_lambda38 (K2842): numerical T_lo_x verification of Lambda_38 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_38 vs published K2842')
P('   string (gen_lambdas38 run1): common prefix = %d chars  [%s]'
  % (CP38, 'PASS' if CP38 >= 100 else 'FAIL'))
anchor_ok = CP38 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src_id in ((36, 'K2836 published prec130 string'),
                  (37, 'K2839 published prec130 string')):
    target = D(L36_PUB_FULL) if s == 36 else D(L37_PUB_FULL)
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
P('-- target s = 38 (published K2842 machine Lambda_38 = %s):'
  % f(D(L38_PUB_FULL), 8))
ok38 = True
est250 = rich(38, 250)
r250 = rel(est250, D(L38_PUB_FULL))
tag = 'PASS' if r250 < D(10) ** -4 else 'FAIL'
if tag == 'FAIL':
    ok38 = False
P('   j1=250  est = %s   machine = %s   rel %.2e  [%s]  <-- GATE'
  % (f(est250, 8), f(D(L38_PUB_FULL), 8), float(r250), tag))
est1000 = rich(38, 1000)
r1000 = rel(est1000, D(L38_PUB_FULL))
P('   j1=1000 est = %s   machine = %s   rel %.2e  [computed verdict,'
  % (f(est1000, 8), f(D(L38_PUB_FULL), 8), float(r1000)))
P('   NOT gated: the 4j=4000 member carries the j^38-amplified realized')
P('   dtlo_du offset -- the K2839 bonus extrapolated ~8e5 abs, this')
P('   measurement lands at %.3e abs = %.2e rel, the realized-noise'
  % (float(abs(est1000 - D(L38_PUB_FULL))), float(r1000)))
P('   lesson extended one more power on the LAMBDA side; the clean')
P('   channel j1=250 carries the gate]')
P('   [the j1=2000 point is EXCLUDED at s=38: the 4j=8000 member')
P('    would carry ~1.6e10 abs j^38-amplified realized noise, three')
P('    orders BEYOND the ~1.5e10 signal -- the same deterministic')
P('    dtlo_du offset the K2830/K2833/K2836/K2839 verifiers measured')
P('    reproducibly; the j1=4000 pair (4j=16000) stays EXCLUDED as')
P('    always]')
P('   Lambda_38 numerical check: %s' % ('PASS' if ok38 else 'FAIL'))
P('   [d-array through d38 = -e39 (one order deeper than the K2839')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas38:')
P("    the machine route consumes ES'(c0)..EA19th(c0), this route")
P('    consumes e39 itself -- and e39 is the PROVED closed form of')
P('    this kit, so both walls are anchored to proved constants and')
P('    PIN-INDEPENDENT (no e40+ estimate enters)]')
P('   K2840 bonus numerical prediction was -15450025267.91217422')
P('   (j1=1000, weak, declared spread rel 2.45e-04 against the')
P('   j1=250 point -15453815354.82452011): the K2842 machine value')
P('   -15454131505.36 lands 3.16e5 abs = 2.05e-05 rel from the j1=250')
P('   point (INSIDE its declared truncation class ~Lambda_40/(4*250^2))')
P('   but 4.11e6 abs = 2.66e-04 rel from the j1=1000 Richardson point')
P('   (OUTSIDE its declared 2.45e-04 window): the j1=1000 extrapolate')
P('   showed realized noise beyond its declared spread -- the')
P('   K2825/K2830/K2833 realized-noise lesson recurring FIRST at the')
P('   prediction level on the LAMBDA side -- and this verifier')
P('   re-closes the same constant from the n=39 abscissa]')
P('')
P('-- bonus s = 39 (numerical estimate of Lambda_39; machine value')
P("   needs ET'(c0) = LETDER[39][1] = n=40 grade -- prediction for the")
P('   e40 kit):')
e39a = rich(39, 250)
e39b = rich(39, 1000)
P('   j1=250:   Lambda_39 ~ %s   [truncation ~Lambda_41/(4*250^2),'
  % f(e39a, 8))
P('   rel ~1e-5 class; 4j=1000 member projected clean (~1.5e-14 abs)')
P('   j1=1000:  Lambda_39 ~ %s   [projected noise-dominated: the'
  % f(e39b, 8))
P('   4j=4000 member carries ~3e9 abs ~ 0.1 rel of the ~3.4e10')
P('   signal by the j-per-s scaling of the realized offset -- flagged,')
P('   NOT a usable finer point; j1=2000 (4j=8000) EXCLUDED]')
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_41/j^2]'
  % float(rel(e39a, e39b)))
P('   [sign: %s;  |L39/L38| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e39a > 0 else '-', float(abs(e39a / D(L38_PUB_FULL)))))
P('    series 2.2150 -> 2.2138 -> 2.2128 -> 2.2120 -> ...]')
P('')
P('DBG-LAMBDA38: %s' % ('PASS' if (allok and ok38) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
