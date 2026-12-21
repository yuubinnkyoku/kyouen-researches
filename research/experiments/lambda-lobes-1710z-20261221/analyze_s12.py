#!/usr/bin/env python3
"""s=12 near-cancellation structural check (K2795 next-task 1 probe).

Questions:
 (a) Which terms make up Lb_2(12), and is the cancellation with
     X_12'(c0) driven by a single term pair (identity candidate) or
     a diffuse sum (coincidence candidate)?
 (b) How does the sign-adjusted ratio rho(s) = -Lb_2(s)/Lb_0(s)
     (same-sign normalization) pass through 1? A smooth crossing that
     lands within 2.5e-5 of 1 at s=12 is a ~1e-4 coincidence unless
     an identity forces it.
 (c) Does the residual X_12'(c0)+Lb_2(12) match a simple closed
     combination of known constants?
Pure Decimal, prec130, deterministic.
"""
import os
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'e19nineteenth-1710z-20261221', 'e19nineteenth.py'),
    '/home/user/work/e19kit/e19nineteenth.py',
    'e19nineteenth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e19nineteenth.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {}
exec(SRC130, ns)
D = ns['D']
GAMMA, DELTA = ns['GAMMA'], ns['DELTA']
EV = {k: ns['E%d' % k] for k in range(4, 20)}
LET = {1: 'G', 2: 'H', 3: 'K', 4: 'L', 5: 'M', 6: 'N', 7: 'P', 8: 'Q',
       9: 'R', 10: 'S', 11: 'T', 12: 'U', 13: 'V', 14: 'W', 15: 'X',
       16: 'Y', 17: 'Z', 18: 'J'}


def efactor(w):
    if w == 1:
        return GAMMA
    if w == 2:
        return DELTA
    return EV[w + 1]


def dmultisets(W, r):
    if r == 0:
        return [()] if W == 0 else []
    res = []

    def rec(start, rem, cnt, acc):
        if cnt == r:
            if rem == 0:
                res.append(tuple(acc))
            return
        for w in range(start, rem + 1):
            rec(w, rem - w, cnt + 1, acc + [w])
    rec(1, W, 0, [], )
    return res


def divisor(ms):
    tot = 1
    i = 0
    while i < len(ms):
        j = i
        while j < len(ms) and ms[j] == ms[i]:
            j += 1
        tot *= factorial(j - i)
        i = j
    return tot


def terms_of(s):
    out = []
    for p in range(2, s + 1):
        W = s - p
        rmax = min(p - 1, W)
        for r in range(rmax + 1):
            der = ns[LET[p] + 'c' * (r + 1) + '0']
            for ms in dmultisets(W, r):
                term = der
                for w in ms:
                    term = term * (-efactor(w))
                term = term / divisor(ms)
                out.append((p, r, ms, term))
    return out


def f(x, d=10):
    return str(+x.quantize(D(10) ** -d))


print('-- (a) Lb_2(12) term decomposition (sorted by |term|):')
t12 = terms_of(12)
r2 = sorted([t for t in t12 if t[1] == 2], key=lambda t: -abs(t[3]))
tot = sum((t[3] for t in r2), D(0))
for (p, r, ms, term) in r2[:8]:
    print('   p=%2d ms=%-12s %s' % (p, str(ms), f(term)))
print('   ... (%d r2 terms total)' % len(r2))
print('   Lb_2(12) =', f(tot))
x12p = ns["U'c0"] if "U'c0" in ns else None
# letter 12 = U; first derivative symbol is LET[12]+'c0'? No: r+1 rule ->
# r=0 term uses X_p'(c0) = symbol LET[p]+'c0'... in lambda_lobes it is
# LET[p] + 'c'*(r+1) + '0' with r=0 -> 'Uc0'? Check actual naming:
r0val = [t[3] for t in t12 if t[1] == 0][0]
print('   Lb_0(12) = X_12\'(c0) =', f(r0val))
resid = r0val + tot
print('   X_12\'(c0) + Lb_2(12) =', f(resid, 12))
print('   rel to |Lb_0| =', f(abs(resid / r0val), 8))
top = r2[0]
print('   top r2 term / |Lb_0| =', f(abs(top[3] / r0val), 8))
print('   |Lb_2 - top_term| / |Lb_0| =',
      f(abs((tot - top[3]) / r0val), 8))

print()
print('-- (b) sign-adjusted crossing rho(s) = -sgn*Lb_2(s)/Lb_0(s):')
print('   s : rho(s)         |Lb_0+Lb_2|/|Lb_0|')
prev = None
for s in range(10, 19):
    ts = terms_of(s)
    l0 = sum((t[3] for t in ts if t[1] == 0), D(0))
    l2 = sum((t[3] for t in ts if t[1] == 2), D(0))
    # normalize: rho>0 means l2 has the same sign as -l0 (cancelling l0)
    rho = (l2 / (-l0)) if l0 != 0 else None
    ssum = l0 + l2
    print('   %2d : %s  %s' % (s, f(rho, 8), f(abs(ssum / l0), 8)))

print()
print('-- (c) residual vs simple combinations:')
# residual at s=12
l0_12 = [t[3] for t in t12 if t[1] == 0][0]
l2_12 = sum((t[3] for t in t12 if t[1] == 2), D(0))
res12 = l0_12 + l2_12
cands = {
    'gamma': GAMMA, 'delta': DELTA, 'e4': EV[4], 'e5': EV[5],
    'gamma^2': GAMMA ** 2, 'delta*gamma': DELTA * GAMMA,
    'e4*gamma': EV[4] * GAMMA, 'e6': EV[6], 'e7': EV[7],
}
for name, c in cands.items():
    q = res12 / c
    print('   resid / %-12s = %s' % (name, f(q, 8)))
# also: is resid close to Lambda_10 * something?
L10 = sum((t[3] for t in terms_of(10)), D(0))
print('   resid / Lambda_10 =', f(res12 / L10, 8))
print('   resid / Lambda_10^2 =', f(res12 / (L10 * L10), 8))

print()
print('-- (d) per-term cancellation structure at s=12 (r0 vs each top r2):')
print('   X_12\'(c0) =', f(r0val, 8))
cum = D(0)
for (p, r, ms, term) in r2[:5]:
    cum += term
    print('   + p=%2d ms=%-12s -> cum X\'+Lb2 = %s (rel %s)'
          % (p, str(ms), f(r0val + cum, 8), f(abs((r0val + cum) / r0val), 6)))
print()
print('=== near-cancellation is %s ===' %
      ('SINGLE-TERM dominated' if abs(top[3]) > abs(tot) * D('0.95')
       else 'DIFFUSE sum'))
