# Third wall for the e37 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=37 equation (multiset route,
# gen_dform(37)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=37: TWO-CHAR letter with a prime beyond EP' (EQ', position
# 36 -- the SIXTEENTH two-char letter derivative with a prime), TWO-CHAR
# letter with a SECOND derivative beyond EO'' (EP'', position 35), the
# new derivative column EO3rd (34), EN4th (33), EM5th (32), EL6th (31),
# EK7th (30), EJ8th (29), EI9th (28), EH10th (27), EG11th (26), EF12th
# (25), EE13th (24), ED14th (23), EC15th (22), EB16th (21), EA17th (20)
# -- the SEVENTEENTH derivative of a two-char letter, a new record --
# E18th (19, denominator 18!), superscript-paren derivative displays
# E(18th)..J(18th), J(18th) SECOND appearance -- the J TRUE TOP first
# alive at n=36=2p is consumed again with the multiset (1^17,2), a
# non-first-alive TRUE TOP consumption, Z(17th) FOURTH appearance (3
# multisets: (1^16,4),(1^15,2,3),(1^14,2^3)), Y(16th) SIXTH appearance
# (7 multisets), X(15th) EIGHTH appearance (15 multisets), W(14th)
# TENTH appearance (30 multisets), V(13th) TWELFTH appearance (56
# multisets), U(12th) FOURTEENTH appearance (100 multisets -- the
# machine says 100, not 101; the machine is authoritative), T(11th)
# SIXTEENTH appearance (169), S(10th) EIGHTEENTH (267), R(9th) TWENTIETH
# (393), Q(8th) TWENTY-SECOND (525), bare ER (position 37, two-char
# naming 18th application -- EA..ER), d-exponent up to 18 (d1^18),
# D-index up to 35 (d35 = -e36), denominator up to 18! =
# 6402373705728000.
# The n=36 regression (published dform byte-exact) lives in the main
# script section (4); here the n=37 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e37thirtyseventh.py'),
    '/home/user/work/e37kit/e37thirtyseventh.py',
    'e37thirtyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e37thirtyseventh.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](37)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D35'), items[0][:40]
assert items[-1] == 'ER0', items[-1]
assert any(it.startswith('EQc0 * D1') for it in items), 'EQ-prime item missing'
assert any(it.startswith('EPcc0 * (D1 ** 2 / 2') for it in items), 'EP-2nd item missing'
assert any(it.startswith('EPc0 * D2') for it in items), 'EP-prime (2) item missing'
assert any(it.startswith('EOccc0 * (D1 ** 3 / 6') for it in items), 'EO-3rd item missing'
assert any(it.startswith('ENcccc0 * (D1 ** 4 / 24') for it in items), 'EN-4th item missing'
assert any(it.startswith('EMccccc0 * (D1 ** 5 / 120') for it in items), 'EM-5th item missing'
assert any(it.startswith('ELcccccc0 * (D1 ** 6 / 720') for it in items), 'EL-6th item missing'
assert any(it.startswith('EKccccccc0 * (D1 ** 7 / 5040') for it in items), 'EK-7th item missing'
assert any(it.startswith('EJcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EJ-8th item missing'
assert any(it.startswith('EIccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EI-9th item missing'
assert any(it.startswith('EHcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EH-10th item missing'
assert any(it.startswith('EGccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EG-11th item missing'
assert any(it.startswith('EFcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'EF-12th item missing'
assert any(it.startswith('EEccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'EE-13th item missing'
assert any(it.startswith('EDcccccccccccccc0 * (D1 ** 14 / 87178291200') for it in items), 'ED-14th item missing'
assert any(it.startswith('ECccccccccccccccc0 * (D1 ** 15 / 1307674368000') for it in items), 'EC-15th item missing'
assert any(it.startswith('EBcccccccccccccccc0 * (D1 ** 16 / 20922789888000') for it in items), 'EB-16th item missing'
assert any(it.startswith('EAccccccccccccccccc0 * (D1 ** 17 / 355687428096000') for it in items), 'EA-17th item missing'
assert any(it.startswith('Ecccccccccccccccccc0 * (D1 ** 18 / 6402373705728000') for it in items), 'E-18th first-alive item missing'
assert any(it.startswith('Jcccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000') for it in items), 'J-18th second-time item missing'
assert any(it.startswith('Zccccccccccccccccc0 * (D1 ** 16 * D4 / 20922789888000') for it in items), 'Z-17th FOURTH-time item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D6 / 1307674368000') for it in items), 'Y-16th SIXTH-time item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D8 / 87178291200') for it in items), 'X-15th EIGHTH-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D10 / 6227020800') for it in items), 'W-14th TENTH-time item missing'
assert any(it.startswith('Vccccccccccccc0') for it in items), 'V-13th item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](37)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2086', lines[0]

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
    print('DBG-DFORM37:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=37 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EQc0 * D1', "EQ'(c0) first alive at d1 (the SIXTEENTH two-char"
     ' letter WITH a prime, beyond EP\')'),
    ('EPcc0 * (D1 ** 2 / 2', "EP''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EO'')"),
    ('EPc0 * D2', "EP'(c0) with the multiset (2) -- the SECOND multiset"
     " of EP' (second appearance)"),
    ('EOccc0 * (D1 ** 3 / 6', 'EO 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EN3rd)'),
    ('ENcccc0 * (D1 ** 4 / 24', 'EN 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EM4th)'),
    ('EMccccc0 * (D1 ** 5 / 120', 'EM 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EL5th)'),
    ('ELcccccc0 * (D1 ** 6 / 720', 'EL 6th derivative (two-char letter'
     ' with a SIXTH derivative beyond EK6th)'),
    ('EKccccccc0 * (D1 ** 7 / 5040', 'EK 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EJ7th)'),
    ('EJcccccccc0 * (D1 ** 8 / 40320', 'EJ 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EI8th)'),
    ('EIccccccccc0 * (D1 ** 9 / 362880', 'EI 9th derivative (two-char'
     ' letter with a NINTH derivative beyond EH9th)'),
    ('EHcccccccccc0 * (D1 ** 10 / 3628800', 'EH 10th derivative (two-char'
     ' letter with a TENTH derivative beyond EG10th)'),
    ('EGccccccccccc0 * (D1 ** 11 / 39916800', 'EG 11th derivative (the'
     ' SEVENTH two-char letter with an ELEVENTH derivative)'),
    ('EFcccccccccccc0 * (D1 ** 12 / 479001600', 'EF 12th derivative (the'
     ' SIXTH two-char letter with a TWELFTH derivative)'),
    ('EEccccccccccccc0 * (D1 ** 13 / 6227020800', 'EE 13th derivative'
     ' (the SIXTH two-char letter with a THIRTEENTH derivative)'),
    ('EDcccccccccccccc0 * (D1 ** 14 / 87178291200', 'ED 14th derivative'
     ' (the FIFTH two-char letter with a FOURTEENTH derivative)'),
    ('ECccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'EC 15th derivative'
     ' (the FOURTH two-char letter with a FIFTEENTH derivative)'),
    ('EBcccccccccccccccc0 * (D1 ** 16 / 20922789888000', 'EB 16th'
     ' derivative (the THIRD two-char letter with a SIXTEENTH'
     ' derivative)'),
    ('EAccccccccccccccccc0 * (D1 ** 17 / 355687428096000', 'EA 17th'
     ' derivative (the FIRST two-char letter with a SEVENTEENTH'
     ' derivative, a new record)'),
    ('Ecccccccccccccccccc0 * (D1 ** 18 / 6402373705728000', 'E 18th'
     ' derivative FIRST ALIVE (superscript-paren display, denominator'
     ' 18!)'),
    ('Jcccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000', 'J 18th'
     ' derivative SECOND appearance with the multiset (1^17,2) -- a'
     ' non-first-alive consumption of the J TRUE TOP (first alive at'
     ' n=36=2p)'),
    ('Zccccccccccccccccc0 * (D1 ** 16 * D4 / 20922789888000', 'Z 17th'
     ' derivative FOURTH appearance with the multiset (1^16,4)'),
    ('D1 ** 15 * D2 * D3 / 1307674368000', 'Z 17th derivative SECOND'
     ' multiset (1^15,2,3)'),
    ('D1 ** 14 * D2 ** 3 / 523069747200', 'Z 17th derivative THIRD'
     ' multiset (1^14,2^3)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D6 / 1307674368000',
     'Y 16th derivative SIXTH appearance with the multiset (1^15,6)'),
    ('D1 ** 14 * D2 * D5 / 87178291200',
     'Y 16th derivative SECOND multiset (1^14,2,5)'),
    ('D1 ** 14 * D3 * D4 / 87178291200',
     'Y 16th derivative THIRD multiset (1^14,3,4)'),
    ('D1 ** 13 * D2 ** 2 * D4 / 12454041600',
     'Y 16th derivative FOURTH multiset (1^13,2^2,4)'),
    ('D1 ** 13 * D2 * D3 ** 2 / 12454041600',
     'Y 16th derivative FIFTH multiset (1^13,2,3^2)'),
    ('D1 ** 12 * D2 ** 3 * D3 / 2874009600',
     'Y 16th derivative SIXTH multiset (1^12,2^3,3)'),
    ('D1 ** 11 * D2 ** 5 / 4790016000',
     'Y 16th derivative SEVENTH multiset (1^11,2^5)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D8 / 87178291200',
     'X 15th derivative EIGHTH appearance with the multiset (1^14,8)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D10 / 6227020800',
     'W 14th derivative TENTH appearance with the multiset (1^13,10)'),
    ('Ucccccccccccc0', 'U 12th derivative (FOURTEENTH appearance, 100'
     ' multisets -- the machine says 100, not 101; the machine is'
     ' authoritative; TRUE TOP of U first alive at n=24=2p)'),
    ('ER0', 'ER(c0) bare two-char letter (position 37, two-char naming'
     ' 18th application -- EA..ER)'),
    ('Tccccccccccc0', 'T 11th derivative (SIXTEENTH appearance, 169'
     ' multisets; TRUE top of T, first alive at n=22=2p)'),
    ('D1 ** 18', 'd1^18 exponent-18 multiset (the E18th first-alive'
     ' term)'),
    ('D35', 'D-index 35 (d35 = -e36, deepest d in the n=37 equation)'),
    ('6402373705728000', 'denominator 18! (the E18th first-alive term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

# ---- programmatic multiset-count wall (top letters, machine counts) ----
def item_of(prefix):
    for it in inverted_items:
        if it.startswith(prefix):
            return it
    return None

def nprod(item):
    if '(' not in item:
        return 1
    inner = item[item.index('(') + 1:item.rindex(')')]
    return inner.count('+') + 1

for prefix, cnt, desc in [
    ('Zccccccccccccccccc0', 3, 'Z17th FOURTH appearance'),
    ('Ycccccccccccccccc0', 7, 'Y16th SIXTH appearance'),
    ('Xccccccccccccccc0', 15, 'X15th EIGHTH appearance'),
    ('Wcccccccccccccc0', 30, 'W14th TENTH appearance'),
    ('Vccccccccccccc0', 56, 'V13th TWELFTH appearance'),
    ('Ucccccccccccc0', 100, 'U12th FOURTEENTH appearance (100, not 101)'),
    ('Tccccccccccc0', 169, 'T11th SIXTEENTH appearance'),
    ('Scccccccccc0', 267, 'S10th EIGHTEENTH appearance'),
    ('Rccccccccc0', 393, 'R9th TWENTIETH appearance'),
    ('Qcccccccc0', 525, 'Q8th TWENTY-SECOND appearance'),
]:
    it = item_of(prefix)
    got = nprod(it) if it else -1
    ok = got == cnt
    print(f'  multiset count {prefix}: {got} (expect {cnt}, {desc}):'
          f' {"OK" if ok else "FAIL"}')
    match = match and ok

print('DBG-DFORM37:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e37-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e37-final.txt written,', len(lines), 'lines')
