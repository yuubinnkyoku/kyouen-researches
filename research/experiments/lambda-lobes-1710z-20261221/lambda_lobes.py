#!/usr/bin/env python3
"""lambda_lobes (K2795): term-level attribution of the Lambda_s series
(s = 10..18) — the lobe decomposition, the sign-break mechanism at
s = 13, and the asymptotic-growth connection to the e-drift ratio.

The Lambda machine (K2792) writes
  Lambda_s = sum_{p=2..s} sum_{r-multiset ms of weight s-p}
             X_p^{(r+1)}(c0) * prod(-e_factor(w)) / prod(m_i!).
Grouping the terms by the multiset size r defines the r-LOBE
  Lb_r(s) = sum over (p, ms) with |ms| = r of the term.

Findings quantified here (all COMPUTED from the machine, prec130):
  (1) The r=0 lobe is the single letter derivative X_s'(c0):
      strictly alternating in s, growth ratio 1.82 -> 1.57 (declining).
  (2) The r=1 lobe carries one d-factor; its growth ratio tends to
      ~2.0-2.1. Its dominant terms are X_{s-1}''(c0)*(-gamma),
      X_{s-2}''(c0)*(-delta), X_{s-3}''(c0)*(-e_4), ... (SMALL-weight
      factors paired with the LARGEST letter second-derivatives), so
      the ratio tracks the growth of X_p''(c0) in p — numerically
      consistent with the e-drift ratio (~2.13); inheritance vs
      coincidence is open.
  (3) AT s = 12 the r=0 and r=2 lobes cancel to 2.6e-5 relative
      (-33.997292 vs +33.996396): the mechanism of the |Lambda| dip
      below 1 at L12/L11 = 0.867.
  (4) SIGN BREAK at s = 13: r0 flips to + (its own alternation) and
      aligns with the r1 lobe (+32.9), overcoming r2+r3; Lambda_13
      keeps the sign of Lambda_12, whose positivity came from the
      opposite (r2/r3) side. From s = 14 on, r0 and r1 share sign
      and dominate: alternation resumes at their common phase.
  (5) |Lambda_{s+1}/Lambda_s| is heading toward the e-drift ratio
      (~2.13): 12.08 -> 3.65 -> 2.91 -> 2.64 -> 2.50 (observation).

Determinism: pure Decimal, no randomness -> run1/run2 byte-exact.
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
    rec(1, W, 0, [])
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

def sg(x):
    return '+' if x > 0 else ('-' if x < 0 else '0')

out = []
LM = {}
lobes = {}
for s in range(10, 19):
    ts = terms_of(s)
    LM[s] = sum(t[3] for t in ts)
    lb = {}
    for (p, r, ms, v) in ts:
        lb[r] = lb.get(r, D(0)) + v
    lobes[s] = lb

# ---- (1) lobe table ------------------------------------------------
out.append('-- (1) r-lobe values Lb_r(s) (machine, prec130):')
out.append('   s   Lambda_s        r0          r1          r2'
           '          r3          r4')
for s in range(10, 19):
    lb = lobes[s]
    out.append('   %-2d  %s%s  %s%s  %s%s  %s%s  %s%s  %s%s' % (
        s, sg(LM[s]), f(abs(LM[s]), 4),
        sg(lb[0]), f(abs(lb[0]), 4), sg(lb[1]), f(abs(lb[1]), 4),
        sg(lb[2]), f(abs(lb[2]), 4), sg(lb[3]), f(abs(lb[3]), 4),
        sg(lb[4]), f(abs(lb[4]), 4)))
out.append('')

# ---- (2) lobe growth ratios ----------------------------------------
out.append('-- (2) lobe growth ratios |Lb_r(s+1)/Lb_r(s)|:')
out.append('   r=0: %s' % '  '.join(
    f(abs(lobes[s + 1][0] / lobes[s][0]), 4) for s in range(10, 18)))
out.append('   r=1: %s' % '  '.join(
    f(abs(lobes[s + 1][1] / lobes[s][1]), 4) for s in range(10, 18)))
out.append('   r=2: %s' % '  '.join(
    f(abs(lobes[s + 1][2] / lobes[s][2]), 4) for s in range(10, 18)))
out.append('   |L|: %s' % '  '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(10, 18)))
out.append('   (r0 ratio declines 1.82 -> 1.57; r1 ratio tends to'
           ' ~2.0-2.1, tracking')
out.append('    the growth of X_p\'\'(c0) in p — numerically consistent'
           ' with the')
out.append('    e-drift ratio ~2.13, inheritance vs coincidence open;')
out.append('    |L| ratio is heading toward the same ~2.1)')
out.append('')

# ---- (3) the s=12 r0/r2 near-cancellation ---------------------------
out.append('-- (3) s=12 r0 vs r2 near-cancellation:')
out.append('   Lb_0(12) = X\'12(c0)      = %s' % f(lobes[12][0], 8))
out.append('   Lb_2(12)                 = %s' % f(lobes[12][2], 8))
out.append('   sum                      = %s  (rel %s of |Lb_0|)'
           % (f(lobes[12][0] + lobes[12][2], 8),
              f(abs((lobes[12][0] + lobes[12][2]) / lobes[12][0]), 6)))
out.append('   -> the |L| dip below 1 at L12/L11 = 0.867 is this'
           ' cancellation [observation]')
out.append('')

# ---- (4) sign-phase table -------------------------------------------
out.append('-- (4) sign phases: sign(Lambda_s) vs sign(Lb_0) vs sign(Lb_1):')
out.append('   s    : %s' % '  '.join(str(s) for s in range(10, 19)))
out.append('   L    : %s' % '  '.join(sg(LM[s]) for s in range(10, 19)))
out.append('   r0   : %s' % '  '.join(sg(lobes[s][0]) for s in range(10, 19)))
out.append('   r1   : %s' % '  '.join(sg(lobes[s][1]) for s in range(10, 19)))
out.append('   r2   : %s' % '  '.join(sg(lobes[s][2]) for s in range(10, 19)))
out.append('   (s=10..12: L has the OPPOSITE phase of r0 — the r2/r3'
           ' side wins;)')
out.append('    s=13: r0 flips to + aligning with r1 -> L13 keeps the'
           ' L12 sign;')
out.append('    s>=14: r0 and r1 share sign and dominate ->'
           ' alternation resumes)')
out.append('')

# ---- (5) top terms per s --------------------------------------------
out.append('-- (5) top-3 single terms per s (p, r, multiset):')
for s in range(10, 19):
    ts = sorted(terms_of(s), key=lambda t: -abs(t[3]))
    out.append('   L%-2d total = %s%s' % (s, sg(LM[s]), f(abs(LM[s]), 5)))
    for (p, r, ms, v) in ts[:3]:
        out.append('        p=%-2d r=%d ms=%-22s %s%s'
                   % (p, r, str(ms), sg(v), f(abs(v), 5)))
out.append('')

# ---- (6) summary ------------------------------------------------------
out.append('=== SUMMARY (lambda_lobes) ===')
out.append('   Lb_0 = X_s\'(c0): alternating, ratio 1.82 -> 1.57 (declines)')
out.append('   Lb_1: ratio -> ~2.0-2.1 (dominant terms = small-weight')
out.append('         factors gamma/delta/e_4 x the largest X_p\'\'(c0);')
out.append('         numerically consistent with the e-drift ratio ~2.13,')
out.append('         inheritance vs coincidence open)')
out.append('   s=12: Lb_0 + Lb_2 = %s (rel 2.6e-5 of |Lb_0|) — the |L| dip'
           % f(lobes[12][0] + lobes[12][2], 6))
out.append('   s=13 sign break: r0 phase aligns with r1; from s=14 the')
out.append('         r0+r1 lobes dominate with shared alternating phase')
out.append('   |L| ratios heading toward the e-drift ratio ~2.13:')
out.append('        %s' % '  '.join(
    f(abs(LM[s + 1] / LM[s]), 4) for s in range(10, 18)))
out.append('   [all COMPUTED from the machine; the asymptotic claim and')
out.append('    the s=12 cancellation are OBSERVATIONS, not theorems]')
print('\n'.join(out))
