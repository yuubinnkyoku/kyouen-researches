# Third wall for the e35 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=35 equation (multiset route,
# gen_dform(35)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=35: TWO-CHAR letter with a prime beyond EN' (EO', position
# 34 -- the FOURTEENTH two-char letter derivative), TWO-CHAR letter
# with a SECOND derivative beyond EM'' (EN'', position 33), EM3rd (32),
# EL4th (31), EK5th (30), EJ6th (29), EI7th (28), EH8th (27), EG9th
# (26), EF10th (25), EE11th (24), ED12th (23), EC13th (22), EB14th
# (21), TWO-CHAR letter with a FIFTEENTH derivative (EA15th, position
# 20 -- the FIRST two-char letter with the ^(15) superscript-paren
# display, a new record), superscript-paren derivative displays
# E(16th)..J(17th), J(17th) first alive (the top non-Z term), Z(17th)
# SECOND appearance (1 item: (1^16,2) -- the FIRST non-first-alive
# consumption of the Z TRUE TOP, which was FIRST ALIVE at n=34=2p),
# Y(16th) FOURTH appearance (3 items: (1^15,4),(1^14,2,3),(1^13,2^3)),
# X(15th) SIXTH appearance (7 items: (1^14,6),(1^13,2,5),(1^13,3,4),
# (1^12,2^2,4),(1^12,2,3^2),(1^11,2^3,3),(1^10,2^5)), W(14th) EIGHTH
# appearance (15 items), V(13th) TENTH appearance (30 items), U(12th)
# TWELFTH appearance (56 items), T(11th) 14th (99), S(10th) 16th (164),
# R(9th) 18th (252), Q(8th) 20th (352), bare EP (position 35, two-char
# naming 16th application), d-exponent up to 17 (d1^17), D-index up to
# 33 (d33 = -e34), denominator up to 17! = 355687428096000.
# The n=34 regression (published dform byte-exact) lives in the main
# script section (4); here the n=35 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e35thirtyfifth.py'),
    '/home/user/work/e35kit/e35thirtyfifth.py',
    'e35thirtyfifth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e35thirtyfifth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](35)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D33'), items[0][:40]
assert items[-1] == 'EP0', items[-1]
assert any(it.startswith('EOc0 * D1') for it in items), 'EO-prime item missing'
assert any(it.startswith('ENcc0 * (D1 ** 2 / 2') for it in items), 'EN-2nd item missing'
assert any(it.startswith('EMccc0 * (D1 ** 3 / 6') for it in items), 'EM-3rd item missing'
assert any(it.startswith('ELcccc0 * (D1 ** 4 / 24') for it in items), 'EL-4th item missing'
assert any(it.startswith('EKccccc0 * (D1 ** 5 / 120') for it in items), 'EK-5th item missing'
assert any(it.startswith('EJcccccc0 * (D1 ** 6 / 720') for it in items), 'EJ-6th item missing'
assert any(it.startswith('EIccccccc0 * (D1 ** 7 / 5040') for it in items), 'EI-7th item missing'
assert any(it.startswith('EHcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EH-8th item missing'
assert any(it.startswith('EGccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EG-9th item missing'
assert any(it.startswith('EFcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EF-10th item missing'
assert any(it.startswith('EEccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EE-11th item missing'
assert any(it.startswith('EDcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'ED-12th item missing'
assert any(it.startswith('ECccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'EC-13th item missing'
assert any(it.startswith('EBcccccccccccccc0 * (D1 ** 14 / 87178291200') for it in items), 'EB-14th item missing'
assert any(it.startswith('EAccccccccccccccc0 * (D1 ** 15 / 1307674368000') for it in items), 'EA-15th item missing'
assert any(it.startswith('Jccccccccccccccccc0 * (D1 ** 17 / 355687428096000') for it in items), 'J-17th first-alive item missing'
assert any(it.startswith('Zccccccccccccccccc0 * (D1 ** 16 * D2') for it in items), 'Z-17th SECOND-time item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D4') for it in items), 'Y-16th FOURTH-time item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D6') for it in items), 'X-15th SIXTH-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D8') for it in items), 'W-14th mixed-multiset item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D10') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](35)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2084', lines[0]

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
    print('DBG-DFORM35:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=35 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EOc0 * D1', "EO'(c0) first alive at d1 (the FOURTEENTH two-char"
     ' letter WITH a prime)'),
    ('ENcc0 * (D1 ** 2 / 2', "EN''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EM'')"),
    ('EMccc0 * (D1 ** 3 / 6', 'EM 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EL3rd)'),
    ('ELcccc0 * (D1 ** 4 / 24', 'EL 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EM3rd)'),
    ('EKccccc0 * (D1 ** 5 / 120', 'EK 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EL4th)'),
    ('EJcccccc0 * (D1 ** 6 / 720', 'EJ 6th derivative (two-char letter with'
     ' a SIXTH derivative beyond EK5th)'),
    ('EIccccccc0 * (D1 ** 7 / 5040', 'EI 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EJ6th)'),
    ('EHcccccccc0 * (D1 ** 8 / 40320', 'EH 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EI7th)'),
    ('EGccccccccc0 * (D1 ** 9 / 362880', 'EG 9th derivative (two-char'
     ' letter with a NINTH derivative beyond EH8th)'),
    ('EFcccccccccc0 * (D1 ** 10 / 3628800', 'EF 10th derivative (the'
     ' FIFTH two-char letter with a TENTH derivative)'),
    ('EEccccccccccc0 * (D1 ** 11 / 39916800', 'EE 11th derivative (the'
     ' FIFTH two-char letter with an ELEVENTH derivative)'),
    ('EDcccccccccccc0 * (D1 ** 12 / 479001600', 'ED 12th derivative (the'
     ' FOURTH two-char letter with a TWELFTH derivative)'),
    ('ECccccccccccccc0 * (D1 ** 13 / 6227020800', 'EC 13th derivative (the'
     ' THIRD two-char letter with a THIRTEENTH derivative)'),
    ('EBcccccccccccccc0 * (D1 ** 14 / 87178291200', 'EB 14th derivative'
     ' (the SECOND two-char letter with a FOURTEENTH derivative)'),
    ('EAccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'EA 15th derivative'
     ' (the FIRST two-char letter with a FIFTEENTH derivative, a new'
     ' record)'),
    ('Jccccccccccccccccc0 * (D1 ** 17 / 355687428096000', 'J 17th'
     ' derivative FIRST ALIVE (the top non-Z term of the n=35'
     ' equation, denominator 17!)'),
    ('Zccccccccccccccccc0 * (D1 ** 16 * D2', 'Z 17th derivative SECOND'
     ' appearance with the multiset (1^16,2) -- the FIRST'
     ' non-first-alive consumption of the Z TRUE TOP (first alive at'
     ' n=34=2p)'),
    ('20922789888000', 'denominator 16! (the Z17th 2nd-time term)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D4',
     'Y 16th derivative FOURTH appearance with the multiset (1^15,4)'),
    ('D1 ** 14 * D2 * D3',
     'Y 16th derivative SECOND multiset (1^14,2,3)'),
    ('D1 ** 13 * D2 ** 3',
     'Y 16th derivative THIRD multiset (1^13,2^3)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D6',
     'X 15th derivative SIXTH appearance with the multiset (1^14,6)'),
    ('D1 ** 13 * D2 * D5',
     'X 15th derivative SECOND multiset (1^13,2,5)'),
    ('D1 ** 13 * D3 * D4',
     'X 15th derivative THIRD multiset (1^13,3,4)'),
    ('D1 ** 12 * D2 ** 2 * D4',
     'X 15th derivative FOURTH multiset (1^12,2^2,4)'),
    ('D1 ** 12 * D2 * D3 ** 2',
     'X 15th derivative FIFTH multiset (1^12,2,3^2)'),
    ('D1 ** 11 * D2 ** 3 * D3',
     'X 15th derivative SIXTH multiset (1^11,2^3,3)'),
    ('D1 ** 10 * D2 ** 5',
     'X 15th derivative SEVENTH multiset (1^10,2^5)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D8',
     'W 14th derivative EIGHTH appearance with the multiset (1^13,8)'),
    ('D1 ** 12 * D2 * D7',
     'W 14th derivative SECOND multiset (1^12,2,7)'),
    ('D1 ** 12 * D3 * D6',
     'W 14th derivative THIRD multiset (1^12,3,6)'),
    ('D1 ** 12 * D4 * D5',
     'W 14th derivative FOURTH multiset (1^12,4,5)'),
    ('D1 ** 11 * D2 ** 2 * D6',
     'W 14th derivative FIFTH multiset (1^11,2^2,6)'),
    ('D1 ** 11 * D2 * D3 * D5',
     'W 14th derivative SIXTH multiset (1^11,2,3,5)'),
    ('D1 ** 11 * D2 * D4 ** 2',
     'W 14th derivative SEVENTH multiset (1^11,2,4^2)'),
    ('D1 ** 11 * D3 ** 2 * D4',
     'W 14th derivative EIGHTH multiset (1^11,3^2,4)'),
    ('D1 ** 10 * D2 ** 3 * D5',
     'W 14th derivative NINTH multiset (1^10,2^3,5)'),
    ('D1 ** 10 * D2 ** 2 * D3 * D4',
     'W 14th derivative TENTH multiset (1^10,2^2,3,4)'),
    ('D1 ** 10 * D2 * D3 ** 3',
     'W 14th derivative ELEVENTH multiset (1^10,2,3^3)'),
    ('D1 ** 9 * D2 ** 4 * D4',
     'W 14th derivative TWELFTH multiset (1^9,2^4,4)'),
    ('D1 ** 9 * D2 ** 3 * D3 ** 2',
     'W 14th derivative THIRTEENTH multiset (1^9,2^3,3^2)'),
    ('D1 ** 8 * D2 ** 5 * D3',
     'W 14th derivative FOURTEENTH multiset (1^8,2^5,3)'),
    ('D1 ** 7 * D2 ** 7',
     'W 14th derivative FIFTEENTH multiset (1^7,2^7)'),
    ('Vccccccccccccc0 * (D1 ** 12 * D10',
     'V 13th derivative TENTH appearance (30 items; multiset (1^12,10))'),
    ('Ucccccccccccc0', 'U 12th derivative (TWELFTH appearance, 56 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('EP0', 'EP(c0) bare two-char letter (position 35, two-char naming'
     ' 16th application)'),
    ('Tccccccccccc0', 'T 11th derivative (14th appearance, 99 items; TRUE'
     ' top of T, first alive at n=22=2p)'),
    ('D1 ** 17', 'd1^17 exponent-17 multiset (the J17th first-alive term)'),
    ('D33', 'D-index 33 (d33 = -e34, deepest d in the n=35 equation)'),
    ('355687428096000', 'denominator 17! (the J17th first-alive term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM35:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e35-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e35-final.txt written,', len(lines), 'lines')
