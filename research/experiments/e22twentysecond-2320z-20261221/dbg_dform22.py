#!/usr/bin/env python3
# Third wall for the e22 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=22 equation (multiset route,
# gen_dform(22)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=22: TWO-CHAR letter with a SECOND derivative (EA'', position
# 20), TWO-CHAR letter with a prime beyond EA' (EB', position 21), bare
# EC (position 22, two-char naming 3rd application), U(10th)
# highest-derivative display (n=22 is the LAST order that gives U a new
# derivative), T(10th) 2nd appearance, S(10th) 3rd appearance,
# d-exponent up to 10 (d1^10), D-index up to 20, denominator up to
# 10! = 3628800.
# The n=21 regression (published dform byte-exact) lives in the main
# script section (4); here the n=22 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e22twentysecond.py'),
    '/home/user/work/e22kit/e22twentysecond.py',
    'e22twentysecond.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e22twentysecond.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](22)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * '), items[0][:40]
assert items[-1] == 'EC0', items[-1]
assert any(it.startswith('EBc0 * D1') for it in items), 'EB-prime item missing'
assert any(it.startswith('EAcc0 * (') for it in items), 'EA-2nd item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](22)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2081', lines[0]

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
    ('EBc0 * D1', "EB'(c0) first alive at d1 (two-char letter WITH a prime)"),
    ('EAcc0 * (D1 ** 2 / 2', "EA''(c0) first alive at d1^2/2 (two-char letter"
     ' with a SECOND derivative)'),
    ('EC0', 'EC(c0) bare two-char letter (position 22)'),
    ('Ucccccccccc0', 'U 10th derivative (highest alive at n=22; NOT the'
     ' top: U deg 12, top U12th arrives at n=24=2p)'),
    ('Tccccccccccc0', 'T 11th derivative (TRUE top of T, first alive at'
     ' n=22=2p; corrects the K2800 prose)'),
    ('Tcccccccccc0', 'T 10th derivative (2nd appearance)'),
    ('D1 ** 10', 'd1^10 exponent-10 multiset'),
    ('D20', 'D-index 20 (d20 = -e21, deepest d in the n=22 equation)'),
    ('3628800', 'denominator 10!'),
    ('39916800', 'denominator 11! (the T11th top-derivative term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM22:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e22-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e22-final.txt written,', len(lines), 'lines')
