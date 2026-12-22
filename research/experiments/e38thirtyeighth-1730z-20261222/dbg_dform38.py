# Third wall for the e38 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=38 equation (multiset route,
# gen_dform(38)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=38: TWO-CHAR letter with a prime beyond EQ' (ER', position
# 37 -- the SEVENTEENTH two-char letter derivative with a prime),
# TWO-CHAR letter with a SECOND derivative beyond EP'' (EQ'', position
# 36), EQ' SECOND appearance (multiset (2)), the new derivative column
# EP3rd (35), EO4th (34), EN5th (33), EM6th (32), EL7th (31), EK8th
# (30), EJ9th (29), EI10th (28), EH11th (27), EG12th (26), EF13th
# (25), EE14th (24), ED15th (23), EC16th (22), EB17th (21), EA18th
# (20) -- the EIGHTEENTH derivative of a two-char letter, a new record
# -- E19th (19, denominator 19! = 121645100408832000, the E TRUE TOP
# FIRST ALIVE at n=38=2p -- the K2802 general-rule NINTH verification
# point), the SECOND-appearance column EP'' (multiset (1,2)), EO3rd
# (multiset (1,1,2)), EN4th (multiset (1,1,1,2)), EM5th, EL6th, EK7th,
# EJ8th, EI9th, EH10th, EG11th, EF12th, EE13th, ED14th, EC15th, EB16th,
# EA17th (each with the multiset (1^k,2)), E18th SECOND appearance
# (multiset (1^17,2)), E17th THIRD appearance (2 multisets:
# (1^16,3),(1^15,2^2)), superscript-paren derivative displays
# E(19th)..J(18th), J(18th) THIRD appearance -- the J TRUE TOP first
# alive at n=36=2p is consumed again with the multisets (1^17,3) and
# (1^16,2^2), a non-first-alive TRUE TOP consumption, Z(17th) FIFTH
# appearance (5 multisets), Y(16th) SEVENTH appearance (11 multisets),
# X(15th) NINTH appearance (22 multisets), W(14th) ELEVENTH appearance
# (42 multisets), V(13th) THIRTEENTH appearance (77 multisets), U(12th)
# FIFTEENTH appearance (133 multisets -- the machine is authoritative),
# T(11th) SEVENTEENTH appearance (219), S(10th) NINETEENTH (340), R(9th)
# TWENTY-FIRST (488), Q(8th) TWENTY-THIRD (638), bare ES (position 38,
# two-char naming 19th application -- EA..ES), d-exponent up to 19
# (d1^19), D-index up to 36 (d36 = -e37), denominator up to 19! =
# 121645100408832000.
# The n=37 regression (published dform byte-exact) lives in the main
# script section (4); here the n=38 roundtrip is the wall.
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e38thirtyeighth.py'),
    '/home/user/work/e38kit/e38thirtyeighth.py',
    'e38thirtyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e38thirtyeighth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](38)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D36'), items[0][:40]
assert items[-1] == 'ES0', items[-1]
assert any(it.startswith('ERc0 * D1') for it in items), 'ER-prime item missing'
assert any(it.startswith('EQcc0 * (D1 ** 2 / 2') for it in items), 'EQ-2nd item missing'
assert any(it.startswith('EQc0 * D2') for it in items), 'EQ-prime (2) item missing'
assert any(it.startswith('EPccc0 * (D1 ** 3 / 6') for it in items), 'EP-3rd item missing'
assert any(it.startswith('EPcc0 * (D1 * D2') for it in items), 'EP-2nd (1,2) item missing'
assert any(it.startswith('EPc0 * D3') for it in items), 'EP-prime (3) item missing'
assert any(it.startswith('EOcccc0 * (D1 ** 4 / 24') for it in items), 'EO-4th item missing'
assert any(it.startswith('EOccc0 * (D1 ** 2 * D2 / 2') for it in items), 'EO-3rd (1,1,2) item missing'
assert any(it.startswith('EOc0 * D4') for it in items), 'EO-prime (4) item missing'
assert any(it.startswith('ENccccc0 * (D1 ** 5 / 120') for it in items), 'EN-5th item missing'
assert any(it.startswith('ENcccc0 * (D1 ** 3 * D2 / 6') for it in items), 'EN-4th (1,1,1,2) item missing'
assert any(it.startswith('EMcccccc0 * (D1 ** 6 / 720') for it in items), 'EM-6th item missing'
assert any(it.startswith('EMccccc0 * (D1 ** 4 * D2 / 24') for it in items), 'EM-5th (1,1,1,1,2) item missing'
assert any(it.startswith('ELccccccc0 * (D1 ** 7 / 5040') for it in items), 'EL-7th item missing'
assert any(it.startswith('ELcccccc0 * (D1 ** 5 * D2 / 120') for it in items), 'EL-6th item missing'
assert any(it.startswith('EKcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EK-8th item missing'
assert any(it.startswith('EKccccccc0 * (D1 ** 6 * D2 / 720') for it in items), 'EK-7th item missing'
assert any(it.startswith('EJccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EJ-9th item missing'
assert any(it.startswith('EJcccccccc0 * (D1 ** 7 * D2 / 5040') for it in items), 'EJ-8th item missing'
assert any(it.startswith('EIcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EI-10th item missing'
assert any(it.startswith('EIccccccccc0 * (D1 ** 8 * D2 / 40320') for it in items), 'EI-9th item missing'
assert any(it.startswith('EHccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EH-11th item missing'
assert any(it.startswith('EHcccccccccc0 * (D1 ** 9 * D2 / 362880') for it in items), 'EH-10th item missing'
assert any(it.startswith('EGcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'EG-12th item missing'
assert any(it.startswith('EGccccccccccc0 * (D1 ** 10 * D2 / 3628800') for it in items), 'EG-11th item missing'
assert any(it.startswith('EFccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'EF-13th item missing'
assert any(it.startswith('EFcccccccccccc0 * (D1 ** 11 * D2 / 39916800') for it in items), 'EF-12th item missing'
assert any(it.startswith('EEcccccccccccccc0 * (D1 ** 14 / 87178291200') for it in items), 'EE-14th item missing'
assert any(it.startswith('EEccccccccccccc0 * (D1 ** 12 * D2 / 479001600') for it in items), 'EE-13th item missing'
assert any(it.startswith('EDccccccccccccccc0 * (D1 ** 15 / 1307674368000') for it in items), 'ED-15th item missing'
assert any(it.startswith('EDcccccccccccccc0 * (D1 ** 13 * D2 / 6227020800') for it in items), 'ED-14th item missing'
assert any(it.startswith('ECcccccccccccccccc0 * (D1 ** 16 / 20922789888000') for it in items), 'EC-16th item missing'
assert any(it.startswith('ECccccccccccccccc0 * (D1 ** 14 * D2 / 87178291200') for it in items), 'EC-15th item missing'
assert any(it.startswith('EBccccccccccccccccc0 * (D1 ** 17 / 355687428096000') for it in items), 'EB-17th item missing'
assert any(it.startswith('EBcccccccccccccccc0 * (D1 ** 15 * D2 / 1307674368000') for it in items), 'EB-16th item missing'
assert any(it.startswith('EAcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000') for it in items), 'EA-18th item missing'
assert any(it.startswith('EAccccccccccccccccc0 * (D1 ** 16 * D2 / 20922789888000') for it in items), 'EA-17th item missing'
assert any(it.startswith('Eccccccccccccccccccc0 * (D1 ** 19 / 121645100408832000') for it in items), 'E-19th first-alive item missing'
assert any(it.startswith('Ecccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000') for it in items), 'E-18th second-time item missing'
assert any(it.startswith('Eccccccccccccccccc0 * (D1 ** 16 * D3 / 20922789888000') for it in items), 'E-17th THIRD-time item missing'
assert any(it.startswith('Jcccccccccccccccccc0 * (D1 ** 17 * D3 / 355687428096000') for it in items), 'J-18th third-time item missing'
assert any(it.startswith('Zccccccccccccccccc0 * (D1 ** 16 * D5 / 20922789888000') for it in items), 'Z-17th FIFTH-time item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D7 / 1307674368000') for it in items), 'Y-16th SEVENTH-time item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D9 / 87178291200') for it in items), 'X-15th NINTH-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D11 / 6227020800') for it in items), 'W-14th ELEVENTH-time item missing'
assert any(it.startswith('Vccccccccccccc0') for it in items), 'V-13th item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](38)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2087', lines[0]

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
    print('DBG-DFORM38:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=38 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('ERc0 * D1', "ER'(c0) first alive at d1 (the SEVENTEENTH two-char"
     " letter WITH a prime, beyond EQ')"),
    ('EQcc0 * (D1 ** 2 / 2', "EQ''(c0) first alive at d1^2/2 (two-char"
     " letter with a SECOND derivative beyond EP'')"),
    ('EQc0 * D2', "EQ'(c0) with the multiset (2) -- the SECOND multiset"
     " of EQ' (second appearance)"),
    ('EPccc0 * (D1 ** 3 / 6', 'EP 3rd derivative (two-char letter with a'
     ' THIRD derivative beyond EO3rd)'),
    ('EPcc0 * (D1 * D2', "EP''(c0) SECOND appearance with the multiset"
     ' (1,2) -- no denominator, the multinomial 2 cancels the 2!'),
    ('EPc0 * D3', "EP'(c0) with the multiset (3) -- the THIRD appearance"
     " of EP'"),
    ('EOcccc0 * (D1 ** 4 / 24', 'EO 4th derivative (two-char letter with'
     ' a FOURTH derivative beyond EN4th)'),
    ('EOccc0 * (D1 ** 2 * D2 / 2', 'EO 3rd derivative SECOND appearance'
     ' with the multiset (1,1,2)'),
    ('EOc0 * D4', "EO'(c0) with the multiset (4)"),
    ('ENccccc0 * (D1 ** 5 / 120', 'EN 5th derivative (two-char letter with'
     ' a FIFTH derivative beyond EM5th)'),
    ('ENcccc0 * (D1 ** 3 * D2 / 6', 'EN 4th derivative SECOND appearance'
     ' with the multiset (1,1,1,2)'),
    ('EMcccccc0 * (D1 ** 6 / 720', 'EM 6th derivative (two-char letter'
     ' with a SIXTH derivative beyond EL6th)'),
    ('EMccccc0 * (D1 ** 4 * D2 / 24', 'EM 5th derivative SECOND appearance'
     ' with the multiset (1,1,1,1,2)'),
    ('ELccccccc0 * (D1 ** 7 / 5040', 'EL 7th derivative (two-char letter'
     ' with a SEVENTH derivative beyond EK7th)'),
    ('ELcccccc0 * (D1 ** 5 * D2 / 120', 'EL 6th derivative SECOND'
     ' appearance with the multiset (1^4,2)'),
    ('EKcccccccc0 * (D1 ** 8 / 40320', 'EK 8th derivative (two-char letter'
     ' with an EIGHTH derivative beyond EJ8th)'),
    ('EKccccccc0 * (D1 ** 6 * D2 / 720', 'EK 7th derivative SECOND'
     ' appearance with the multiset (1^5,2)'),
    ('EJccccccccc0 * (D1 ** 9 / 362880', 'EJ 9th derivative (two-char'
     ' letter with a NINTH derivative beyond EI9th)'),
    ('EJcccccccc0 * (D1 ** 7 * D2 / 5040', 'EJ 8th derivative SECOND'
     ' appearance with the multiset (1^6,2)'),
    ('EIcccccccccc0 * (D1 ** 10 / 3628800', 'EI 10th derivative (two-char'
     ' letter with a TENTH derivative beyond EH10th)'),
    ('EIccccccccc0 * (D1 ** 8 * D2 / 40320', 'EI 9th derivative SECOND'
     ' appearance with the multiset (1^7,2)'),
    ('EHccccccccccc0 * (D1 ** 11 / 39916800', 'EH 11th derivative (the'
     ' SEVENTH two-char letter with an ELEVENTH derivative)'),
    ('EHcccccccccc0 * (D1 ** 9 * D2 / 362880', 'EH 10th derivative SECOND'
     ' appearance with the multiset (1^8,2)'),
    ('EGcccccccccccc0 * (D1 ** 12 / 479001600', 'EG 12th derivative (the'
     ' SIXTH two-char letter with a TWELFTH derivative)'),
    ('EGccccccccccc0 * (D1 ** 10 * D2 / 3628800', 'EG 11th derivative'
     ' SECOND appearance with the multiset (1^9,2)'),
    ('EFccccccccccccc0 * (D1 ** 13 / 6227020800', 'EF 13th derivative'
     ' (the SIXTH two-char letter with a THIRTEENTH derivative)'),
    ('EFcccccccccccc0 * (D1 ** 11 * D2 / 39916800', 'EF 12th derivative'
     ' SECOND appearance with the multiset (1^10,2)'),
    ('EEcccccccccccccc0 * (D1 ** 14 / 87178291200', 'EE 14th derivative'
     ' (the FIFTH two-char letter with a FOURTEENTH derivative)'),
    ('EEccccccccccccc0 * (D1 ** 12 * D2 / 479001600', 'EE 13th derivative'
     ' SECOND appearance with the multiset (1^11,2)'),
    ('EDccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'ED 15th derivative'
     ' (the FOURTH two-char letter with a FIFTEENTH derivative)'),
    ('EDcccccccccccccc0 * (D1 ** 13 * D2 / 6227020800', 'ED 14th derivative'
     ' SECOND appearance with the multiset (1^12,2)'),
    ('ECcccccccccccccccc0 * (D1 ** 16 / 20922789888000', 'EC 16th'
     ' derivative (the THIRD two-char letter with a SIXTEENTH'
     ' derivative)'),
    ('ECccccccccccccccc0 * (D1 ** 14 * D2 / 87178291200', 'EC 15th'
     ' derivative SECOND appearance with the multiset (1^13,2)'),
    ('EBccccccccccccccccc0 * (D1 ** 17 / 355687428096000', 'EB 17th'
     ' derivative (the SECOND two-char letter with a SEVENTEENTH'
     ' derivative)'),
    ('EBcccccccccccccccc0 * (D1 ** 15 * D2 / 1307674368000', 'EB 16th'
     ' derivative SECOND appearance with the multiset (1^14,2)'),
    ('EAcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000', 'EA 18th'
     ' derivative (the FIRST two-char letter with an EIGHTEENTH'
     ' derivative, a new record)'),
    ('EAccccccccccccccccc0 * (D1 ** 16 * D2 / 20922789888000', 'EA 17th'
     ' derivative SECOND appearance with the multiset (1^15,2)'),
    ('Eccccccccccccccccccc0 * (D1 ** 19 / 121645100408832000', 'E 19th'
     ' derivative FIRST ALIVE (superscript-paren display, denominator'
     ' 19!; the E TRUE TOP first alive at n=38=2p -- the K2802'
     ' general-rule NINTH verification point)'),
    ('Ecccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000', 'E 18th'
     ' derivative SECOND appearance with the multiset (1^17,2)'),
    ('Eccccccccccccccccc0 * (D1 ** 16 * D3 / 20922789888000', 'E 17th'
     ' derivative THIRD appearance with the multiset (1^16,3)'),
    ('D1 ** 15 * D2 ** 2 / 2615348736000', 'E 17th derivative SECOND'
     ' multiset (1^15,2^2)'),
    ('Jcccccccccccccccccc0 * (D1 ** 17 * D3 / 355687428096000', 'J 18th'
     ' derivative THIRD appearance with the multiset (1^17,3) -- a'
     ' non-first-alive consumption of the J TRUE TOP (first alive at'
     ' n=36=2p)'),
    ('D1 ** 16 * D2 ** 2 / 41845579776000', 'J 18th derivative SECOND'
     ' multiset (1^16,2^2)'),
    ('Zccccccccccccccccc0 * (D1 ** 16 * D5 / 20922789888000', 'Z 17th'
     ' derivative FIFTH appearance with the multiset (1^16,5)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D7 / 1307674368000',
     'Y 16th derivative SEVENTH appearance with the multiset (1^15,7)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D9 / 87178291200',
     'X 15th derivative NINTH appearance with the multiset (1^14,9)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D11 / 6227020800',
     'W 14th derivative ELEVENTH appearance with the multiset'
     ' (1^13,11)'),
    ('Ucccccccccccc0', 'U 12th derivative (FIFTEENTH appearance, 133'
     ' multisets -- the machine is authoritative; TRUE TOP of U'
     ' first alive at n=24=2p)'),
    ('ES0', 'ES(c0) bare two-char letter (position 38, two-char naming'
     ' 19th application -- EA..ES)'),
    ('Tccccccccccc0', 'T 11th derivative (SEVENTEENTH appearance, 219'
     ' multisets; TRUE top of T, first alive at n=22=2p)'),
    ('D1 ** 19', 'd1^19 exponent-19 multiset (the E19th first-alive'
     ' term)'),
    ('D36', 'D-index 36 (d36 = -e37, deepest d in the n=38 equation)'),
    ('121645100408832000', 'denominator 19! (the E19th first-alive'
     ' term)'),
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
    ('Zccccccccccccccccc0', 5, 'Z17th FIFTH appearance'),
    ('Ycccccccccccccccc0', 11, 'Y16th SEVENTH appearance'),
    ('Xccccccccccccccc0', 22, 'X15th NINTH appearance'),
    ('Wcccccccccccccc0', 42, 'W14th ELEVENTH appearance'),
    ('Vccccccccccccc0', 77, 'V13th THIRTEENTH appearance'),
    ('Ucccccccccccc0', 133, 'U12th FIFTEENTH appearance'),
    ('Tccccccccccc0', 219, 'T11th SEVENTEENTH appearance'),
    ('Scccccccccc0', 340, 'S10th NINETEENTH appearance'),
    ('Rccccccccc0', 488, 'R9th TWENTY-FIRST appearance'),
    ('Qcccccccc0', 638, 'Q8th TWENTY-THIRD appearance'),
    ('Jcccccccccccccccccc0', 2, 'J18th THIRD appearance'),
    ('Eccccccccccccccccc0', 2, 'E17th THIRD appearance'),
]:
    it = item_of(prefix)
    got = nprod(it) if it else -1
    ok = got == cnt
    print(f'  multiset count {prefix}: {got} (expect {cnt}, {desc}):'
          f' {"OK" if ok else "FAIL"}')
    match = match and ok

print('DBG-DFORM38:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e38-final.txt')
open(outpath, 'w').write(dform + '\n')
print('dform-e38-final.txt written,', len(lines), 'lines')
