#!/usr/bin/env python3
# Third wall for the e26 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=26 equation (multiset route,
# gen_dform(26)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=26: TWO-CHAR letter with a prime beyond EE' (EF', position
# 25 -- the FIFTH two-char letter derivative), TWO-CHAR letter with
# a SECOND derivative beyond ED'' (EE'', position 24), TWO-CHAR
# letter with a THIRD derivative beyond EC3rd (ED3rd, position 23),
# TWO-CHAR letter with a FOURTH derivative beyond EB4th (EC4th,
# position 22), TWO-CHAR letter with a FIFTH derivative beyond EA5th
# (EB5th, position 21), TWO-CHAR letter with a SIXTH derivative
# (EA6th, position 20 -- the FIRST two-char letter with the
# superscript-paren ^(6) display at order 6), superscript-paren
# derivative displays E(7th)..V(13th), V(13th) = V\u207d\u00b9\u00b3\u207e
# first alive at n=26=2p (V deg 13: its TRUE TOP, second top after
# U12th; K2802 general law 3rd verification point), U(12th) THIRD
# appearance, bare EG (position 26, two-char naming 7th application),
# T(11th) 5th appearance, d-exponent up to 13 (d1^13), D-index up to
# 24 (d24 = -e25), denominator up to 13! = 6227020800.
# The n=25 regression (published dform byte-exact) lives in the main
# script section (4); here the n=26 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e26twentysixth.py'),
    '/home/user/work/e26kit/e26twentysixth.py',
    'e26twentysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e26twentysixth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](26)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D24'), items[0][:40]
assert items[-1] == 'EG0', items[-1]
assert any(it.startswith('EFc0 * D1') for it in items), 'EF-prime item missing'
assert any(it.startswith('EEcc0 * (D1 ** 2 / 2') for it in items), 'EE-2nd item missing'
assert any(it.startswith('EDccc0 * (D1 ** 3 / 6') for it in items), 'ED-3rd item missing'
assert any(it.startswith('ECcccc0 * (D1 ** 4 / 24') for it in items), 'EC-4th item missing'
assert any(it.startswith('EBccccc0 * (D1 ** 5 / 120') for it in items), 'EB-5th item missing'
assert any(it.startswith('EAcccccc0 * (D1 ** 6 / 720') for it in items), 'EA-6th item missing'
assert any(it.startswith('Eccccccc0 * (D1 ** 7 / 5040') for it in items), 'E-7th item missing'
assert any(it.startswith('Jcccccccc0 * (D1 ** 8 / 40320') for it in items), 'J-8th item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'
assert any(it.startswith('Vccccccccccccc0') for it in items), 'V-13th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](26)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2085', lines[0]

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
    print('DBG-DFORM26:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=25 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EFc0 * D1', "EF'(c0) first alive at d1 (the FIFTH two-char letter"
     ' WITH a prime)'),
    ('EEcc0 * (D1 ** 2 / 2', "EE''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond ED'')"),
    ('EDccc0 * (D1 ** 3 / 6', 'ED 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EC3rd)'),
    ('ECcccc0 * (D1 ** 4 / 24', 'EC 4th derivative (two-char letter with a'
     ' FOURTH derivative beyond EB4th)'),
    ('EBccccc0 * (D1 ** 5 / 120', 'EB 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EA5th)'),
    ('EAcccccc0 * (D1 ** 6 / 720', 'EA 6th derivative (the FIRST two-char'
     ' letter with a SIXTH derivative, superscript display EA\u2076)'),
    ('Eccccccc0 * (D1 ** 7 / 5040', 'E 7th derivative'),
    ('Jcccccccc0 * (D1 ** 8 / 40320', 'J 8th derivative'),
    ('Zccccccccc0 * (D1 ** 9 / 362880', 'Z 9th derivative'),
    ('Ycccccccccc0 * (D1 ** 10 / 3628800', 'Y 10th derivative'),
    ('Xccccccccccc0 * (D1 ** 11 / 39916800', 'X 11th derivative'),
    ('Wcccccccccccc0 * (D1 ** 12 / 479001600', 'W 12th derivative (W deg'
     ' 14: TRUE TOP W14th only at n=28=2p; W12th is a pre-top)'),
    ('Vccccccccccccc0 * (D1 ** 13 / 6227020800',
     'V 13th derivative (V deg 13: the TRUE TOP of V, first alive at'
     ' n=26=2p -- second top after U12th, K2802 general law 3rd'
     ' verification point; K2809 predicts Lambda_25 consumes it)'),
    ('Ucccccccccccc0', 'U 12th derivative (THIRD appearance; TRUE TOP'
     ' of U first alive at n=24=2p)'),
    ('EG0', 'EG(c0) bare two-char letter (position 26, 7th application)'),
    ('Tccccccccccc0', 'T 11th derivative (5th appearance; TRUE top of T,'
     ' first alive at n=22=2p)'),
    ('D1 ** 13', 'd1^13 exponent-13 multiset'),
    ('D24', 'D-index 24 (d24 = -e25, deepest d in the n=26 equation)'),
    ('6227020800', 'denominator 13! (the V13th term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM26:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e26-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e26-final.txt written,', len(lines), 'lines')
