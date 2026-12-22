#!/usr/bin/env python3
# Third wall for the e30 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=30 equation (multiset route,
# gen_dform(30)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=30: TWO-CHAR letter with a prime beyond EI' (EJ', position
# 29 -- the NINTH two-char letter derivative), TWO-CHAR letter with a
# SECOND derivative beyond EH'' (EI'', position 28), TWO-CHAR letter
# with a THIRD derivative beyond EG3rd (EH3rd, position 27), EG4th
# (position 26), EF5th (position 25), EE6th (position 24), ED7th
# (position 23), EC8th (position 22), EB9th (position 21), TWO-CHAR
# letter with a TENTH derivative (EA10th, position 20 -- the FIRST
# two-char letter with the ^(10) superscript-paren display, extending
# the two-char paren ladder beyond EA9th), superscript-paren derivative
# displays E(11th)..Y(14th), X(15th) = the TRUE TOP of X FIRST ALIVE
# at n=30=2p (K2802 general law 5th verification point, the second
# letter after V13th at n=26 whose true top is consumed at its first
# alive degree), W(14th) THIRD appearance with TWO MIXED multisets
# (1^13,3) and (1^12,2^2) -- the first time a TRUE TOP derivative
# position carries TWO distinct mixed multisets, V(13th) FIFTH
# appearance (5 items), U(12th) SEVENTH appearance (11 items), T(11th)
# 9th appearance (22 items), S(10th) 11th (42), R(9th) 13th (73),
# Q(8th) 15th (116), bare EK (position 30, two-char naming 11th
# application), d-exponent up to 15 (d1^15), D-index up to 28 (d28 =
# -e29), denominator up to 15! = 1307674368000.
# The n=29 regression (published dform byte-exact) lives in the main
# script section (4); here the n=30 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e30thirtieth.py'),
    '/home/user/work/e30kit/e30thirtieth.py',
    'e30thirtieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e30thirtieth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](30)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D28'), items[0][:40]
assert items[-1] == 'EK0', items[-1]
assert any(it.startswith('EJc0 * D1') for it in items), 'EJ-prime item missing'
assert any(it.startswith('EIcc0 * (D1 ** 2 / 2') for it in items), 'EI-2nd item missing'
assert any(it.startswith('EHccc0 * (D1 ** 3 / 6') for it in items), 'EH-3rd item missing'
assert any(it.startswith('EGcccc0 * (D1 ** 4 / 24') for it in items), 'EG-4th item missing'
assert any(it.startswith('EFccccc0 * (D1 ** 5 / 120') for it in items), 'EF-5th item missing'
assert any(it.startswith('EEcccccc0 * (D1 ** 6 / 720') for it in items), 'EE-6th item missing'
assert any(it.startswith('EDccccccc0 * (D1 ** 7 / 5040') for it in items), 'ED-7th item missing'
assert any(it.startswith('ECcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EC-8th item missing'
assert any(it.startswith('EBccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EB-9th item missing'
assert any(it.startswith('EAcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EA-10th item missing'
assert any(it.startswith('Eccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'E-11th item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 15 / 1307674368000') for it in items), 'X-15th TRUE-TOP item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D3') for it in items), 'W-14th mixed-multiset item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D5') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](30)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2089', lines[0]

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
    print('DBG-DFORM30:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=29 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EJc0 * D1', "EJ'(c0) first alive at d1 (the NINTH two-char letter"
     ' WITH a prime)'),
    ('EIcc0 * (D1 ** 2 / 2', "EI''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EH'')"),
    ('EHccc0 * (D1 ** 3 / 6', 'EH 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EG3rd)'),
    ('EGcccc0 * (D1 ** 4 / 24', 'EG 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EF4th)'),
    ('EFccccc0 * (D1 ** 5 / 120', 'EF 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EE5th)'),
    ('EEcccccc0 * (D1 ** 6 / 720', 'EE 6th derivative (two-char letter with'
     ' a SIXTH derivative beyond ED6th)'),
    ('EDccccccc0 * (D1 ** 7 / 5040', 'ED 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EC7th)'),
    ('ECcccccccc0 * (D1 ** 8 / 40320', 'EC 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EB8th)'),
    ('EBccccccccc0 * (D1 ** 9 / 362880', 'EB 9th derivative (two-char letter'
     ' with a NINTH derivative beyond EA9th)'),
    ('EAcccccccccc0 * (D1 ** 10 / 3628800', 'EA 10th derivative (the FIRST'
     ' two-char letter with a TENTH derivative, superscript display'
     ' EA\u207d\u00b9\u2070\u207e)'),
    ('Eccccccccccc0 * (D1 ** 11 / 39916800', 'E 11th derivative'),
    ('Jcccccccccccc0 * (D1 ** 12 / 479001600', 'J 12th derivative'),
    ('Zccccccccccccc0 * (D1 ** 13 / 6227020800', 'Z 13th derivative'),
    ('Ycccccccccccccc0 * (D1 ** 14 / 87178291200', 'Y 14th derivative'),
    ('Xccccccccccccccc0 * (D1 ** 15 / 1307674368000',
     'X 15th derivative = the TRUE TOP of X FIRST ALIVE at n=30=2p'
     ' (K2802 general law 5th verification point; the second letter'
     " after V13th at n=26 whose true top is consumed at its first"
     ' alive degree)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D3 / 6227020800',
     'W 14th derivative THIRD appearance with the MIXED multiset'
     ' (1^13,3) -- D1^13 * D3'),
    ('D1 ** 12 * D2 ** 2 / 958003200',
     'W 14th derivative SECOND mixed multiset (1^12,2^2) -- the first'
     ' time a TRUE TOP derivative position carries TWO distinct mixed'
     ' multisets'),
    ('Vccccccccccccc0 * (D1 ** 12 * D5',
     'V 13th derivative FIFTH appearance (5 items; mixed multiset'
     ' (1^12,5) -- D1^12 * D5)'),
    ('D1 ** 11 * D2 * D4 / 39916800',
     'V 13th derivative SECOND mixed multiset (1^11,2,4)'),
    ('D1 ** 11 * D3 ** 2 / 79833600',
     'V 13th derivative THIRD mixed multiset (1^11,3^2)'),
    ('D1 ** 10 * D2 ** 2 * D3 / 7257600',
     'V 13th derivative FOURTH mixed multiset (1^10,2^2,3)'),
    ('D1 ** 9 * D2 ** 4 / 8709120',
     'V 13th derivative FIFTH mixed multiset (1^9,2^4)'),
    ('Ucccccccccccc0', 'U 12th derivative (SEVENTH appearance, 11 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('EK0', 'EK(c0) bare two-char letter (position 30, two-char naming'
     ' 11th application)'),
    ('Tccccccccccc0', 'T 11th derivative (9th appearance, 22 items; TRUE'
     ' top of T, first alive at n=22=2p)'),
    ('D1 ** 15', 'd1^15 exponent-15 multiset'),
    ('D28', 'D-index 28 (d28 = -e29, deepest d in the n=30 equation)'),
    ('1307674368000', 'denominator 15! (the X15th term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM30:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e30-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e30-final.txt written,', len(lines), 'lines')
