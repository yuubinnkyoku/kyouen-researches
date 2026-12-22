#!/usr/bin/env python3
# Third wall for the e27 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=27 equation (multiset route,
# gen_dform(27)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=27: TWO-CHAR letter with a prime beyond EF' (EG', position
# 26 -- the SIXTH two-char letter derivative), TWO-CHAR letter with a
# SECOND derivative beyond EE'' (EF'', position 25), TWO-CHAR letter
# with a THIRD derivative beyond ED3rd (EE3rd, position 24), ED4th
# (position 23), EC5th (position 22), EB6th (position 21), TWO-CHAR
# letter with a SEVENTH derivative (EA7th, position 20 -- the FIRST
# two-char letter with the superscript-paren ^(7) display at order 7),
# superscript-paren derivative displays E(8th)..W(13th), W(13th) = W
# pre-top #2 (W deg 14: the TRUE TOP W14th is first alive at n=28=2p,
# K2802 general law 4th verification point), V(13th) SECOND appearance
# with the MIXED multiset (1^12,2) -- D1^12 * D2, the first mixed
# multiset at a top-derivative position (0350z smoke correction: NOT
# (1^13), which is n=26 only), U(12th) FOURTH appearance (3 items),
# bare EH (position 27, two-char naming 8th application), T(11th) 6th
# appearance, d-exponent up to 13 (d1^13), D-index up to 25
# (d25 = -e26), denominator up to 13! = 6227020800.
# The n=26 regression (published dform byte-exact) lives in the main
# script section (4); here the n=27 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e27twentyseventh.py'),
    '/home/user/work/e27kit/e27twentyseventh.py',
    'e27twentyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e27twentyseventh.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](27)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D25'), items[0][:40]
assert items[-1] == 'EH0', items[-1]
assert any(it.startswith('EGc0 * D1') for it in items), 'EG-prime item missing'
assert any(it.startswith('EFcc0 * (D1 ** 2 / 2') for it in items), 'EF-2nd item missing'
assert any(it.startswith('EEccc0 * (D1 ** 3 / 6') for it in items), 'EE-3rd item missing'
assert any(it.startswith('EDcccc0 * (D1 ** 4 / 24') for it in items), 'ED-4th item missing'
assert any(it.startswith('ECccccc0 * (D1 ** 5 / 120') for it in items), 'EC-5th item missing'
assert any(it.startswith('EBcccccc0 * (D1 ** 6 / 720') for it in items), 'EB-6th item missing'
assert any(it.startswith('EAccccccc0 * (D1 ** 7 / 5040') for it in items), 'EA-7th item missing'
assert any(it.startswith('Ecccccccc0 * (D1 ** 8 / 40320') for it in items), 'E-8th item missing'
assert any(it.startswith('Jccccccccc0 * (D1 ** 9 / 362880') for it in items), 'J-9th item missing'
assert any(it.startswith('Wccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'W-13th item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D2') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](27)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2086', lines[0]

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
    print('DBG-DFORM27:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=27 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EGc0 * D1', "EG'(c0) first alive at d1 (the SIXTH two-char letter"
     ' WITH a prime)'),
    ('EFcc0 * (D1 ** 2 / 2', "EF''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EE'')"),
    ('EEccc0 * (D1 ** 3 / 6', 'EE 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond ED3rd)'),
    ('EDcccc0 * (D1 ** 4 / 24', 'ED 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EC4th)'),
    ('ECccccc0 * (D1 ** 5 / 120', 'EC 5th derivative (two-char letter'
     ' with a FIFTH derivative beyond EB5th)'),
    ('EBcccccc0 * (D1 ** 6 / 720', 'EB 6th derivative (two-char letter'
     ' with a SIXTH derivative beyond EA6th)'),
    ('EAccccccc0 * (D1 ** 7 / 5040', 'EA 7th derivative (the FIRST'
     ' two-char letter with a SEVENTH derivative, superscript display'
     ' EA\u2077)'),
    ('Ecccccccc0 * (D1 ** 8 / 40320', 'E 8th derivative'),
    ('Jccccccccc0 * (D1 ** 9 / 362880', 'J 9th derivative'),
    ('Zcccccccccc0 * (D1 ** 10 / 3628800', 'Z 10th derivative'),
    ('Yccccccccccc0 * (D1 ** 11 / 39916800', 'Y 11th derivative'),
    ('Xcccccccccccc0 * (D1 ** 12 / 479001600', 'X 12th derivative'),
    ('Wccccccccccccc0 * (D1 ** 13 / 6227020800',
     'W 13th derivative (W deg 14: pre-top #2, the TRUE TOP W14th is'
     ' first alive at n=28=2p, K2802 general law 4th verification'
     ' point)'),
    ('Vccccccccccccc0 * (D1 ** 12 * D2',
     'V 13th derivative SECOND appearance with the MIXED multiset'
     ' (1^12,2) -- D1^12 * D2, the first mixed multiset at a'
     ' top-derivative position (0350z smoke correction: NOT (1^13),'
     ' which is n=26 only)'),
    ('Ucccccccccccc0', 'U 12th derivative (FOURTH appearance, 3 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('EH0', 'EH(c0) bare two-char letter (position 27, 8th application)'),
    ('Tccccccccccc0', 'T 11th derivative (6th appearance; TRUE top of T,'
     ' first alive at n=22=2p)'),
    ('D1 ** 13', 'd1^13 exponent-13 multiset'),
    ('D25', 'D-index 25 (d25 = -e26, deepest d in the n=27 equation)'),
    ('6227020800', 'denominator 13! (the W13th term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM27:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e27-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e27-final.txt written,', len(lines), 'lines')
