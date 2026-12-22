#!/usr/bin/env python3
# Third wall for the e24 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=24 equation (multiset route,
# gen_dform(24)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=24: TWO-CHAR letter with a prime beyond EC' (ED', position
# 23), TWO-CHAR letter with a SECOND derivative beyond EB'' (EC'',
# position 22), TWO-CHAR letter with a THIRD derivative beyond EA3rd
# (EB3rd, position 21), TWO-CHAR letter with a FOURTH derivative (EA4th,
# position 20 -- the first two-char letter with the E\u2057 prime
# display), superscript-paren derivative displays E(5th)..V(11th), the
# TRUE TOP of U: U(12th) = U\u207d\u00b9\u00b2\u207e first alive at
# n=24=2p (the K2802 general law verified at its first two-char-order
# test point; highest derivative ever displayed in a D-form so far),
# bare EE (position 24, two-char naming 5th application), T(11th) 3rd
# appearance, d-exponent up to 12 (d1^12), D-index up to 22 (d22 =
# -e23), denominator up to 12! = 479001600.
# The n=23 regression (published dform byte-exact) lives in the main
# script section (4); here the n=24 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e24twentyfourth.py'),
    '/home/user/work/e24kit/e24twentyfourth.py',
    'e24twentyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e24twentyfourth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](24)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D22'), items[0][:40]
assert items[-1] == 'EE0', items[-1]
assert any(it.startswith('EDc0 * D1') for it in items), 'ED-prime item missing'
assert any(it.startswith('ECcc0 * (D1 ** 2 / 2') for it in items), 'EC-2nd item missing'
assert any(it.startswith('EBccc0 * (D1 ** 3 / 6') for it in items), 'EB-3rd item missing'
assert any(it.startswith('EAcccc0 * (D1 ** 4 / 24') for it in items), 'EA-4th item missing'
assert any(it.startswith('Eccccc0 * (D1 ** 5 / 120') for it in items), 'E-5th item missing'
assert any(it.startswith('Jcccccc0 * (D1 ** 6 / 720') for it in items), 'J-6th item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](24)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2083', lines[0]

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
    print('DBG-DFORM24:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=24 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EDc0 * D1', "ED'(c0) first alive at d1 (the THIRD two-char letter"
     ' WITH a prime)'),
    ('ECcc0 * (D1 ** 2 / 2', "EC''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EB'')"),
    ('EBccc0 * (D1 ** 3 / 6', 'EB 3rd derivative (the FIRST two-char letter'
     ' with a THIRD derivative beyond EA3rd)'),
    ('EAcccc0 * (D1 ** 4 / 24', 'EA 4th derivative (the FIRST two-char'
     ' letter with the E\u2057 prime display)'),
    ('Eccccc0 * (D1 ** 5 / 120', 'E 5th derivative (superscript-paren'
     ' display E\u2075)'),
    ('Jcccccc0 * (D1 ** 6 / 720', 'J 6th derivative'),
    ('Zccccccc0 * (D1 ** 7 / 5040', 'Z 7th derivative'),
    ('Ycccccccc0 * (D1 ** 8 / 40320', 'Y 8th derivative'),
    ('Xccccccccc0 * (D1 ** 9 / 362880', 'X 9th derivative'),
    ('Wcccccccccc0 * (D1 ** 10 / 3628800', 'W 10th derivative'),
    ('Vccccccccccc0 * (D1 ** 11 / 39916800', 'V 11th derivative'),
    ('Ucccccccccccc0 * (D1 ** 12 / 479001600',
     'U 12th derivative (TRUE TOP of U, first alive at n=24=2p -- the'
     ' K2802 general law verified at its first two-char-order test'
     " point; the highest derivative ever displayed in a D-form)"),
    ('EE0', 'EE(c0) bare two-char letter (position 24, 5th application)'),
    ('Tccccccccccc0', 'T 11th derivative (3rd appearance; TRUE top of T,'
     ' first alive at n=22=2p)'),
    ('D1 ** 12', 'd1^12 exponent-12 multiset'),
    ('D22', 'D-index 22 (d22 = -e23, deepest d in the n=24 equation)'),
    ('479001600', 'denominator 12! (the U12th TRUE-TOP term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM24:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e24-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e24-final.txt written,', len(lines), 'lines')
