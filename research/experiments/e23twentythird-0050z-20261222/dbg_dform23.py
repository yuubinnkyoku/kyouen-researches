#!/usr/bin/env python3
# Third wall for the e23 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=23 equation (multiset route,
# gen_dform(23)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=23: TWO-CHAR letter with a prime beyond EB' (EC', position
# 22), TWO-CHAR letter with a SECOND derivative beyond EA'' (EB'',
# position 21), TWO-CHAR letter with a THIRD derivative (EA''', position
# 20), first QUADRUPLE-prime display (E(4th), position 19), first
# parenthesized-superscript ^(5) display (J(5th), position 18), bare ED
# (position 23, two-char naming 4th application), U(11th)
# highest-derivative display (n=23 is STILL not U's top: U deg 12, the
# top U(12th) arrives at n=24=2p), T(11th) 2nd appearance (the TRUE top
# of T, first alive at n=22=2p), U(10th) 2nd appearance, T(10th) 3rd,
# S(10th) 4th appearance, d-exponent up to 11 (d1^11), D-index up to 21,
# denominator up to 11! = 39916800.
# The n=22 regression (published dform byte-exact) lives in the main
# script section (4); here the n=23 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e23twentythird.py'),
    '/home/user/work/e23kit/e23twentythird.py',
    'e23twentythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e23twentythird.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](23)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * '), items[0][:40]
assert items[-1] == 'ED0', items[-1]
assert any(it.startswith('ECc0 * D1') for it in items), 'EC-prime item missing'
assert any(it.startswith('EBcc0 * (D1 ** 2 / 2') for it in items), 'EB-2nd item missing'
assert any(it.startswith('EAccc0 * (D1 ** 3 / 6') for it in items), 'EA-3rd item missing'
assert any(it.startswith('Ecccc0 * (D1 ** 4 / 24') for it in items), 'E-4th item missing'
assert any(it.startswith('Jccccc0 * (D1 ** 5 / 120') for it in items), 'J-5th item missing'
assert any(it.startswith('Uccccccccccc0') for it in items), 'U-11th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](23)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2082', lines[0]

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
    print('DBG-DFORM22:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=22 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('ECc0 * D1', "EC'(c0) first alive at d1 (two-char letter WITH a prime,"
     ' beyond the EB-prime letter)'),
    ('EBcc0 * (D1 ** 2 / 2', "EB''(c0) first alive at d1^2/2 (two-char"
     ' letter with a SECOND derivative, beyond EA'')'),
    ('EAccc0 * (D1 ** 3 / 6', "EA'''(c0) first alive at d1^3/6 (two-char"
     ' letter with a THIRD derivative)'),
    ('Ecccc0 * (D1 ** 4 / 24', 'E(4th)(c0) first alive at d1^4/24 (first'
     ' QUADRUPLE-prime display)'),
    ('Jccccc0 * (D1 ** 5 / 120', 'J(5th)(c0) first alive at d1^5/120 (first'
     ' parenthesized-superscript ^(5) display)'),
    ('ED0', 'ED(c0) bare two-char letter (position 23, 4th application)'),
    ('Uccccccccccc0', 'U 11th derivative (highest alive at n=23; STILL not'
     ' the top: U deg 12, top U12th arrives at n=24=2p)'),
    ('Tccccccccccc0', 'T 11th derivative (TRUE top of T, first alive at'
     ' n=22=2p; 2nd appearance here)'),
    ('Ucccccccccc0', 'U 10th derivative (2nd appearance)'),
    ('Tcccccccccc0', 'T 10th derivative (3rd appearance)'),
    ('D1 ** 11', 'd1^11 exponent-11 multiset'),
    ('D21', 'D-index 21 (d21 = -e22, deepest d in the n=23 equation)'),
    ('39916800', 'denominator 11! (the U11th highest-alive term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM23:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e23-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e23-final.txt written,', len(lines), 'lines')
