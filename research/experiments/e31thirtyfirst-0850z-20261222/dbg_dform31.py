#!/usr/bin/env python3
# Third wall for the e31 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=31 equation (multiset route,
# gen_dform(31)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=31: TWO-CHAR letter with a prime beyond EJ' (EK', position
# 30 -- the TENTH two-char letter derivative), TWO-CHAR letter with a
# SECOND derivative beyond EI'' (EJ'', position 29), EI3rd (28),
# EH4th (27), EG5th (26), EF6th (25), EE7th (24), ED8th (23),
# EC9th (22), EB10th (21), TWO-CHAR letter with an ELEVENTH
# derivative (EA11th, position 20 -- the FIRST two-char letter with
# the ^(11) superscript-paren display), superscript-paren derivative
# displays E(12th)..Y(15th), Y(15th) = pre-top #4 (the TRUE TOP
# Y16th is FIRST ALIVE at n=32=2p -- K2802 general law 6th
# verification point, 16! = 20922789888000), X(15th) SECOND
# appearance with the multiset (1^14,2) -- the first NON-first-alive
# consumption of X (the TRUE TOP X15th was first alive at n=30=2p),
# W(14th) FOURTH appearance (3 items), V(13th) SIXTH appearance
# (7 items), U(12th) EIGHTH appearance (15 items), T(11th) 10th
# (30), S(10th) 12th (55), R(9th) 14th (94), Q(8th) 16th (146),
# bare EL (position 31, two-char naming 12th application), d-exponent
# up to 15 (d1^15), D-index up to 29 (d29 = -e30), denominator up to
# 15! = 1307674368000.
# The n=30 regression (published dform byte-exact) lives in the main
# script section (4); here the n=31 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e31thirtyfirst.py'),
    '/home/user/work/e31kit/e31thirtyfirst.py',
    'e31thirtyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e31thirtyfirst.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](31)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D29'), items[0][:40]
assert items[-1] == 'EL0', items[-1]
assert any(it.startswith('EKc0 * D1') for it in items), 'EK-prime item missing'
assert any(it.startswith('EJcc0 * (D1 ** 2 / 2') for it in items), 'EJ-2nd item missing'
assert any(it.startswith('EIccc0 * (D1 ** 3 / 6') for it in items), 'EI-3rd item missing'
assert any(it.startswith('EHcccc0 * (D1 ** 4 / 24') for it in items), 'EH-4th item missing'
assert any(it.startswith('EGccccc0 * (D1 ** 5 / 120') for it in items), 'EG-5th item missing'
assert any(it.startswith('EFcccccc0 * (D1 ** 6 / 720') for it in items), 'EF-6th item missing'
assert any(it.startswith('EEccccccc0 * (D1 ** 7 / 5040') for it in items), 'EE-7th item missing'
assert any(it.startswith('EDcccccccc0 * (D1 ** 8 / 40320') for it in items), 'ED-8th item missing'
assert any(it.startswith('ECccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EC-9th item missing'
assert any(it.startswith('EBcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EB-10th item missing'
assert any(it.startswith('EAccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EA-11th item missing'
assert any(it.startswith('Yccccccccccccccc0 * (D1 ** 15 / 1307674368000') for it in items), 'Y-15th pre-top item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D2') for it in items), 'X-15th SECOND-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D4') for it in items), 'W-14th mixed-multiset item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D6') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](31)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2080', lines[0]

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
    print('DBG-DFORM31:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=31 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EKc0 * D1', "EK'(c0) first alive at d1 (the TENTH two-char letter"
     ' WITH a prime)'),
    ('EJcc0 * (D1 ** 2 / 2', "EJ''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EI'')"),
    ('EIccc0 * (D1 ** 3 / 6', 'EI 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EH3rd)'),
    ('EHcccc0 * (D1 ** 4 / 24', 'EH 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EG4th)'),
    ('EGccccc0 * (D1 ** 5 / 120', 'EG 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EF5th)'),
    ('EFcccccc0 * (D1 ** 6 / 720', 'EF 6th derivative (two-char letter with'
     ' a SIXTH derivative beyond EE6th)'),
    ('EEccccccc0 * (D1 ** 7 / 5040', 'EE 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond ED7th)'),
    ('EDcccccccc0 * (D1 ** 8 / 40320', 'ED 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EC8th)'),
    ('ECccccccccc0 * (D1 ** 9 / 362880', 'EC 9th derivative (two-char letter'
     ' with a NINTH derivative beyond EB9th)'),
    ('EBcccccccccc0 * (D1 ** 10 / 3628800', 'EB 10th derivative (the SECOND'
     ' two-char letter with a TENTH derivative)'),
    ('EAccccccccccc0 * (D1 ** 11 / 39916800', 'EA 11th derivative (the FIRST'
     ' two-char letter with an ELEVENTH derivative, superscript display'
     ' EA\u207d\u00b9\u00b9\u207e)'),
    ('Ecccccccccccc0 * (D1 ** 12 / 479001600', 'E 12th derivative'),
    ('Jccccccccccccc0 * (D1 ** 13 / 6227020800', 'J 13th derivative'),
    ('Zcccccccccccccc0 * (D1 ** 14 / 87178291200', 'Z 14th derivative'),
    ('Yccccccccccccccc0 * (D1 ** 15 / 1307674368000',
     'Y 15th derivative = pre-top #4 (the TRUE TOP Y16th is FIRST ALIVE'
     ' at n=32=2p -- K2802 general law 6th verification point)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D2',
     'X 15th derivative SECOND appearance with the multiset (1^14,2)'
     ' -- the first NON-first-alive consumption of X (the TRUE TOP'
     ' X15th was first alive at n=30=2p)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D4 / 6227020800',
     'W 14th derivative FOURTH appearance with the multiset (1^13,4)'),
    ('D1 ** 12 * D2 * D3 / 479001600',
     'W 14th derivative SECOND multiset (1^12,2,3)'),
    ('D1 ** 11 * D2 ** 3 / 239500800',
     'W 14th derivative THIRD multiset (1^11,2^3)'),
    ('Vccccccccccccc0 * (D1 ** 12 * D6',
     'V 13th derivative SIXTH appearance (7 items; multiset (1^12,6))'),
    ('D1 ** 11 * D2 * D5 / 39916800',
     'V 13th derivative SECOND multiset (1^11,2,5)'),
    ('D1 ** 11 * D3 * D4 / 39916800',
     'V 13th derivative THIRD multiset (1^11,3,4)'),
    ('Ucccccccccccc0', 'U 12th derivative (EIGHTH appearance, 15 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('EL0', 'EL(c0) bare two-char letter (position 31, two-char naming'
     ' 12th application)'),
    ('Tccccccccccc0', 'T 11th derivative (10th appearance, 30 items; TRUE'
     ' top of T, first alive at n=22=2p)'),
    ('D1 ** 15', 'd1^15 exponent-15 multiset'),
    ('D29', 'D-index 29 (d29 = -e30, deepest d in the n=31 equation)'),
    ('1307674368000', 'denominator 15! (the Y15th term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM31:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e31-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e31-final.txt written,', len(lines), 'lines')
