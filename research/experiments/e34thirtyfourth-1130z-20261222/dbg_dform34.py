# Third wall for the e34 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=34 equation (multiset route,
# gen_dform(34)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=34: TWO-CHAR letter with a prime beyond EM' (EN', position
# 33 -- the THIRTEENTH two-char letter derivative), TWO-CHAR letter
# with a SECOND derivative beyond EL'' (EM'', position 32), EL3rd (31),
# EK4th (30), EJ5th (29), EI6th (28), EH7th (27), EG8th (26), EF9th
# (25), EE10th (24), ED11th (23), EC12th (22), EB13th (21), TWO-CHAR
# letter with a FOURTEENTH derivative (EA14th, position 20 -- the
# FIRST two-char letter with the ^(14) superscript-paren display, a
# new record), superscript-paren derivative displays E(15th)..Z(17th),
# Z(17th) = the TRUE TOP FIRST ALIVE at n=34=2p (the K2802 general
# law 7th verification point, denominator 17! = 355687428096000 -- the
# fourth TRUE TOP letter consumed at its first-alive order), Y(16th)
# THIRD appearance (2 items: (1^15,3),(1^14,2^2) -- the third
# non-first-alive consumption of a TRUE TOP letter), X(15th) FIFTH
# appearance (5 items: (1^14,5),(1^13,2,4),(1^13,3^2),(1^12,2^2,3),
# (1^11,2^4)), W(14th) SEVENTH appearance (11 items), V(13th) NINTH
# appearance (22 items), U(12th) ELEVENTH appearance (42 items),
# T(11th) 13th (76), S(10th) 15th (128), R(9th) 17th (201), Q(8th)
# 19th (288), bare EO (position 34, two-char naming 15th application),
# d-exponent up to 17 (d1^17), D-index up to 32 (d32 = -e33),
# denominator up to 17! = 355687428096000.
# The n=33 regression (published dform byte-exact) lives in the main
# script section (4); here the n=34 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e34thirtyfourth.py'),
    '/home/user/work/e34kit/e34thirtyfourth.py',
    'e34thirtyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e34thirtyfourth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](34)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D32'), items[0][:40]
assert items[-1] == 'EO0', items[-1]
assert any(it.startswith('ENc0 * D1') for it in items), 'EN-prime item missing'
assert any(it.startswith('EMcc0 * (D1 ** 2 / 2') for it in items), 'EM-2nd item missing'
assert any(it.startswith('ELccc0 * (D1 ** 3 / 6') for it in items), 'EL-3rd item missing'
assert any(it.startswith('EKcccc0 * (D1 ** 4 / 24') for it in items), 'EK-4th item missing'
assert any(it.startswith('EJccccc0 * (D1 ** 5 / 120') for it in items), 'EJ-5th item missing'
assert any(it.startswith('EIcccccc0 * (D1 ** 6 / 720') for it in items), 'EI-6th item missing'
assert any(it.startswith('EHccccccc0 * (D1 ** 7 / 5040') for it in items), 'EH-7th item missing'
assert any(it.startswith('EGcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EG-8th item missing'
assert any(it.startswith('EFccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EF-9th item missing'
assert any(it.startswith('EEcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EE-10th item missing'
assert any(it.startswith('EDccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'ED-11th item missing'
assert any(it.startswith('ECcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'EC-12th item missing'
assert any(it.startswith('EBccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'EB-13th item missing'
assert any(it.startswith('EAcccccccccccccc0 * (D1 ** 14 / 87178291200') for it in items), 'EA-14th item missing'
assert any(it.startswith('Zccccccccccccccccc0 * (D1 ** 17 / 355687428096000') for it in items), 'Z-17th TRUE-TOP item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D3') for it in items), 'Y-16th THIRD-time item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D5') for it in items), 'X-15th FIFTH-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D7') for it in items), 'W-14th mixed-multiset item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D9') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](34)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2083', lines[0]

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
    print('DBG-DFORM34:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=34 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('ENc0 * D1', "EN'(c0) first alive at d1 (the THIRTEENTH two-char"
     ' letter WITH a prime)'),
    ('EMcc0 * (D1 ** 2 / 2', "EM''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EL'')"),
    ('ELccc0 * (D1 ** 3 / 6', 'EL 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EK3rd)'),
    ('EKcccc0 * (D1 ** 4 / 24', 'EK 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EL3rd)'),
    ('EJccccc0 * (D1 ** 5 / 120', 'EJ 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EK4th)'),
    ('EIcccccc0 * (D1 ** 6 / 720', 'EI 6th derivative (two-char letter with'
     ' a SIXTH derivative beyond EJ5th)'),
    ('EHccccccc0 * (D1 ** 7 / 5040', 'EH 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EI6th)'),
    ('EGcccccccc0 * (D1 ** 8 / 40320', 'EG 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EH7th)'),
    ('EFccccccccc0 * (D1 ** 9 / 362880', 'EF 9th derivative (two-char'
     ' letter with a NINTH derivative beyond EG8th)'),
    ('EEcccccccccc0 * (D1 ** 10 / 3628800', 'EE 10th derivative (the'
     ' FOURTH two-char letter with a TENTH derivative)'),
    ('EDccccccccccc0 * (D1 ** 11 / 39916800', 'ED 11th derivative (the'
     ' FOURTH two-char letter with an ELEVENTH derivative)'),
    ('ECcccccccccccc0 * (D1 ** 12 / 479001600', 'EC 12th derivative (the'
     ' THIRD two-char letter with a TWELFTH derivative)'),
    ('EBccccccccccccc0 * (D1 ** 13 / 6227020800', 'EB 13th derivative (the'
     ' SECOND two-char letter with a THIRTEENTH derivative)'),
    ('EAcccccccccccccc0 * (D1 ** 14 / 87178291200', 'EA 14th derivative'
     ' (the FIRST two-char letter with a FOURTEENTH derivative,'
     ' superscript display EA\u207d\u00b9\u2074\u207e, a new record)'),
    ('Eccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'E 15th derivative'),
    ('Jcccccccccccccccc0 * (D1 ** 16 / 20922789888000', 'J 16th derivative'),
    ('Zccccccccccccccccc0 * (D1 ** 17 / 355687428096000',
     'Z 17th derivative = the TRUE TOP FIRST ALIVE at n=34=2p (the'
     ' K2802 general law 7th verification point, denominator'
     ' 17! = 355687428096000; the fourth TRUE TOP letter consumed at'
     ' its first-alive order)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D3',
     'Y 16th derivative THIRD appearance with the multiset (1^15,3)'
     ' (the TRUE TOP Y16th was first alive at n=32=2p; the third'
     ' non-first-alive consumption of a TRUE TOP letter)'),
    ('D1 ** 14 * D2 ** 2',
     'Y 16th derivative SECOND multiset (1^14,2^2)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D5',
     'X 15th derivative FIFTH appearance with the multiset (1^14,5)'),
    ('D1 ** 13 * D2 * D4',
     'X 15th derivative SECOND multiset (1^13,2,4)'),
    ('D1 ** 13 * D3 ** 2',
     'X 15th derivative THIRD multiset (1^13,3^2)'),
    ('D1 ** 12 * D2 ** 2 * D3',
     'X 15th derivative FOURTH multiset (1^12,2^2,3)'),
    ('D1 ** 11 * D2 ** 4',
     'X 15th derivative FIFTH multiset (1^11,2^4)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D7',
     'W 14th derivative SEVENTH appearance with the multiset (1^13,7)'),
    ('D1 ** 12 * D2 * D6',
     'W 14th derivative SECOND multiset (1^12,2,6)'),
    ('D1 ** 12 * D3 * D5',
     'W 14th derivative THIRD multiset (1^12,3,5)'),
    ('D1 ** 12 * D4 ** 2',
     'W 14th derivative FOURTH multiset (1^12,4^2)'),
    ('D1 ** 11 * D2 ** 2 * D5',
     'W 14th derivative FIFTH multiset (1^11,2^2,5)'),
    ('D1 ** 11 * D2 * D3 * D4',
     'W 14th derivative SIXTH multiset (1^11,2,3,4)'),
    ('D1 ** 11 * D3 ** 3',
     'W 14th derivative SEVENTH multiset (1^11,3^3)'),
    ('D1 ** 10 * D2 ** 3 * D4',
     'W 14th derivative EIGHTH multiset (1^10,2^3,4)'),
    ('D1 ** 10 * D2 ** 2 * D3 ** 2',
     'W 14th derivative NINTH multiset (1^10,2^2,3^2)'),
    ('D1 ** 9 * D2 ** 4 * D3',
     'W 14th derivative TENTH multiset (1^9,2^4,3)'),
    ('D1 ** 8 * D2 ** 6',
     'W 14th derivative ELEVENTH multiset (1^8,2^6)'),
    ('Vccccccccccccc0 * (D1 ** 12 * D9',
     'V 13th derivative NINTH appearance (22 items; multiset (1^12,9))'),
    ('Ucccccccccccc0', 'U 12th derivative (ELEVENTH appearance, 42 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('EO0', 'EO(c0) bare two-char letter (position 34, two-char naming'
     ' 15th application)'),
    ('Tccccccccccc0', 'T 11th derivative (13th appearance, 76 items; TRUE'
     ' top of T, first alive at n=22=2p)'),
    ('D1 ** 17', 'd1^17 exponent-17 multiset (the Z17th TRUE TOP term)'),
    ('D32', 'D-index 32 (d32 = -e33, deepest d in the n=34 equation)'),
    ('355687428096000', 'denominator 17! (the Z17th TRUE TOP term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM34:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e34-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e34-final.txt written,', len(lines), 'lines')
