# Third wall for the e33 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=33 equation (multiset route,
# gen_dform(33)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=33: TWO-CHAR letter with a prime beyond EL' (EM', position
# 32 -- the TWELFTH two-char letter derivative), TWO-CHAR letter with a
# SECOND derivative beyond EK'' (EL'', position 31), EK3rd (30),
# EJ4th (29), EI5th (28), EH6th (27), EG7th (26), EF8th (25),
# EE9th (24), ED10th (23 -- the FOURTH two-char letter with a TENTH
# derivative), EC11th (22 -- the THIRD two-char letter with an
# ELEVENTH derivative), EB12th (21 -- the SECOND two-char letter with
# a TWELFTH derivative), TWO-CHAR letter with a THIRTEENTH derivative
# (EA13th, position 20 -- the FIRST two-char letter with the ^(13)
# superscript-paren display, a new record), superscript-paren
# derivative displays E(14th)..Z(16th), Z(16th) = pre-top #5 (the
# TRUE TOP Z17th predicted FIRST ALIVE at n=34=2p, the K2802 general
# law 7th verification point), Y(16th) SECOND appearance (1 item:
# (1^15,2) -- the second non-first-alive consumption of a TRUE TOP
# letter, the first was X(15th) 2nd time at n=31), X(15th) FOURTH
# appearance (3 items: (1^14,4),(1^13,2,3),(1^12,2^3)), W(14th) SIXTH
# appearance (7 items), V(13th) EIGHTH appearance (15 items), U(12th)
# TENTH appearance (30 items), T(11th) 12th (56), S(10th) 14th (97),
# R(9th) 16th (157), Q(8th) 18th (230), bare EN (position 33,
# two-char naming 14th application), d-exponent up to 16 (d1^16),
# D-index up to 31 (d31 = -e32), denominator up to 16! = 20922789888000.
# The n=32 regression (published dform byte-exact) lives in the main
# script section (4); here the n=33 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e33thirtythird.py'),
    '/home/user/work/e33kit/e33thirtythird.py',
    'e33thirtythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e33thirtythird.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](33)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D31'), items[0][:40]
assert items[-1] == 'EN0', items[-1]
assert any(it.startswith('EMc0 * D1') for it in items), 'EM-prime item missing'
assert any(it.startswith('ELcc0 * (D1 ** 2 / 2') for it in items), 'EL-2nd item missing'
assert any(it.startswith('EKccc0 * (D1 ** 3 / 6') for it in items), 'EK-3rd item missing'
assert any(it.startswith('EJcccc0 * (D1 ** 4 / 24') for it in items), 'EJ-4th item missing'
assert any(it.startswith('EIccccc0 * (D1 ** 5 / 120') for it in items), 'EI-5th item missing'
assert any(it.startswith('EHcccccc0 * (D1 ** 6 / 720') for it in items), 'EH-6th item missing'
assert any(it.startswith('EGccccccc0 * (D1 ** 7 / 5040') for it in items), 'EG-7th item missing'
assert any(it.startswith('EFcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EF-8th item missing'
assert any(it.startswith('EEccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EE-9th item missing'
assert any(it.startswith('EDcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'ED-10th item missing'
assert any(it.startswith('ECccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EC-11th item missing'
assert any(it.startswith('EBcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'EB-12th item missing'
assert any(it.startswith('EAccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'EA-13th item missing'
assert any(it.startswith('Zcccccccccccccccc0 * (D1 ** 16 / 20922789888000') for it in items), 'Z-16th pre-top item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D2') for it in items), 'Y-16th SECOND-time item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D4') for it in items), 'X-15th FOURTH-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D6') for it in items), 'W-14th mixed-multiset item missing'
assert any(it.startswith('Vccccccccccccc0 * (D1 ** 12 * D8') for it in items), 'V-13th mixed-multiset item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](33)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2082', lines[0]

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
    print('DBG-DFORM33:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=33 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EMc0 * D1', "EM'(c0) first alive at d1 (the TWELFTH two-char letter"
     ' WITH a prime)'),
    ('ELcc0 * (D1 ** 2 / 2', "EL''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EK'')"),
    ('EKccc0 * (D1 ** 3 / 6', 'EK 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EJ3rd)'),
    ('EJcccc0 * (D1 ** 4 / 24', 'EJ 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EI4th)'),
    ('EIccccc0 * (D1 ** 5 / 120', 'EI 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EH5th)'),
    ('EHcccccc0 * (D1 ** 6 / 720', 'EH 6th derivative (two-char letter with'
     ' a SIXTH derivative beyond EG6th)'),
    ('EGccccccc0 * (D1 ** 7 / 5040', 'EG 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EF7th)'),
    ('EFcccccccc0 * (D1 ** 8 / 40320', 'EF 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EE8th)'),
    ('EEccccccccc0 * (D1 ** 9 / 362880', 'EE 9th derivative (two-char'
     ' letter with a NINTH derivative beyond ED9th)'),
    ('EDcccccccccc0 * (D1 ** 10 / 3628800', 'ED 10th derivative (the'
     ' FOURTH two-char letter with a TENTH derivative)'),
    ('ECccccccccccc0 * (D1 ** 11 / 39916800', 'EC 11th derivative (the'
     ' THIRD two-char letter with an ELEVENTH derivative)'),
    ('EBcccccccccccc0 * (D1 ** 12 / 479001600', 'EB 12th derivative (the'
     ' SECOND two-char letter with a TWELFTH derivative)'),
    ('EAccccccccccccc0 * (D1 ** 13 / 6227020800', 'EA 13th derivative (the'
     ' FIRST two-char letter with a THIRTEENTH derivative, superscript'
     ' display EA\u207d\u00b9\u00b3\u207e, a new record)'),
    ('Ecccccccccccccc0 * (D1 ** 14 / 87178291200', 'E 14th derivative'),
    ('Jccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'J 15th derivative'),
    ('Zcccccccccccccccc0 * (D1 ** 16 / 20922789888000',
     'Z 16th derivative = pre-top #5 (the TRUE TOP Z17th is predicted'
     ' FIRST ALIVE at n=34=2p, the K2802 general law 7th verification'
     ' point)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D2',
     'Y 16th derivative SECOND appearance with the multiset (1^15,2)'
     ' (the TRUE TOP Y16th was first alive at n=32=2p; the second'
     ' non-first-alive consumption of a TRUE TOP letter, the first was'
     ' X15th 2nd time at n=31)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D4',
     'X 15th derivative FOURTH appearance with the multiset (1^14,4)'),
    ('D1 ** 13 * D2 * D3',
     'X 15th derivative SECOND multiset (1^13,2,3)'),
    ('D1 ** 12 * D2 ** 3',
     'X 15th derivative THIRD multiset (1^12,2^3)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D6',
     'W 14th derivative SIXTH appearance with the multiset (1^13,6)'),
    ('D1 ** 12 * D2 * D5',
     'W 14th derivative SECOND multiset (1^12,2,5)'),
    ('D1 ** 12 * D3 * D4',
     'W 14th derivative THIRD multiset (1^12,3,4)'),
    ('D1 ** 11 * D2 ** 2 * D4',
     'W 14th derivative FOURTH multiset (1^11,2^2,4)'),
    ('D1 ** 11 * D2 * D3 ** 2',
     'W 14th derivative FIFTH multiset (1^11,2,3^2)'),
    ('D1 ** 10 * D2 ** 3 * D3',
     'W 14th derivative SIXTH multiset (1^10,2^3,3)'),
    ('D1 ** 9 * D2 ** 5',
     'W 14th derivative SEVENTH multiset (1^9,2^5)'),
    ('Vccccccccccccc0 * (D1 ** 12 * D8',
     'V 13th derivative EIGHTH appearance (15 items; multiset (1^12,8))'),
    ('Ucccccccccccc0', 'U 12th derivative (TENTH appearance, 30 items;'
     ' TRUE TOP of U first alive at n=24=2p)'),
    ('EN0', 'EN(c0) bare two-char letter (position 33, two-char naming'
     ' 14th application)'),
    ('Tccccccccccc0', 'T 11th derivative (12th appearance, 56 items; TRUE'
     ' top of T, first alive at n=22=2p)'),
    ('D1 ** 16', 'd1^16 exponent-16 multiset'),
    ('D31', 'D-index 31 (d31 = -e32, deepest d in the n=33 equation)'),
    ('20922789888000', 'denominator 16! (the Z16th term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

print('DBG-DFORM33:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e33-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e33-final.txt written,', len(lines), 'lines')
