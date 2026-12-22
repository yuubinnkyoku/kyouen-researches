# Third wall for the e36 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=36 equation (multiset route,
# gen_dform(36)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=36: TWO-CHAR letter with a prime beyond EO' (EP', position
# 34 -- the FIFTEENTH two-char letter derivative), TWO-CHAR letter
# with a SECOND derivative beyond EN'' (EO'', position 33), EN3rd (32),
# EM4th (31), EL5th (30), EK6th (29), EJ7th (28), EI8th (27), EH9th
# (26), EG10th (25), EF11th (24), EE12th (23), ED13th (22), EC14th
# (21), EB15th (20), TWO-CHAR letter with a SIXTEENTH derivative (EA16th,
# position 19 -- the FIRST two-char letter with the ^(16)
# superscript-paren display, a new record), superscript-paren derivative
# displays E(17th)..J(18th), J(18th) FIRST ALIVE -- the TRUE TOP first
# alive at n=36=2p (K2802 general law 8th verification point,
# denominator 18!), Z(17th) THIRD appearance (1 item, 2 multisets:
# (1^16,3),(1^15,2^2) -- the SECOND non-first-alive consumption of the
# Z TRUE TOP, which was FIRST ALIVE at n=34=2p), Y(16th) FIFTH
# appearance (5 multisets), X(15th) SEVENTH appearance (11 multisets),
# W(14th) NINTH appearance (22 multisets), V(13th) ELEVENTH appearance
# (42 multisets), U(12th) THIRTEENTH appearance (77), T(11th) 15th
# (131), S(10th) 17th (212), R(9th) 19th (318), Q(8th) 21st (434),
# bare EQ (position 36, two-char naming 17th application), d-exponent
# up to 18 (d1^18), D-index up to 34 (d34 = -e35), denominator up to
# 18! = 6402373705728000.
# The n=35 regression (published dform byte-exact) lives in the main
# script section (4); here the n=36 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e36thirtysixth.py'),
    '/home/user/work/e35kit/e36thirtysixth.py',
    'e36thirtysixth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e36thirtysixth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](36)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D34'), items[0][:40]
assert items[-1] == 'EQ0', items[-1]
assert any(it.startswith('EPc0 * D1') for it in items), 'EP-prime item missing'
assert any(it.startswith('EOcc0 * (D1 ** 2 / 2') for it in items), 'EO-2nd item missing'
assert any(it.startswith('ENccc0 * (D1 ** 3 / 6') for it in items), 'EN-3rd item missing'
assert any(it.startswith('EMcccc0 * (D1 ** 4 / 24') for it in items), 'EM-4th item missing'
assert any(it.startswith('ELccccc0 * (D1 ** 5 / 120') for it in items), 'EL-5th item missing'
assert any(it.startswith('EKcccccc0 * (D1 ** 6 / 720') for it in items), 'EK-6th item missing'
assert any(it.startswith('EJccccccc0 * (D1 ** 7 / 5040') for it in items), 'EJ-7th item missing'
assert any(it.startswith('EIcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EI-8th item missing'
assert any(it.startswith('EHccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EH-9th item missing'
assert any(it.startswith('EGcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EG-10th item missing'
assert any(it.startswith('EFccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EF-11th item missing'
assert any(it.startswith('EEcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'EE-12th item missing'
assert any(it.startswith('EDccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'ED-13th item missing'
assert any(it.startswith('ECcccccccccccccc0 * (D1 ** 14 / 87178291200') for it in items), 'EC-14th item missing'
assert any(it.startswith('EBccccccccccccccc0 * (D1 ** 15 / 1307674368000') for it in items), 'EB-15th item missing'
assert any(it.startswith('EAcccccccccccccccc0 * (D1 ** 16 / 20922789888000') for it in items), 'EA-16th item missing'
assert any(it.startswith('Eccccccccccccccccc0 * (D1 ** 17 / 355687428096000') for it in items), 'E-17th item missing'
assert any(it.startswith('Jcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000') for it in items), 'J-18th first-alive item missing'
assert any(it.startswith('Zccccccccccccccccc0 * (D1 ** 16 * D3') for it in items), 'Z-17th THIRD-time item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D5') for it in items), 'Y-16th FIFTH-time item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D7') for it in items), 'X-15th SEVENTH-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D9') for it in items), 'W-14th mixed-multiset item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D11') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](36)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2085', lines[0]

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
    print('DBG-DFORM36:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=36 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EPc0 * D1', "EP'(c0) first alive at d1 (the FIFTEENTH two-char"
     ' letter WITH a prime)'),
    ('EOcc0 * (D1 ** 2 / 2', "EO''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EN'')"),
    ('ENccc0 * (D1 ** 3 / 6', 'EN 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EM3rd)'),
    ('EMcccc0 * (D1 ** 4 / 24', 'EM 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EN3rd)'),
    ('ELccccc0 * (D1 ** 5 / 120', 'EL 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EM4th)'),
    ('EKcccccc0 * (D1 ** 6 / 720', 'EK 6th derivative (two-char letter with'
     ' a SIXTH derivative beyond EL5th)'),
    ('EJccccccc0 * (D1 ** 7 / 5040', 'EJ 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EK6th)'),
    ('EIcccccccc0 * (D1 ** 8 / 40320', 'EI 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EJ7th)'),
    ('EHccccccccc0 * (D1 ** 9 / 362880', 'EH 9th derivative (two-char'
     ' letter with a NINTH derivative beyond EI8th)'),
    ('EGcccccccccc0 * (D1 ** 10 / 3628800', 'EG 10th derivative (the'
     ' SIXTH two-char letter with a TENTH derivative)'),
    ('EFccccccccccc0 * (D1 ** 11 / 39916800', 'EF 11th derivative (the'
     ' FIFTH two-char letter with an ELEVENTH derivative)'),
    ('EEcccccccccccc0 * (D1 ** 12 / 479001600', 'EE 12th derivative (the'
     ' FIFTH two-char letter with a TWELFTH derivative)'),
    ('EDccccccccccccc0 * (D1 ** 13 / 6227020800', 'ED 13th derivative (the'
     ' FOURTH two-char letter with a THIRTEENTH derivative)'),
    ('ECcccccccccccccc0 * (D1 ** 14 / 87178291200', 'EC 14th derivative'
     ' (the THIRD two-char letter with a FOURTEENTH derivative)'),
    ('EBccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'EB 15th derivative'
     ' (the SECOND two-char letter with a FIFTEENTH derivative)'),
    ('EAcccccccccccccccc0 * (D1 ** 16 / 20922789888000', 'EA 16th derivative'
     ' (the FIRST two-char letter with a SIXTEENTH derivative, a new'
     ' record)'),
    ('Eccccccccccccccccc0 * (D1 ** 17 / 355687428096000', 'E 17th'
     ' derivative (superscript-paren display, denominator 17!)'),
    ('Jcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000', 'J 18th'
     ' derivative FIRST ALIVE -- the TRUE TOP first alive at n=36=2p'
     ' (K2802 general law 8th verification point, denominator 18!)'),
    ('Zccccccccccccccccc0 * (D1 ** 16 * D3', 'Z 17th derivative THIRD'
     ' appearance with the multiset (1^16,3) -- the SECOND'
     ' non-first-alive consumption of the Z TRUE TOP (first alive at'
     ' n=34=2p)'),
    ('D1 ** 15 * D2 ** 2', 'Z 17th derivative SECOND multiset (1^15,2^2)'),
    ('2615348736000', 'denominator 2615348736000 (the Z17th 3rd-time'
     ' (1^15,2^2) term, = 16!/6)'),
    ('20922789888000', 'denominator 16! (the Z17th 3rd-time (1^16,3)'
     ' term)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D5',
     'Y 16th derivative FIFTH appearance with the multiset (1^15,5)'),
    ('D1 ** 14 * D2 * D4',
     'Y 16th derivative SECOND multiset (1^14,2,4)'),
    ('D1 ** 14 * D3 ** 2',
     'Y 16th derivative THIRD multiset (1^14,3^2)'),
    ('D1 ** 13 * D2 ** 2 * D3',
     'Y 16th derivative FOURTH multiset (1^13,2^2,3)'),
    ('D1 ** 12 * D2 ** 4',
     'Y 16th derivative FIFTH multiset (1^12,2^4)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D7',
     'X 15th derivative SEVENTH appearance with the multiset (1^14,7)'),
    ('D1 ** 13 * D2 * D6',
     'X 15th derivative SECOND multiset (1^13,2,6)'),
    ('D1 ** 13 * D3 * D5',
     'X 15th derivative THIRD multiset (1^13,3,5)'),
    ('D1 ** 13 * D4 ** 2',
     'X 15th derivative FOURTH multiset (1^13,4^2)'),
    ('D1 ** 12 * D2 ** 2 * D5',
     'X 15th derivative FIFTH multiset (1^12,2^2,5)'),
    ('D1 ** 12 * D2 * D3 * D4',
     'X 15th derivative SIXTH multiset (1^12,2,3,4)'),
    ('D1 ** 12 * D3 ** 3',
     'X 15th derivative SEVENTH multiset (1^12,3^3)'),
    ('D1 ** 11 * D2 ** 3 * D4',
     'X 15th derivative EIGHTH multiset (1^11,2^3,4)'),
    ('D1 ** 11 * D2 ** 2 * D3 ** 2',
     'X 15th derivative NINTH multiset (1^11,2^2,3^2)'),
    ('D1 ** 10 * D2 ** 4 * D3',
     'X 15th derivative TENTH multiset (1^10,2^4,3)'),
    ('D1 ** 9 * D2 ** 6',
     'X 15th derivative ELEVENTH multiset (1^9,2^6)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D9',
     'W 14th derivative NINTH appearance with the multiset (1^13,9)'),
    ('D1 ** 12 * D2 * D8',
     'W 14th derivative SECOND multiset (1^12,2,8)'),
    ('D1 ** 12 * D3 * D7',
     'W 14th derivative THIRD multiset (1^12,3,7)'),
    ('D1 ** 12 * D4 * D6',
     'W 14th derivative FOURTH multiset (1^12,4,6)'),
    ('D1 ** 12 * D5 ** 2',
     'W 14th derivative FIFTH multiset (1^12,5^2)'),
    ('D1 ** 11 * D2 ** 2 * D7',
     'W 14th derivative SIXTH multiset (1^11,2^2,7)'),
    ('D1 ** 11 * D2 * D3 * D6',
     'W 14th derivative SEVENTH multiset (1^11,2,3,6)'),
    ('D1 ** 11 * D2 * D4 * D5',
     'W 14th derivative EIGHTH multiset (1^11,2,4,5)'),
    ('D1 ** 11 * D3 ** 2 * D5',
     'W 14th derivative NINTH multiset (1^11,3^2,5)'),
    ('D1 ** 11 * D3 * D4 ** 2',
     'W 14th derivative TENTH multiset (1^11,3,4^2)'),
    ('D1 ** 10 * D2 ** 3 * D6',
     'W 14th derivative ELEVENTH multiset (1^10,2^3,6)'),
    ('D1 ** 10 * D2 ** 2 * D3 * D5',
     'W 14th derivative TWELFTH multiset (1^10,2^2,3,5)'),
    ('D1 ** 10 * D2 ** 2 * D4 ** 2',
     'W 14th derivative THIRTEENTH multiset (1^10,2^2,4^2)'),
    ('D1 ** 10 * D2 * D3 ** 2 * D4',
     'W 14th derivative FOURTEENTH multiset (1^10,2,3^2,4)'),
    ('D1 ** 10 * D3 ** 4',
     'W 14th derivative FIFTEENTH multiset (1^10,3^4)'),
    ('D1 ** 9 * D2 ** 4 * D5',
     'W 14th derivative SIXTEENTH multiset (1^9,2^4,5)'),
    ('D1 ** 9 * D2 ** 3 * D3 * D4',
     'W 14th derivative SEVENTEENTH multiset (1^9,2^3,3,4)'),
    ('D1 ** 9 * D2 ** 2 * D3 ** 3',
     'W 14th derivative EIGHTEENTH multiset (1^9,2^2,3^3)'),
    ('D1 ** 8 * D2 ** 5 * D4',
     'W 14th derivative NINETEENTH multiset (1^8,2^5,4)'),
    ('D1 ** 8 * D2 ** 4 * D3 ** 2',
     'W 14th derivative TWENTIETH multiset (1^8,2^4,3^2)'),
    ('D1 ** 7 * D2 ** 6 * D3',
     'W 14th derivative TWENTY-FIRST multiset (1^7,2^6,3)'),
    ('D1 ** 6 * D2 ** 8',
     'W 14th derivative TWENTY-SECOND multiset (1^6,2^8)'),
    ('Vccccccccccccc0 * (D1 ** 12 * D11',
     'V 13th derivative ELEVENTH appearance (42 multisets; multiset'
     ' (1^12,11))'),
    ('Ucccccccccccc0', 'U 12th derivative (THIRTEENTH appearance, 77'
     ' multisets; TRUE TOP of U first alive at n=24=2p)'),
    ('EQ0', 'EQ(c0) bare two-char letter (position 36, two-char naming'
     ' 17th application)'),
    ('Tccccccccccc0', 'T 11th derivative (15th appearance, 131 multisets;'
     ' TRUE top of T, first alive at n=22=2p)'),
    ('D1 ** 18', 'd1^18 exponent-18 multiset (the J18th first-alive term)'),
    ('D34', 'D-index 34 (d34 = -e35, deepest d in the n=36 equation)'),
    ('6402373705728000', 'denominator 18! (the J18th first-alive term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM36:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e36-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e36-final.txt written,', len(lines), 'lines')
