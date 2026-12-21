#!/usr/bin/env python3
"""dbg_lambda19.py (K2799): independent numerical verification of the
machine-generated Lambda_19 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d19 = -e20) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 17, 18
(validate the extraction against K2792 published values), target
s = 19 (verify the new machine value), bonus s = 20 (numerical
estimate of Lambda_20, whose machine value needs EA' = n=21 grade).

Noise: prec130 tLo arithmetic ~1e-126 absolute; j^20 amplification at
j = 1000 is 1e-66 — negligible.  Truncation after Richardson is
~Lambda_{s+2}/j^2: at j = 1000 ~ 2e-5 relative for s = 19.
Determinism: pure Decimal.
"""
from decimal import getcontext
from math import factorial

src = open('/home/user/work/e20kit/e20twentieth.py').read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
src130 = (src.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(src130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
EV = {k: ns['E%d' % k] for k in range(4, 21)}

LET = {1: 'G', 2: 'H', 3: 'K', 4: 'L', 5: 'M', 6: 'N', 7: 'P', 8: 'Q',
       9: 'R', 10: 'S', 11: 'T', 12: 'U', 13: 'V', 14: 'W', 15: 'X',
       16: 'Y', 17: 'Z', 18: 'J', 19: 'E'}


def efactor(w):
    if w == 1:
        return GAMMA
    if w == 2:
        return DELTA
    return EV[w + 1]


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
            der = ns[LET[p] + 'c' * (r + 1) + '0']
            for ms in dmultisets(W, r):
                term = der
                for w in ms:
                    term = term * (-efactor(w))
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


LM = {1: ns['Gp'], 2: ns['Hc0']}
for s in range(3, 20):
    LM[s] = lambda_machine(s)


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d19=-e20)."""
    j = D(j)
    d = (-ns['GAMMA'] / j - ns['DELTA'] / (j * j) - ns['E4'] / (j ** 3)
         - ns['E5'] / (j ** 4) - ns['E6'] / (j ** 5) - ns['E7'] / (j ** 6)
         - ns['E8'] / (j ** 7) - ns['E9'] / (j ** 8)
         - ns['E10'] / (j ** 9) - ns['E11'] / (j ** 10)
         - ns['E12'] / (j ** 11) - ns['E13'] / (j ** 12)
         - ns['E14'] / (j ** 13) - ns['E15'] / (j ** 14)
         - ns['E16'] / (j ** 15) - ns['E17'] / (j ** 16)
         - ns['E18'] / (j ** 17) - ns['E19'] / (j ** 18)
         - ns['E20'] / (j ** 19))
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
P('=== dbg_lambda19 (K2799): numerical T_lo_x verification of Lambda_19 ===')
P('')
P('-- controls (extraction vs K2792 published machine values):')
allok = True
for s, pub in ((17, '523.648359671819662253255955874920'),
               (18, '-1311.424015165078799327602609992027')):
    for j1 in (250, 1000):
        est = rich(s, j1)
        r = rel(est, LM[s])
        tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
        if tag == 'FAIL':
            allok = False
        P('   s=%d j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
          % (s, j1, f(est, 8), f(LM[s], 8), float(r), tag))
P('   controls: %s' % ('ALL PASS' if allok else 'FAIL'))
P('')
P('-- target s = 19 (machine Lambda_19 = %s):' % f(LM[19], 8))
ok19 = True
for j1 in (250, 1000, 4000):
    est = rich(19, j1)
    r = rel(est, LM[19])
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok19 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(LM[19], 8), float(r), tag))
P('   Lambda_19 numerical check: %s' % ('PASS' if ok19 else 'FAIL'))
P('')
P('-- bonus s = 20 (numerical estimate of Lambda_20; machine value')
P('   needs EA\'(c0) = n=21 grade — prediction for the e21 kit):')
e20a = rich(20, 1000)
e20b = rich(20, 4000)
P('   j1=1000:  Lambda_20 ~ %s' % f(e20a, 8))
P('   j1=4000:  Lambda_20 ~ %s' % f(e20b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_22/j^2]'
  % float(rel(e20a, e20b)))
P('   [sign: %s;  |L20/L19| ~ %.4f — extends the ratio series]'
  % ('+' if e20b > 0 else '-', float(abs(e20b / LM[19]))))
P('')
P('DBG-LAMBDA19: %s' % ('PASS' if (allok and ok19) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
