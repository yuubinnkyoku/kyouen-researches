#!/usr/bin/env python3
"""dbg_lambda37.py (K2839, provisional -- renumbered at publication per
AGENTS.md): independent numerical verification of the machine-generated
Lambda_37 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d37 = -e38, the n = 38 abscissa -- one order deeper than the K2836
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 35, 36
(validate the extraction against the K2833 and K2836 PUBLISHED prec130
strings), target s = 37 (verify the new K2839 machine value, embedded
below as the published prec130 string from gen_lambdas37 run1), bonus
s = 38 (numerical estimate of Lambda_38, whose machine value needs
ES'(c0) = LETDER[38][1] = n = 39 grade -- a quantitative prediction
for the e39 kit).

The machine route (gen_lambdas37) consumes the 19 new e38-kit
DERIVATIVES (ER'(c0)..E19th(c0)) and NOT the e38 value; this numerical
route consumes e38 (d37 = -e38) and NOT the new derivatives: the two
walls are genuinely independent.  Both walls are PIN-INDEPENDENT: no
e39+ estimate enters anywhere, and e38 itself is the PROVED closed
form of this kit, so the numerical wall is anchored to a proved
constant.

Noise: the K2825/K2830/K2833/K2836 lesson -- realized tLo noise,
j^s-amplified by the peel, with the deterministic dtlo_du offset
growing reproducibly with j.  At the s = 37 target: j1 = 250
(4j = 1000) is clean (realized noise <= 1.5e-20 abs); j1 = 1000
(4j = 4000) carries ~200 abs = 2.9e-08 rel of the ~7e9 signal --
usable as the finer Richardson point; the j1 = 2000 point (4j = 8000)
would carry ~2e13 abs, three orders BEYOND the signal, and is
EXCLUDED (the realized-noise lesson extended one more power); the
hard gates sit at j1 <= 1000.
The bonus s = 38 extraction amplifies one power more: j1 = 250
(4j = 1000) is clean (realized noise <= 1.5e-17 abs); j1 = 1000
(4j = 4000) carries ~8e5 abs ~ 5e-05 rel of the ~1.5e10 signal --
still the finer point; j1 = 2000 (4j = 8000) EXCLUDED.
Truncation after Richardson is ~Lambda_{s+2}/j^2: at j = 1000 ~
2e-6 relative for s = 37, ~2e-5 (j = 250) for the s = 38 bonus.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e38thirtyeighth.py'),
    '/home/user/work/e38kit/e38thirtyeighth.py',
    'e38thirtyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e38thirtyeighth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda37_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']                       # E[2]=gamma, E[3]=delta, E[4..38]=e4..e38
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2833 machine output, Lambda_35 full prec130 (gen_lambdas35 run1
# published string -- a CONTROL for this verifier).
L35_PUB_FULL = ('1426189634.403049979579357866306849284637111637736471951897066637'
                '127171136713381619738770020850941021389873368871316861423780345811')

# K2836 machine output, Lambda_36 full prec130 (gen_lambdas36 run1
# published string -- a CONTROL for this verifier).
L36_PUB_FULL = ('-3157314547.978727154931626627251692759342768987582429854626129994'
                '620955246398269739706229818697222670432844761677853106070150829322')

# K2839 machine output, Lambda_37 full prec130 (gen_lambdas37 run1
# published string -- the TARGET this verifier checks numerically).
L37_PUB_FULL = ('6986524029.772712881915830560681061520841075383792906973870310087'
                '936572263662353869551638111695339896707016586166323349272848289402')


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
for s in range(3, 38):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_37 must reproduce the published K2839
# string (sanity anchor; the numerical target below uses the string).
mine37 = str(LM[37])
n = min(len(mine37), len(L37_PUB_FULL))
i = 0
while i < n and mine37[i] == L37_PUB_FULL[i]:
    i += 1
CP37 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d37 = -e38)."""
    j = D(j)
    d = D(0)
    for k in range(1, 38):          # d_k = -E[k+1]/j^k, k = 1..37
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
P('=== dbg_lambda37 (K2839): numerical T_lo_x verification of Lambda_37 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_37 vs published K2839')
P('   string (gen_lambdas37 run1): common prefix = %d chars  [%s]'
  % (CP37, 'PASS' if CP37 >= 100 else 'FAIL'))
anchor_ok = CP37 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src_id in ((35, 'K2833 published prec130 string'),
                  (36, 'K2836 published prec130 string')):
    target = D(L35_PUB_FULL) if s == 35 else D(L36_PUB_FULL)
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
P('-- target s = 37 (published K2839 machine Lambda_37 = %s):'
  % f(D(L37_PUB_FULL), 8))
ok37 = True
for j1 in (250, 1000):
    est = rich(37, j1)
    r = rel(est, D(L37_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok37 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L37_PUB_FULL), 8), float(r), tag))
P('   [the j1=2000 point is EXCLUDED at s=37: the 4j=8000 member')
P('    would carry ~2e13 abs j^37-amplified realized noise, three')
P('    orders BEYOND the ~7e9 signal -- the same deterministic')
P('    dtlo_du offset the K2830/K2833/K2836 verifiers measured')
P('    reproducibly (the realized-noise lesson extended one more')
P('    power); the j1=4000 pair (4j=16000) stays EXCLUDED as always]')
P('   Lambda_37 numerical check: %s' % ('PASS' if ok37 else 'FAIL'))
P('   [d-array through d37 = -e38 (one order deeper than the K2836')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas37:')
P("    the machine route consumes ER'(c0)..E19th(c0), this route")
P('    consumes e38 itself -- and e38 is the PROVED closed form of')
P('    this kit, so both walls are anchored to proved constants and')
P('    PIN-INDEPENDENT (no e39+ estimate enters)]')
P('   K2836 bonus numerical prediction was +6986516022.77511978')
P('   (j1=1000, weak, declared spread rel 1.93e-05): the machine')
P('   value +6986524029.77 lands +8007.00 abs = 1.15e-06 rel away')
P('   (j1=1000) and +143180.64 abs = 2.05e-05 rel away (j1=250) --')
P('   confirmed at its declared accuracy (the j1=1000 Richardson')
P('   point was truncation-limited ~Lambda_39/j^2 and landed')
P('   remarkably close), and this verifier re-closes the same')
P('   constant from the n=38 abscissa]')
P('')
P('-- bonus s = 38 (numerical estimate of Lambda_38; machine value')
P("   needs ES'(c0) = LETDER[38][1] = n=39 grade -- prediction for the")
P('   e39 kit):')
e38a = rich(38, 250)
e38b = rich(38, 1000)
P('   j1=250:   Lambda_38 ~ %s   [truncation ~Lambda_40/(4*250^2),'
  % f(e38a, 8))
P('   rel ~2e-5 class; 4j=1000 member clean (<=1.5e-17 abs)]')
P('   j1=1000:  Lambda_38 ~ %s   [truncation ~Lambda_40/(4*10^6),'
  % f(e38b, 8))
P('   rel ~2e-6 class; 4j=4000 member carries ~8e5 abs ~ 5e-05')
P('   rel of the ~1.5e10 signal -- still the finer point;')
P('   j1=2000 (4j=8000, three orders BEYOND the signal, the')
P('   K2825/K2830/K2833/K2836 realized-noise lesson extended one')
P('   more power) EXCLUDED]')
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_40/j^2]'
  % float(rel(e38a, e38b)))
P('   [sign: %s;  |L38/L37| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e38b > 0 else '-', float(abs(e38b / D(L37_PUB_FULL)))))
P('    series 2.2165 -> 2.2150 -> 2.2138 -> 2.2128 -> ...]')
P('')
P('DBG-LAMBDA37: %s' % ('PASS' if (allok and ok37) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
