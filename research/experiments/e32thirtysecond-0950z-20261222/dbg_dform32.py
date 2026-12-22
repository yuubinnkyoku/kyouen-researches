#!/usr/bin/env python3
# Third wall for the e32 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=32 equation (multiset route,
# gen_dform(32)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=32: TWO-CHAR letter with a prime beyond EK' (EL', position
# 31 -- the ELEVENTH two-char letter derivative), TWO-CHAR letter with a
# SECOND derivative beyond EJ'' (EK'', position 30 -- the 8th two-char
# letter with a 2nd derivative), EJ3rd (29), EI4th (28), EH5th (27),
# EG6th (26), EF7th (25), EE8th (24), ED9th (23), EC10th (22 -- the
# THIRD two-char letter with a TENTH derivative), EB11th (21 -- the
# SECOND two-char letter with an ELEVENTH derivative), EA12th (20 --
# the FIRST two-char letter with a TWELFTH derivative, the ^(12)
# superscript-paren display), superscript-paren derivative displays
# E(13th)..Y(16th), Y(16th) = the TRUE TOP Y16th FIRST ALIVE at
# n=32=2p (K2802 general law 6th verification point, 16! =
# 20922789888000), X(15th) THIRD appearance with the multisets
# (1^14,3),(1^13,2^2) -- the first two-item consumption of X (the TRUE
# TOP X15th was first alive at n=30=2p), W(14th) FIFTH appearance
# (5 items), V(13th) SEVENTH appearance (11 items), U(12th) NINTH
# appearance (22 items), T(11th) 11th (42), S(10th) 13th (75), R(9th)
# 15th (123), Q(8th) 17th (186), bare EM (position 32, two-char naming
# 13th application), d-exponent up to 16 (d1^16), D-index up to 30
# (d30 = -e31), denominator up to 16! = 20922789888000.
# The n=31 regression (published dform byte-exact) lives in the main
# script section (4); here the n=32 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e32thirtysecond.py'),
    '/home/user/work/e32regen/e32thirtysecond.py',
    'e32thirtysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e32thirtysecond.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](32)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D30'), items[0][:40]
assert items[-1] == 'EM0', items[-1]
assert any(it.startswith('ELc0 * D1') for it in items), 'EL-prime item missing'
assert any(it.startswith('EKcc0 * (D1 ** 2 / 2') for it in items), 'EK-2nd item missing'
assert any(it.startswith('EJccc0 * (D1 ** 3 / 6') for it in items), 'EJ-3rd item missing'
assert any(it.startswith('EIcccc0 * (D1 ** 4 / 24') for it in items), 'EI-4th item missing'
assert any(it.startswith('EHccccc0 * (D1 ** 5 / 120') for it in items), 'EH-5th item missing'
assert any(it.startswith('EGcccccc0 * (D1 ** 6 / 720') for it in items), 'EG-6th item missing'
assert any(it.startswith('EFccccccc0 * (D1 ** 7 / 5040') for it in items), 'EF-7th item missing'
assert any(it.startswith('EEcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EE-8th item missing'
assert any(it.startswith('EDccccccccc0 * (D1 ** 9 / 362880') for it in items), 'ED-9th item missing'
assert any(it.startswith('ECcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EC-10th item missing'
assert any(it.startswith('EBccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EB-11th item missing'
assert any(it.startswith('EAcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'EA-12th item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 16 / 20922789888000') for it in items), 'Y-16th TRUE TOP item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D3') for it in items), 'X-15th THIRD-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D5') for it in items), 'W-14th mixed-multiset item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D7') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](32)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2081', lines[0]

SUB = ns['SUB']
SUP = ns['SUP']
RSUB = {v: k for k, v in SUB.items()}
RSUP = {v: k for k, v in SUP.items()}
DISP2PR = {'\u2032': 1, '\u2033': 2, '\u2034': 3, '\u2057': 4}

# ---- Unicode -> ASCII inversion (independent parse of the display) ----
def parse_const(tok):
    # letters = leading [A-Z]+ (1 or 2 chars); then primes or ^(n)
    m = re.match(r'^([A-Z]+)', tok)
    letters = m.group(1)
    rest = tok[len(letters):]
    if not rest:
        return letters + '0'
    if rest[0] == '\u207d':
        r = int(''.join(RSUP[c] for c in rest[1:rest.index('\u207e')]))
    else:
        r = sum(DISP2PR[c] for c in rest)
    return letters + 'c' * r + '0'

def read_sub(s, i):
    out = ''
    while i < len(s) and s[i] in RSUB:
        out += RSUB[s[i]]
        i += 1
    return out, i

def read_sup(s, i):
    out = ''
    while i < len(s) and s[i] in RSUP:
        out += RSUP[s[i]]
        i += 1
    return out, i

def dprod_ascii(s, i):
    """parse one product of d-factors starting at i; return (ascii, i)."""
    factors = []
    while i < len(s) and s[i] == 'd':
        i += 1
        subn_, i = read_sub(s, i)
        supn, i = read_sup(s, i)
        if supn:
            factors.append(f'D{subn_} ** {supn}')
        else:
            factors.append(f'D{subn_}')
    asc = ' * '.join(factors)
    if i < len(s) and s[i] == '/':
        i += 1
        den = ''
        while i < len(s) and s[i].isdigit():
            den += s[i]
            i += 1
        asc += ' / ' + den
    return asc, i

def invert_line(line):
    line = line.lstrip('+')
    # const = letters (+ primes / ^(n)), then d-expr, '(' group, or end
    m = re.match(r'^([A-Z]+)', line)
    assert m, line
    j = len(m.group(1))
    letters = m.group(1)
    if j < len(line) and line[j] == '\u207d':
        k = line.index('\u207e', j)
        cn = letters + 'c' * int(''.join(RSUP[c] for c in line[j + 1:k])) + '0'
        i = k + 1
    else:
        r = 0
        while j < len(line) and line[j] in DISP2PR:
            r += DISP2PR[line[j]]
            j += 1
        cn = letters + 'c' * r + '0'
        i = j
    if i >= len(line):
        return cn
    if line[i] == '(':
        inner = line[i + 1:line.rindex(')')]
        prods = []
        k = 0
        while k < len(inner):
            if inner[k] == '+':
                k += 1
                continue
            p, k = dprod_ascii(inner, k)
            prods.append(p)
        return f'{cn} * (' + ' + '.join(prods) + ')'
    assert line[i] == 'd', (line, i)
    asc, i2 = dprod_ascii(line, i)
    assert i2 == len(line), (line, i2)
    return f'{cn} * {asc}'

inverted_items = [invert_line(l) for l in lines[1:]]

# ---- token comparison ----
def tokenize(s):
    s = s.replace('(', ' ( ').replace(')', ' ) ')
    return s.split()

tok_src = tokenize(' '.join(items))
tok_inv = tokenize(' '.join(inverted_items))
n = len(tok_src)
match = tok_src == tok_inv
print(f'source tokens: {n}   inverted tokens: {len(tok_inv)}')
if match:
    print(f'TOKEN-SEQUENCE EXACT MATCH: {n} tokens')
else:
    for k in range(min(n, len(tok_inv))):
        if tok_src[k] != tok_inv[k]:
            print(f'first mismatch at {k}: {tok_src[k]!r} vs {tok_inv[k]!r}')
            break
    print('DBG-DFORM32:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=32 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('ELc0 * D1', "EL'(c0) first alive at d1 (the ELEVENTH two-char"
     ' letter WITH a prime)'),
    ('EKcc0 * (D1 ** 2 / 2', "EK''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EJ'')"),
    ('EJccc0 * (D1 ** 3 / 6', 'EJ 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EI3rd)'),
    ('EIcccc0 * (D1 ** 4 / 24', 'EI 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EH4th)'),
    ('EHccccc0 * (D1 ** 5 / 120', 'EH 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EG5th)'),
    ('EGcccccc0 * (D1 ** 6 / 720', 'EG 6th derivative (two-char letter with'
     ' a SIXTH derivative beyond EF6th)'),
    ('EFccccccc0 * (D1 ** 7 / 5040', 'EF 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EE7th)'),
    ('EEcccccccc0 * (D1 ** 8 / 40320', 'EE 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond ED8th)'),
    ('EDccccccccc0 * (D1 ** 9 / 362880', 'ED 9th derivative (two-char letter'
     ' with a NINTH derivative beyond EC9th)'),
    ('ECcccccccccc0 * (D1 ** 10 / 3628800', 'EC 10th derivative (the THIRD'
     ' two-char letter with a TENTH derivative)'),
    ('EBccccccccccc0 * (D1 ** 11 / 39916800', 'EB 11th derivative (the'
     ' SECOND two-char letter with an ELEVENTH derivative)'),
    ('EAcccccccccccc0 * (D1 ** 12 / 479001600', 'EA 12th derivative (the'
     ' FIRST two-char letter with a TWELFTH derivative, superscript'
     ' display EA\u207d\u00b9\u00b2\u207e)'),
    ('Eccccccccccccc0 * (D1 ** 13 / 6227020800', 'E 13th derivative'),
    ('Jcccccccccccccc0 * (D1 ** 14 / 87178291200', 'J 14th derivative'),
    ('Zccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'Z 15th derivative'),
    ('Ycccccccccccccccc0 * (D1 ** 16 / 20922789888000',
     'Y 16th derivative = the TRUE TOP Y16th FIRST ALIVE at n=32=2p'
     ' -- K2802 general law 6th verification point'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D3',
     'X 15th derivative THIRD appearance first multiset (1^14,3)'),
    ('D1 ** 13 * D2 ** 2 / 12454041600',
     'X 15th derivative SECOND multiset (1^13,2^2), denominator'
     ' 13!*2!'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D5 / 6227020800',
     'W 14th derivative FIFTH appearance first multiset (1^13,5)'),
    ('D1 ** 12 * D2 * D4 / 479001600',
     'W 14th derivative SECOND multiset (1^12,2,4)'),
    ('D1 ** 12 * D3 ** 2 / 958003200',
     'W 14th derivative THIRD multiset (1^12,3,3), denominator 12!*2!'),
    ('D1 ** 11 * D2 ** 2 * D3 / 79833600',
     'W 14th derivative FOURTH multiset (1^11,2,2,3)'),
    ('D1 ** 10 * D2 ** 4 / 87091200',
     'W 14th derivative FIFTH multiset (1^10,2^4), denominator 10!*4!'),
    ('Vccccccccccccc0 * (D1 ** 12 * D7 / 479001600',
     'V 13th derivative SEVENTH appearance (11 items; first multiset'
     ' (1^12,7))'),
    ('D1 ** 11 * D4 ** 2 / 79833600',
     'V 13th derivative FOURTH multiset (1^11,4,4)'),
    ('D1 ** 10 * D3 ** 3 / 21772800',
     'V 13th derivative SEVENTH multiset (1^10,3,3,3), denominator'
     ' 10!*3!'),
    ('D1 ** 7 * D2 ** 6 / 3628800',
     'V 13th derivative ELEVENTH multiset (1^7,2^6), denominator'
     ' 7!*6!'),
    ('Ucccccccccccc0', 'U 12th derivative (NINTH appearance, 22 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('Tccccccccccc0', 'T 11th derivative (11th appearance, 42 items; TRUE'
     ' top of T, first alive at n=22=2p)'),
    ('D1 ** 16', 'd1^16 exponent-16 multiset'),
    ('D30', 'D-index 30 (d30 = -e31, deepest d in the n=32 equation)'),
    ('20922789888000', 'denominator 16! (the Y16th term)'),
    ('EM0', 'EM(c0) bare two-char letter (position 32, two-char naming'
     ' 13th application)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM32:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e32-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e32-final.txt written,', len(lines), 'lines')
