#!/usr/bin/env python3
"""xcheck_comp41.py (K2852): INDEPENDENT-ALGORITHM verification of the e41
kit's Lambda_41 and the 21 n=42-grade extension columns (the e42 kit's
quantitative prediction set).

Route: the e41 kit computes LETDER[p][r] = peval(pderiv^r(LET[p]), B0) *
(-1)^r / ALPHA^r by REPEATED DIFFERENTIATION (gen_lambdas41.py lifts the
rmax cap for the extension columns).  This script computes the SAME
table by POLYNOMIAL COMPOSITION (Taylor shift): building the
coefficients d_k of LET[p](B0 + u) directly by Horner over the ring of
polynomials in u (no pderiv, no peval), then
    peval(pderiv^k(LET[p]), B0) = d_k * k!
    LETDER[p][k] = d_k * k! * (-1)^k / ALPHA^k.
Shared inputs: LET[p], B0, ALPHA, E[2..41] (the kit's own constants at
prec130).  Everything downstream of those constants is independent code
(the K2849 xcheck_comp40 pattern, one order up).

Checks:
 (1) EVERY kit column LETDER[p][r], r = 1..min(p, 41-p), p = 1..41,
     is reproduced (>= 120 common chars at prec130) by composition.
 (2) The 21 n=42-grade extension columns (p, 42-p), p = 21..41 -- the
     e42 kit QUANTITATIVE PREDICTION set headed by EB21st(c0)
     (LETDER[21][21], the EB TRUE TOP first alive at n=42=2p, the
     K2802 general law 11th verification point, denominator 21!) --
     match the pderiv-extension route (>= 120 chars) AND the printed
     run1 values (full printed prefix, extracted MECHANICALLY from the
     bundled out-gen-lambdas41-run1.txt, no hand transcription).
 (3) Lambda_41 recomputed from the COMPOSITION-based table (own
     dmultisets summation) equals the published prec130 string
     (extracted mechanically from the bundled run1) to >= 120 chars.
 (3b) Lambda_40 recomputed from the COMPOSITION-based table equals the
     K2848 published prec130 string (the e41 kit's numerical closure
     value, extracted mechanically from the bundled run1) to >= 120
     chars -- the composition route closes the K2848 deferral a second
     independent way.
Determinism: pure Decimal, no randomness.
"""
import os
import re
from decimal import getcontext
from math import factorial

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e41fortyfirst.py'),
    '/home/user/work/lambda41x/e41fortyfirst.py',
    'e41fortyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e41fortyfirst.py not found'
SRC = SRC.replace('if __name__ == "__main__":\n    main()', '')
SRC = SRC.replace("if __name__ == '__main__':\n    main()", '')
SRC130 = (SRC.replace('getcontext().prec = 62', 'getcontext().prec = 130')
             .replace('TOL = D(10) ** -56', 'TOL = D(10) ** -124')
             .replace('BIG = D(10) ** -50', 'BIG = D(10) ** -118'))
ns = {'__name__': 'xcheck_comp41'}
exec(SRC130, ns)
D = ns['D']
E = ns['E']
LET, LETVAL, LETDER, B0, ALPHA = (ns['LET'], ns['LETVAL'],
                                  ns['LETDER'], ns['B0'], ns['ALPHA'])
NMAX = ns['NMAX']
assert NMAX == 41, NMAX
ZERO, ONE = D(0), D(1)


def taylor_shift_coeffs(p, b):
    """coefficients d_k of p(b + u) as a polynomial in u, by Horner
    over the (b+u)-ring: r <- r*(b+u) + c_i, with (b+u)-multiplication
    done by pure coefficient arithmetic (new[j] = old[j]*b + old[j-1]).
    Independent of pderiv/peval."""
    r = [ZERO]
    for ci in reversed(p):
        # r = r * (b + u) + ci
        new = [ZERO] * (len(r) + 1)
        for j in range(len(r)):
            new[j] += r[j] * b
            new[j + 1] += r[j]
        new[0] += ci
        r = new
    # strip trailing zeros
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def letder_comp(p, k):
    d = taylor_shift_coeffs(LET[p], B0)
    assert len(d) > k, (p, k, len(d))
    return d[k] * D(factorial(k)) * (D(-1) ** k) / (ALPHA ** k)


def pref(a, b):
    n = min(len(a), len(b))
    i = 0
    while i < n and a[i] == b[i]:
        i += 1
    return i


# ---- the bundled run1 (verification targets, mechanical extraction) ----
_RUN1_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'out-gen-lambdas41-run1.txt'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'outputs', 'out-gen-lambdas41-run1.txt'),
    '/home/user/work/lambda41x/out-gen-lambdas41-run1.txt',
    'out-gen-lambdas41-run1.txt',
]
run1 = None
for _p in _RUN1_CANDS:
    if os.path.exists(_p):
        run1 = open(_p).read()
        break
assert run1 is not None, 'out-gen-lambdas41-run1.txt not found'

m = re.search(r'L41 full prec130 = (\S+)', run1)
assert m, 'L41 full prec130 line not found'
PUB_L41 = m.group(1)
m = re.search(r'L40 K2848 = (\S+)', run1)
assert m, 'L40 K2848 line not found'
PUB_L40 = m.group(1)
print('=== xcheck_comp41 (K2852): composition-route independent')
print('    verification of the e41 kit Lambda_41 + 21 prediction columns ===')
print()
print(f'-- targets extracted mechanically from the bundled run1:')
print(f'   L41 prec130: {PUB_L41[:40]}... ({len(PUB_L41)} chars)')
print(f'   L40 prec130: {PUB_L40[:40]}... ({len(PUB_L40)} chars)')
print()

# ---- (1) every kit column reproduced by composition ----
n_ok = 0
n_tot = 0
worst = (10 ** 9, None)
for p in range(1, NMAX + 1):
    if LETDER[p] is None:
        continue
    for r in range(1, len(LETDER[p])):
        n_tot += 1
        a = str(LETDER[p][r])
        b = str(letder_comp(p, r))
        pl = pref(a, b)
        if pl >= 120:
            n_ok += 1
        if pl < worst[0]:
            worst = (pl, (p, r))
print(f'-- (1) kit LETDER columns reproduced by composition: '
      f'{n_ok}/{n_tot} agree to >= 120 chars')
print(f'   worst common prefix: {worst[0]} chars at (p, r) = {worst[1]}')
assert n_ok == n_tot and n_tot > 0, ('kit column mismatch', worst)
print('   [PASS] the entire capped derivative table agrees with the')
print('   independent composition route far beyond the 55-digit')
print('   publication claim (worst ~127 chars expected ~ prec130 floor)')
print()

# ---- (2) the 21 extension columns: composition vs pderiv-extension vs run1 ----
NAMES = {41: "EV'", 40: 'EU2nd', 39: 'ET3rd', 38: 'ES4th', 37: 'ER5th',
         36: 'EQ6th', 35: 'EP7th', 34: 'EO8th', 33: 'EN9th',
         32: 'EM10th', 31: 'EL11th', 30: 'EK12th', 29: 'EJ13th',
         28: 'EI14th', 27: 'EH15th', 26: 'EG16th', 25: 'EF17th',
         24: 'EE18th', 23: 'ED19th', 22: 'EC20th', 21: 'EB21st'}
# pderiv-extension route (the kit's own formula, cap lifted)
def letder_ext(p, k):
    poly = LET[p]
    for _ in range(k):
        poly = ns['pderiv'](poly)
    return ns['peval'](poly, B0) * (D(-1) ** k) / (ALPHA ** k)

ext = {}
ok2 = 0
ok2r = 0
for p in range(21, 42):
    k = 42 - p
    a = str(letder_ext(p, k))
    b = str(letder_comp(p, k))
    ext[p] = b
    pl = pref(a, b)
    same = pl >= 120
    ok2 += same
    # mechanical run1 comparison (printed value must be a full prefix)
    name = NAMES[p].replace("'", "'")
    m = re.search(re.escape(name) + r"\(p=" + str(p) + r",k=" + str(k) +
                  r"\) = (\S+)", run1)
    assert m, ('run1 column line not found', name, p, k)
    printed = m.group(1)
    plr = pref(printed, b)
    samer = plr == len(printed)
    ok2r += samer
    print(f'   {NAMES[p]:>7}(p={p},k={k}) prefix {pl}, run1 {plr}/'
          f'{len(printed)}: {b[:26]}...')
assert ok2 == 21, ok2
assert ok2r == 21, ok2r
print(f'-- (2) 21 n=42-grade extension columns: composition vs '
      f'pderiv-extension {ok2}/21 agree to >= 120 chars [PASS]')
print(f'   and all 21 printed run1 values are FULL prefixes of the '
      f'composition values [PASS]')
print('   the e42 kit QUANTITATIVE PREDICTION set (headed by EB21st '
      '(p=21,k=21),')
print('   the EB TRUE TOP first alive at n=42=2p -- the K2802 general '
      'law')
print('   11th verification point, denominator 21!) is now verified '
      'by an')
print('   independent algorithm (the e41 kit route + composition route)')
print()

# ---- (3) Lambda_41 from the composition-based table ----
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

def lambda_machine_comp(s):
    """Lambda_s with the ENTIRE derivative table from composition."""
    tot = D(0)
    for p in range(2, s + 1):
        W = s - p
        rmax = min(p - 1, W)
        for r in range(rmax + 1):
            der = letder_comp(p, r + 1)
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

L41_comp = lambda_machine_comp(41)
pl41 = pref(str(L41_comp), PUB_L41)
print(f'-- (3) Lambda_41 recomputed from the composition-based table:')
print(f'   {str(L41_comp)[:60]}...')
print(f'   common prefix with the published prec130 string: {pl41} chars')
assert pl41 >= 120, pl41
print()

# ---- (3b) Lambda_40 from the composition-based table (K2848 deferral) ----
L40_comp = lambda_machine_comp(40)
pl40 = pref(str(L40_comp), PUB_L40)
print(f'-- (3b) Lambda_40 recomputed from the composition-based table:')
print(f'   {str(L40_comp)[:60]}...')
print(f'   common prefix with the K2848 published prec130 string: '
      f'{pl40} chars')
assert pl40 >= 120, pl40
print()
print('XCHECK-COMP41: ALL PASS (kit columns + 21 prediction columns '
      '+ Lambda_41 + Lambda_40 all agree with the independent '
      'composition route to >= 120 chars, far beyond the 55-digit '
      'publication claim)')
