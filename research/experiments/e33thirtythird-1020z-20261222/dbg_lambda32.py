#!/usr/bin/env python3
"""dbg_lambda32.py (K2825): independent numerical verification of the
machine-generated Lambda_32 via the T_lo_x route.

T_lo_x(j, x*(j)) = sum_{s>=1} Lambda_s j^-s (definition of the letter
coefficients; Lambda_1 = G', Lambda_2 = H').  Evaluating T_lo_x
numerically at the full crossing abscissa x*(j) (d-array through
d32 = -e33, the n = 33 abscissa -- one order deeper than the K2823
verifier) and peeling the known Lambda_1..Lambda_{s-1} isolates

  A_s(j) = j^s (T_lo_x - sum_{k<s} Lambda_k j^-k) = Lambda_s + c1/j + ...

Richardson (j, 4j) removes the 1/j tail.  Controls at s = 30, 31
(validate the extraction against the K2821 and K2823 PUBLISHED prec130
strings), target s = 32 (verify the new K2825 machine value, embedded
below as the published prec130 string from gen_lambdas32 run1), bonus
s = 33 (numerical estimate of Lambda_33, whose machine value needs
EN'(c0) = n = 34 grade -- a quantitative prediction for the e34 kit).

The machine route (gen_lambdas32) consumes the 16 new e33-kit
DERIVATIVES (EM'(c0)..Z16th(c0)) and NOT the e33 value; this numerical
route consumes e33 (d32 = -e33) and NOT the new derivatives: the two
walls are genuinely independent.

Noise: prec130 tLo arithmetic envelope ~1e-124 absolute, but the
REALIZED noise is ~1e-131-class (the K2825 lesson: the machine
Lambda_32 vs the K2823 j1=4000 numerical prediction differed by
3.5e-5 rel = the realized noise at the 4j member j=16000, amplified
j^32 -- the dbg_lambda31 envelope model overestimated by ~7 orders).
At j = 4000 the j^32 amplification of the realized noise is ~1e-17 --
negligible vs signal ~1.3e8; at the 4j member of a j1=4000 pair
(j=16000) it is ~3e3 abs = 2.4e-5 rel: the s=32 target gate at
j1=4000 is set to 1e-4 accordingly.  Truncation after Richardson is
~Lambda_{s+2}/j^2: at j = 4000 ~ 1e-7 relative for s = 32.
Determinism: pure Decimal.
"""
import os
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e33thirtythird.py'),
    '/home/user/work/e33kit/e33thirtythird.py',
    'e33thirtythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e33thirtythird.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
from decimal import getcontext
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
              .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
              .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'lambda32_dbg'}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
E = ns['E']
LETVAL, LETDER = ns['LETVAL'], ns['LETDER']

# K2821 machine output, Lambda_30 full prec130 (gen_lambdas30 run1
# published string -- a CONTROL for this verifier).
L30_PUB_FULL = ('-26522974.331152442067789137139865878942137970509621387915743'
                '165675163062520358638459671238562934861201940304945590446748'
                '97255327724')

# K2823 machine output, Lambda_31 full prec130 (gen_lambdas31 run1
# published string -- a CONTROL for this verifier).
L31_PUB_FULL = ('58967976.299395977846372474129712036769716009002202404538269'
                '076111269147471294451481139218986705780395473799325368665536'
                '86905788926')

# K2825 machine output, Lambda_32 full prec130 (gen_lambdas32 run1
# published string -- the TARGET this verifier checks numerically).
L32_PUB_FULL = ('-130943584.111471064072687313316025785596082686940713686560967'
                '407067124815339863358929855929077623495750450778755818463550'
                '0029514886')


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
for s in range(3, 33):
    LM[s] = lambda_machine(s)

# in-process machine Lambda_32 must reproduce the published K2825
# string (sanity anchor; the numerical target below uses the string).
mine32 = str(LM[32])
n = min(len(mine32), len(L32_PUB_FULL))
i = 0
while i < n and mine32[i] == L32_PUB_FULL[i]:
    i += 1
CP32 = i


def tlo_x_at(j):
    """T_lo_x at the full crossing abscissa (d-array through d32 = -e33)."""
    j = D(j)
    d = D(0)
    for k in range(1, 33):          # d_k = -E[k+1]/j^k, k = 1..32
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
P('=== dbg_lambda32 (K2825): numerical T_lo_x verification of Lambda_32 ===')
P('')
P('-- sanity anchor: in-process machine Lambda_32 vs published K2825')
P('   string (gen_lambdas32 run1): common prefix = %d chars  [%s]'
  % (CP32, 'PASS' if CP32 >= 100 else 'FAIL'))
anchor_ok = CP32 >= 100
P('')
P('-- controls (extraction vs published machine values):')
allok = anchor_ok
for s, src_id in ((30, 'K2821 published prec130 string'),
                 (31, 'K2823 published prec130 string')):
    target = D(L30_PUB_FULL) if s == 30 else D(L31_PUB_FULL)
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
P('-- target s = 32 (published K2825 machine Lambda_32 = %s):'
  % f(D(L32_PUB_FULL), 8))
ok32 = True
for j1 in (250, 1000, 4000):
    est = rich(32, j1)
    r = rel(est, D(L32_PUB_FULL))
    tag = 'PASS' if r < D(10) ** -4 else 'FAIL'
    if tag == 'FAIL':
        ok32 = False
    if j1 == 4000:
        note = '  [the 4j member j=16000 carries ~2.4e-5 rel realized'
        note += ' noise: the K2825 lesson; gate 1e-4]'
    else:
        note = ''
    P('   j1=%-5d est = %s   machine = %s   rel %.2e  [%s]%s'
      % (j1, f(est, 8), f(D(L32_PUB_FULL), 8), float(r), tag, note))
P('   Lambda_32 numerical check: %s' % ('PASS' if ok32 else 'FAIL'))
P('   [d-array through d32 = -e33 (one order deeper than the K2823')
P('    verifier); the numerical route uses NO multiset formula and NO')
P('    new derivatives -- an independent wall against gen_lambdas32:')
P("    the machine route consumes EM'(c0)..Z16th(c0), this route")
P('    consumes e33 itself]')
P('   K2823 numerical prediction was -130943412.61 / -130938962.28')
P('   (j1=1000/4000, weak, declared spread rel 3.40e-5): the machine')
P('   value -130943584.11 lands 1.3e-6 / 3.5e-5 rel from the two')
P('   points -- confirmed at its declared accuracy, and the j1=4000')
P('   gap is the REALIZED-noise lesson (envelope ~1e-124, realized')
P('   ~1e-131-class: recorded in the K2825 kit)]')
P('')
P('-- bonus s = 33 (numerical estimate of Lambda_33; machine value')
P("   needs EN'(c0) = n=34 grade -- prediction for the e34 kit):")
e33a = rich(33, 1000)
e33b = rich(33, 4000)
P('   j1=1000:  Lambda_33 ~ %s' % f(e33a, 8))
P('   j1=4000:  Lambda_33 ~ %s   [the 4j member j=16000 now carries'
  % f(e33b, 8))
P('   ~5e7 abs realized noise (j^33 amplification at j=16000): weak]')
P('   spread rel = %.2e  [COMPUTED-weak, truncation ~Lambda_35/j^2]'
  % float(rel(e33a, e33b)))
P('   [sign: %s;  |L33/L32| ~ %.4f -- extends the decreasing ratio'
  % ('+' if e33a > 0 else '-', float(abs(e33a / D(L32_PUB_FULL)))))
P('    series 2.2305 -> 2.2266 -> 2.2233 -> 2.2206 -> ...]')
P('')
P('DBG-LAMBDA32: %s' % ('PASS' if (allok and ok32) else 'FAIL'))

import sys
sys.stdout.write('\n'.join(out) + '\n')
