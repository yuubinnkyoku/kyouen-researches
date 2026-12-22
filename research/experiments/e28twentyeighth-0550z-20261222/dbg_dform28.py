#!/usr/bin/env python3
# Third wall for the e28 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=28 equation (multiset route,
# gen_dform(28)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=28: TWO-CHAR letter with a prime beyond EG' (EH', position
# 27 -- the SEVENTH two-char letter derivative), TWO-CHAR letter with a
# SECOND derivative beyond EF'' (EG'', position 26), TWO-CHAR letter
# with a THIRD derivative beyond EE3rd (EF3rd, position 25), EE4th
# (position 24), ED5th (position 23), EC6th (position 22), EB7th
# (position 21), TWO-CHAR letter with an EIGHTH derivative (EA8th,
# position 20 -- the FIRST two-char letter with the ^(8) superscript-
# paren display, extending the two-char paren ladder beyond EA7th),
# superscript-paren derivative displays E(9th)..W(14th), W(14th) = the
# TRUE TOP of W (deg 14, first alive at n=28=2p, K2802 general law 4th
# verification point, denominator 14! = 87178291200), V(13th) THIRD
# appearance with TWO MIXED multisets (1^12,3) and (1^11,2^2) -- the
# first time a top-derivative position carries two distinct mixed
# multisets, U(12th) FIFTH appearance (5 items), bare EI (position 28,
# two-char naming 9th application), T(11th) 7th appearance, d-exponent
# up to 14 (d1^14), D-index up to 26 (d26 = -e27), denominator up to
# 14! = 87178291200.
# The n=27 regression (published dform byte-exact) lives in the main
# script section (4); here the n=28 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e28twentyeighth.py'),
    '/home/user/work/e28kit/e28twentyeighth.py',
    'e28twentyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e28twentyeighth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](28)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D26'), items[0][:40]
assert items[-1] == 'EI0', items[-1]
assert any(it.startswith('EHc0 * D1') for it in items), 'EH-prime item missing'
assert any(it.startswith('EGcc0 * (D1 ** 2 / 2') for it in items), 'EG-2nd item missing'
assert any(it.startswith('EFccc0 * (D1 ** 3 / 6') for it in items), 'EF-3rd item missing'
assert any(it.startswith('EEcccc0 * (D1 ** 4 / 24') for it in items), 'EE-4th item missing'
assert any(it.startswith('EDccccc0 * (D1 ** 5 / 120') for it in items), 'ED-5th item missing'
assert any(it.startswith('ECcccccc0 * (D1 ** 6 / 720') for it in items), 'EC-6th item missing'
assert any(it.startswith('EBccccccc0 * (D1 ** 7 / 5040') for it in items), 'EB-7th item missing'
assert any(it.startswith('EAcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EA-8th item missing'
assert any(it.startswith('Eccccccccc0 * (D1 ** 9 / 362880') for it in items), 'E-9th item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 14 / 87178291200') for it in items), 'W-14th item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D3') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](28)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2087', lines[0]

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
    print('DBG-DFORM28:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=28 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EHc0 * D1', "EH'(c0) first alive at d1 (the SEVENTH two-char letter"
     ' WITH a prime)'),
    ('EGcc0 * (D1 ** 2 / 2', "EG''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EF'')"),
    ('EFccc0 * (D1 ** 3 / 6', 'EF 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EE3rd)'),
    ('EEcccc0 * (D1 ** 4 / 24', 'EE 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond ED4th)'),
    ('EDccccc0 * (D1 ** 5 / 120', 'ED 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EC5th)'),
    ('ECcccccc0 * (D1 ** 6 / 720', 'EC 6th derivative (two-char letter'
     ' with a SIXTH derivative beyond EB6th)'),
    ('EBccccccc0 * (D1 ** 7 / 5040', 'EB 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EA7th)'),
    ('EAcccccccc0 * (D1 ** 8 / 40320', 'EA 8th derivative (the FIRST'
     ' two-char letter with an EIGHTH derivative, superscript display'
     ' EA\u2078)'),
    ('Eccccccccc0 * (D1 ** 9 / 362880', 'E 9th derivative'),
    ('Jcccccccccc0 * (D1 ** 10 / 3628800', 'J 10th derivative'),
    ('Zccccccccccc0 * (D1 ** 11 / 39916800', 'Z 11th derivative'),
    ('Ycccccccccccc0 * (D1 ** 12 / 479001600', 'Y 12th derivative'),
    ('Xccccccccccccc0 * (D1 ** 13 / 6227020800', 'X 13th derivative'),
    ('Wcccccccccccccc0 * (D1 ** 14 / 87178291200',
     'W 14th derivative (the TRUE TOP of W, deg 14, first alive at'
     ' n=28=2p, K2802 general law 4th verification point)'),
    ('Vccccccccccccc0 * (D1 ** 12 * D3',
     'V 13th derivative THIRD appearance with the MIXED multiset'
     ' (1^12,3) -- D1^12 * D3'),
    ('D1 ** 11 * D2 ** 2 / 79833600',
     'V 13th derivative SECOND mixed multiset (1^11,2^2) -- the first'
     ' time a top-derivative position carries TWO distinct mixed'
     ' multisets'),
    ('Ucccccccccccc0', 'U 12th derivative (FIFTH appearance, 5 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('EI0', 'EI(c0) bare two-char letter (position 28, two-char naming'
     ' 9th application)'),
    ('Tccccccccccc0', 'T 11th derivative (7th appearance; TRUE top of T,'
     ' first alive at n=22=2p)'),
    ('D1 ** 14', 'd1^14 exponent-14 multiset'),
    ('D26', 'D-index 26 (d26 = -e27, deepest d in the n=28 equation)'),
    ('87178291200', 'denominator 14! (the W14th term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM28:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e28-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e28-final.txt written,', len(lines), 'lines')
