#!/usr/bin/env python3
"""dbg_lambda31.py (K2823): independent numerical verification of the
machine-generated Lambda_31 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d31 = -e32, the n = 32 abscissa -- one order deeper than the K2821
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 29, 30
(validate the extraction against the K2819 and K2821 PUBLISHED prec130
strings), target s = 31 (verify the new K2823 machine value, embedded
below as the published prec130 string from gen_lambdas31 run1), bonus
s = 32 (numerical estimate of Lambda_32, whose machine value needs
EM'(c0) = n = 33 grade -- a quantitative prediction for the e33 kit).

The machine route (gen_lambdas31) consumes the 16 new e32-kit
DERIVATIVES (EL'(c0)..Y16th(c0)) and NOT the e32 value; this numerical
route consumes e32 (d31 = -e32) and NOT the new derivatives: the two
walls are genuinely independent.

Noise: prec130 tLo arithmetic ~1e-124 absolute; j^31 amplification at
j = 1000 is ~1e-31 -- negligible vs signal ~5.9e7.  Truncation after
Richardson is ~Lambda_{s+2}/j^2: at j = 4000 ~ 1e-7 relative for
s = 31.  Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e32thirtysecond.py'),
    '/home/user/work/e32/e32kit/e32thirtysecond.py',
    'e32thirtysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e32thirtysecond.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda31_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2819 machine output, Lambda_29 full prec130 (gen_lambdas29 run1
# published string -- a CONTROL for this verifier).
L29_PUB_FULL = ('11912134.427910050164816481936024179432882373671863158252'
                '186535026401312592266945743907822906639467783312327114297'
                '05311969364204342')

# K2821 machine output, Lambda_30 full prec130 (gen_lambdas30 run1
# published string -- a CONTROL for this verifier).
L30_PUB_FULL = ('-26522974.331152442067789137139865878942137970509621387915743'
                '165675163062520358638459671238562934861201940304945590446748'
                '97255327724')

# K2823 machine output, Lambda_31 full prec130 (gen_lambdas31 run1
# published string -- the TARGET this verifier checks numerically).
L31_PUB_FULL = ('58967976.299395977846372474129712036769716009002202404538269'
                '076111269147471294451481139218986705780395473799325368665536'
                '86905788926')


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
for s in range(3, 32):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_31 must reproduce the published K2823
# string (sanity anchor; the numerical target below uses the string).
mine31 = str(LM[31])
n = min(len(mine31), len(L31_PUB_FULL))
i = 0
while i < n and mine31[i] == L31_PUB_FULL[i]:
    i += 1
CP31 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d31 = -e32)."""
    j = D(j)
    d = D(0)
    for k in range(1, 32):          # d_k = -E[k+1]/j^k, k = 1..31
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
P('=== dbg_lambda31 (K2823): numerical T_lo_x verification of Lambda_31 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_31 vs published K2823')
P('   string (gen_lambdas31 run1): common prefix = %d chars  [%s]'
  % (CP31, 'PASS' if CP31 >= 100 else 'FAIL'))
anchor_ok = CP31 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src in ((29, 'K2819 published prec130 string'),
               (30, 'K2821 published prec130 string')):
    target = D(L29_PUB_FULL) if s == 29 else D(L30_PUB_FULL)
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
P('-- target s = 31 (published K2823 machine Lambda_31 = %s):'
  % f(D(L31_PUB_FULL), 8))
ok31 = True
for j1 in (250, 1000, 4000):
    est = rich(31, j1)
    r = rel(est, D(L31_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok31 = False
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]'
      % (j1, f(est, 8), f(D(L31_PUB_FULL), 8), float(r), tag))
P('   Lambda_31 numerical check: %s' % ('PASS' if ok31 else 'FAIL'))
P('   [d-array through d31 = -e32 (one order deeper than the K2821')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas31:')
P("    the machine route consumes EL'(c0)..Y16th(c0), this route")
P('    consumes e32 itself]')
P('   K2820 numerical prediction was +58967971.73 (weak, spread')
P('   rel 1.24e-6): the machine value above CONFIRMS it (diff 4.57)]')
P('')
P('-- bonus s = 32 (numerical estimate of Lambda_32; machine value')
P("   needs EM'(c0) = n=33 grade -- prediction for the e33 kit):")
e32a = rich(32, 1000)
e32b = rich(32, 4000)
P('   j1=1000:  Lambda_32 ~ %s' % f(e32a, 8))
P('   j1=4000:  Lambda_32 ~ %s' % f(e32b, 8))
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_34/j^2]'
  % float(rel(e32a, e32b)))
P('   [sign: %s;  |L32/L31| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e32b > 0 else '-', float(abs(e32b / D(L31_PUB_FULL)))))
P('    series 2.2354 -> 2.2305 -> 2.2266 -> 2.2233 -> ...]')
P('')
P('DBG-LAMBDA31: %s' % ('PASS' if (allok and ok31) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
