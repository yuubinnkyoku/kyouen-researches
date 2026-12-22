# Third wall for the e39 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=39 equation (multiset route,
# gen_dform(39)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=39: TWO-CHAR letter with a prime beyond ER' (ES', position
# 38 -- the EIGHTEENTH two-char letter derivative with a prime),
# TWO-CHAR letter with a SECOND derivative beyond EQ'' (ER'', position
# 37), ER' SECOND appearance (multiset (2)), EQ' THIRD appearance
# (multiset (3)), EQ'' SECOND appearance (multiset (1,2)), the new
# derivative column EQ3rd (36), EP4th (35), EO5th (34), EN6th (33),
# EM7th (32), EL8th (31), EK9th (30), EJ10th (29), EI11th (28), EH12th
# (27), EG13th (26), EF14th (25), EE15th (24), ED16th (23), EC17th
# (22), EB18th (21), EA19th (20) -- the NINETEENTH derivative of a
# two-char letter, a new record (8th consecutive kit EC12th -> EB13th ->
# EA14th -> EA15th -> EA16th -> EA17th -> EA18th -> EA19th),
# SECOND-appearance columns EP3rd (multiset (1,1,2)), EO4th ((1,1,1,2)),
# EN5th ((1,1,1,1,2)), EM6th, EL7th, EK8th, EJ9th, EI10th, EH11th,
# EG12th, EF13th, EE14th, ED15th, EC16th, EB17th, EA18th (each with the
# multiset (1^k,2)), THIRD-appearance columns EO3rd (2 multisets
# (1,1,3),(1,2,2)), EN4th ((1,1,1,3),(1,1,2,2)), EM5th, EL6th, EK7th,
# EJ8th, EI9th (each 2 multisets), E19th SECOND appearance (multiset
# (1^18,2), denominator 6402373705728000 -- the E TRUE TOP first alive
# at n=38=2p consumed again; E20th does NOT exist, E deg 19, the 2p
# rule exact), E18th THIRD appearance (2 multisets (1^17,3),(1^16,2^2)),
# E17th FOURTH appearance (3 multisets (1^16,4),(1^15,2,3),(1^14,2^3)),
# superscript-paren derivative displays E(19th)..J(18th), J(18th) FOURTH
# appearance -- the J TRUE TOP first alive at n=36=2p consumed again with
# the multisets (1^17,4),(1^16,2,3),(1^15,2^3), a non-first-alive TRUE
# TOP consumption, Z(17th) SIXTH appearance (7 multisets), Y(16th)
# EIGHTH appearance (15 multisets), X(15th) TENTH appearance (30
# multisets), W(14th) TWELFTH appearance (56 multisets), V(13th)
# FOURTEENTH appearance (101 multisets), U(12th) SIXTEENTH appearance
# (172 multisets -- the machine is authoritative), T(11th) EIGHTEENTH
# appearance (278), S(10th) TWENTIETH (423), R(9th) TWENTY-SECOND (598),
# Q(8th) TWENTY-FOURTH (764), P(7th) TWENTY-SIXTH (860), N(6th)
# TWENTY-EIGHTH (811), bare ET (position 39, two-char naming 20th
# application -- EA..ET), d-exponent up to 19 (d1^19), D-index up to 37
# (d37 = -e38), denominator up to 19! = 121645100408832000.
# The n=38 regression (published dform byte-exact, sha256-pinned in the
# e38 kit MANIFEST) runs in section (0) below; here the n=39 roundtrip
# is the wall.
import hashlib
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e39thirtyninth.py'),
    '/home/user/work/e39kit/e39thirtyninth.py',
    'e39thirtyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e39thirtyninth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- section (0): n=38 regression (published dform byte-exact) ----
_E38_FINAL_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'dform-e38-final.txt'),
    '/home/user/work/e39kit/dform-e38-final.txt',
    'dform-e38-final.txt',
]
e38_final = None
for _p in _E38_FINAL_CANDS:
    if os.path.exists(_p):
        e38_final = open(_p, encoding='utf-8').read()
        break
reg38_ok = None
if e38_final is not None:
    regen38 = ns['gen_dform_unicode'](38) + '\n'
    reg38_ok = (regen38 == e38_final)
    h = hashlib.sha256(e38_final.encode('utf-8')).hexdigest()
    print(f'n=38 regression: regenerated vs published dform-e38-final.txt:'
          f' {"BYTE-EXACT" if reg38_ok else "MISMATCH"}'
          f' (sha256 {h[:16]}..., published MANIFEST pin'
          f' baa77f36...)')
else:
    print('n=38 regression: dform-e38-final.txt not found -- SKIPPED'
          ' (regression wall unavailable, roundtrip below still runs)')

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](39)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D37'), items[0][:40]
assert items[-1] == 'ET0', items[-1]
assert any(it.startswith('ESc0 * D1') for it in items), 'ES-prime item missing'
assert any(it.startswith('ERcc0 * (D1 ** 2 / 2') for it in items), 'ER-2nd item missing'
assert any(it.startswith('ERc0 * D2') for it in items), 'ER-prime (2) item missing'
assert any(it.startswith('EQccc0 * (D1 ** 3 / 6') for it in items), 'EQ-3rd item missing'
assert any(it.startswith('EQcc0 * (D1 * D2') for it in items), 'EQ-2nd (1,2) item missing'
assert any(it.startswith('EQc0 * D3') for it in items), 'EQ-prime (3) item missing'
assert any(it.startswith('EPcccc0 * (D1 ** 4 / 24') for it in items), 'EP-4th item missing'
assert any(it.startswith('EPccc0 * (D1 ** 2 * D2 / 2') for it in items), 'EP-3rd (1,1,2) item missing'
assert any(it.startswith('EPcc0 * (D1 * D3') for it in items), 'EP-2nd (1,3) item missing'
assert any(it.startswith('EPc0 * D4') for it in items), 'EP-prime (4) item missing'
assert any(it.startswith('EOccccc0 * (D1 ** 5 / 120') for it in items), 'EO-5th item missing'
assert any(it.startswith('EOcccc0 * (D1 ** 3 * D2 / 6') for it in items), 'EO-4th (1,1,1,2) item missing'
assert any(it.startswith('EOccc0 * (D1 ** 2 * D3 / 2') for it in items), 'EO-3rd (1,1,3) item missing'
assert any(it.startswith('EOc0 * D5') for it in items), 'EO-prime (5) item missing'
assert any(it.startswith('ENcccccc0 * (D1 ** 6 / 720') for it in items), 'EN-6th item missing'
assert any(it.startswith('ENccccc0 * (D1 ** 4 * D2 / 24') for it in items), 'EN-5th (1^4,2) item missing'
assert any(it.startswith('ENcccc0 * (D1 ** 3 * D3 / 6') for it in items), 'EN-4th (1,1,1,3) item missing'
assert any(it.startswith('ENccc0 * (D1 ** 2 * D4 / 2') for it in items), 'EN-3rd (1,1,4) item missing'
assert any(it.startswith('ENc0 * D6') for it in items), 'EN-prime (6) item missing'
assert any(it.startswith('EMccccccc0 * (D1 ** 7 / 5040') for it in items), 'EM-7th item missing'
assert any(it.startswith('EMcccccc0 * (D1 ** 5 * D2 / 120') for it in items), 'EM-6th (1^5,2) item missing'
assert any(it.startswith('EMccccc0 * (D1 ** 4 * D3 / 24') for it in items), 'EM-5th (1^4,3) item missing'
assert any(it.startswith('ELcccccccc0 * (D1 ** 8 / 40320') for it in items), 'EL-8th item missing'
assert any(it.startswith('ELccccccc0 * (D1 ** 6 * D2 / 720') for it in items), 'EL-7th (1^6,2) item missing'
assert any(it.startswith('ELcccccc0 * (D1 ** 5 * D3 / 120') for it in items), 'EL-6th (1^5,3) item missing'
assert any(it.startswith('EKccccccccc0 * (D1 ** 9 / 362880') for it in items), 'EK-9th item missing'
assert any(it.startswith('EKcccccccc0 * (D1 ** 7 * D2 / 5040') for it in items), 'EK-8th (1^7,2) item missing'
assert any(it.startswith('EKccccccc0 * (D1 ** 6 * D3 / 720') for it in items), 'EK-7th (1^6,3) item missing'
assert any(it.startswith('EJcccccccccc0 * (D1 ** 10 / 3628800') for it in items), 'EJ-10th item missing'
assert any(it.startswith('EJccccccccc0 * (D1 ** 8 * D2 / 40320') for it in items), 'EJ-9th (1^8,2) item missing'
assert any(it.startswith('EJcccccccc0 * (D1 ** 7 * D3 / 5040') for it in items), 'EJ-8th (1^7,3) item missing'
assert any(it.startswith('EIccccccccccc0 * (D1 ** 11 / 39916800') for it in items), 'EI-11th item missing'
assert any(it.startswith('EIcccccccccc0 * (D1 ** 9 * D2 / 362880') for it in items), 'EI-10th (1^9,2) item missing'
assert any(it.startswith('EIccccccccc0 * (D1 ** 8 * D3 / 40320') for it in items), 'EI-9th (1^8,3) item missing'
assert any(it.startswith('EHcccccccccccc0 * (D1 ** 12 / 479001600') for it in items), 'EH-12th item missing'
assert any(it.startswith('EHccccccccccc0 * (D1 ** 10 * D2 / 3628800') for it in items), 'EH-11th (1^10,2) item missing'
assert any(it.startswith('EGccccccccccccc0 * (D1 ** 13 / 6227020800') for it in items), 'EG-13th item missing'
assert any(it.startswith('EGcccccccccccc0 * (D1 ** 11 * D2 / 39916800') for it in items), 'EG-12th (1^11,2) item missing'
assert any(it.startswith('EFcccccccccccccc0 * (D1 ** 14 / 87178291200') for it in items), 'EF-14th item missing'
assert any(it.startswith('EFccccccccccccc0 * (D1 ** 12 * D2 / 479001600') for it in items), 'EF-13th (1^12,2) item missing'
assert any(it.startswith('EEccccccccccccccc0 * (D1 ** 15 / 1307674368000') for it in items), 'EE-15th item missing'
assert any(it.startswith('EEcccccccccccccc0 * (D1 ** 13 * D2 / 6227020800') for it in items), 'EE-14th (1^13,2) item missing'
assert any(it.startswith('EDcccccccccccccccc0 * (D1 ** 16 / 20922789888000') for it in items), 'ED-16th item missing'
assert any(it.startswith('EDccccccccccccccc0 * (D1 ** 14 * D2 / 87178291200') for it in items), 'ED-15th (1^14,2) item missing'
assert any(it.startswith('ECccccccccccccccccc0 * (D1 ** 17 / 355687428096000') for it in items), 'EC-17th item missing'
assert any(it.startswith('ECcccccccccccccccc0 * (D1 ** 15 * D2 / 1307674368000') for it in items), 'EC-16th (1^15,2) item missing'
assert any(it.startswith('EBcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000') for it in items), 'EB-18th item missing'
assert any(it.startswith('EBccccccccccccccccc0 * (D1 ** 16 * D2 / 20922789888000') for it in items), 'EB-17th (1^16,2) item missing'
assert any(it.startswith('EAccccccccccccccccccc0 * (D1 ** 19 / 121645100408832000') for it in items), 'EA-19th first-alive item missing'
assert any(it.startswith('EAcccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000') for it in items), 'EA-18th second-time item missing'
assert any(it.startswith('Eccccccccccccccccccc0 * (D1 ** 18 * D2 / 6402373705728000') for it in items), 'E-19th second-time item missing'
assert any(it.startswith('Ecccccccccccccccccc0 * (D1 ** 17 * D3 / 355687428096000') for it in items), 'E-18th THIRD-time item missing'
assert any(it.startswith('Eccccccccccccccccc0 * (D1 ** 16 * D4 / 20922789888000') for it in items), 'E-17th FOURTH-time item missing'
assert any(it.startswith('Jcccccccccccccccccc0 * (D1 ** 17 * D4 / 355687428096000') for it in items), 'J-18th FOURTH-time item missing'
assert any(it.startswith('Zccccccccccccccccc0 * (D1 ** 16 * D6 / 20922789888000') for it in items), 'Z-17th SIXTH-time item missing'
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D8 / 1307674368000') for it in items), 'Y-16th EIGHTH-time item missing'
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D10 / 87178291200') for it in items), 'X-15th TENTH-time item missing'
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D12 / 6227020800') for it in items), 'W-14th TWELFTH-time item missing'
assert any(it.startswith('Vccccccccccccc0') for it in items), 'V-13th item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'

# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](39)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2083\u2088', lines[0]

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
    print('DBG-DFORM39:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=39 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('ESc0 * D1', "ES'(c0) first alive at d1 (the EIGHTEENTH two-char letter WITH a prime, beyond ER')"),
    ('ERcc0 * (D1 ** 2 / 2', "ER''(c0) first alive at d1^2/2 (two-char letter with a SECOND derivative beyond EQ'')"),
    ('ERc0 * D2', "ER'(c0) with the multiset (2) -- the SECOND multiset of ER' (second appearance)"),
    ('EQccc0 * (D1 ** 3 / 6', 'EQ 3rd derivative first alive (two-char letter with a THIRD derivative beyond EP3rd)'),
    ('EQcc0 * (D1 * D2', "EQ''(c0) SECOND appearance with the multiset (1,2)"),
    ('EQc0 * D3', "EQ'(c0) THIRD appearance, multiset (3)"),
    ('EPcccc0 * (D1 ** 4 / 24', 'EP 4th derivative first alive (two-char letter with a FOURTH derivative beyond EO4th)'),
    ('EPccc0 * (D1 ** 2 * D2 / 2', 'EP 3rd derivative SECOND appearance with the multiset (1,1,2)'),
    ('EPcc0 * (D1 * D3 + D2 ** 2 / 2', "EP''(c0) THIRD appearance with the multisets (1,3),(2,2)"),
    ('EPc0 * D4', "EP'(c0) FOURTH appearance, multiset (4)"),
    ('EOccccc0 * (D1 ** 5 / 120', 'EO 5th derivative first alive (two-char letter with a FIFTH derivative beyond EN5th)'),
    ('EOcccc0 * (D1 ** 3 * D2 / 6', 'EO 4th derivative SECOND appearance with the multiset (1,1,1,2)'),
    ('EOccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2', 'EO 3rd derivative THIRD appearance with the multisets (1,1,3),(1,2,2)'),
    ('EOc0 * D5', "EO'(c0) FIFTH appearance, multiset (5)"),
    ('ENcccccc0 * (D1 ** 6 / 720', 'EN 6th derivative first alive (two-char letter with a SIXTH derivative beyond EM6th)'),
    ('ENccccc0 * (D1 ** 4 * D2 / 24', 'EN 5th derivative SECOND appearance with the multiset (1,1,1,1,2)'),
    ('ENcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4', 'EN 4th derivative THIRD appearance with the multisets (1,1,1,3),(1,1,2,2)'),
    ('EMccccccc0 * (D1 ** 7 / 5040', 'EM 7th derivative first alive (two-char letter with a SEVENTH derivative beyond EL7th)'),
    ('EMcccccc0 * (D1 ** 5 * D2 / 120', 'EM 6th derivative SECOND appearance with the multiset (1,1,1,1,1,2)'),
    ('ELcccccccc0 * (D1 ** 8 / 40320', 'EL 8th derivative first alive (two-char letter with an EIGHTH derivative beyond EK8th)'),
    ('ELccccccc0 * (D1 ** 6 * D2 / 720', 'EL 7th derivative SECOND appearance with the multiset (1,1,1,1,1,1,2)'),
    ('EKccccccccc0 * (D1 ** 9 / 362880', 'EK 9th derivative first alive (two-char letter with a NINTH derivative beyond EJ9th)'),
    ('EKcccccccc0 * (D1 ** 7 * D2 / 5040', 'EK 8th derivative SECOND appearance with the multiset (1,1,1,1,1,1,1,2)'),
    ('EJcccccccccc0 * (D1 ** 10 / 3628800', 'EJ 10th derivative first alive (two-char letter with a TENTH derivative beyond EI10th)'),
    ('EJccccccccc0 * (D1 ** 8 * D2 / 40320', 'EJ 9th derivative SECOND appearance with the multiset (1^8,2)'),
    ('EIccccccccccc0 * (D1 ** 11 / 39916800', 'EI 11th derivative first alive (two-char letter with an ELEVENTH derivative beyond EH11th)'),
    ('EIcccccccccc0 * (D1 ** 9 * D2 / 362880', 'EI 10th derivative SECOND appearance with the multiset (1^9,2)'),
    ('EHcccccccccccc0 * (D1 ** 12 / 479001600', 'EH 12th derivative first alive (the EIGHTH two-char letter with a TWELFTH derivative)'),
    ('EHccccccccccc0 * (D1 ** 10 * D2 / 3628800', 'EH 11th derivative SECOND appearance with the multiset (1^10,2)'),
    ('EGccccccccccccc0 * (D1 ** 13 / 6227020800', 'EG 13th derivative first alive (the SEVENTH two-char letter with a THIRTEENTH derivative)'),
    ('EGcccccccccccc0 * (D1 ** 11 * D2 / 39916800', 'EG 12th derivative SECOND appearance with the multiset (1^11,2)'),
    ('EFcccccccccccccc0 * (D1 ** 14 / 87178291200', 'EF 14th derivative first alive (the SEVENTH two-char letter with a FOURTEENTH derivative)'),
    ('EFccccccccccccc0 * (D1 ** 12 * D2 / 479001600', 'EF 13th derivative SECOND appearance with the multiset (1^12,2)'),
    ('EEccccccccccccccc0 * (D1 ** 15 / 1307674368000', 'EE 15th derivative first alive (the SIXTH two-char letter with a FIFTEENTH derivative)'),
    ('EEcccccccccccccc0 * (D1 ** 13 * D2 / 6227020800', 'EE 14th derivative SECOND appearance with the multiset (1^13,2)'),
    ('EDcccccccccccccccc0 * (D1 ** 16 / 20922789888000', 'ED 16th derivative first alive (the FIFTH two-char letter with a SIXTEENTH derivative)'),
    ('EDccccccccccccccc0 * (D1 ** 14 * D2 / 87178291200', 'ED 15th derivative SECOND appearance with the multiset (1^14,2)'),
    ('ECccccccccccccccccc0 * (D1 ** 17 / 355687428096000', 'EC 17th derivative first alive (the FOURTH two-char letter with a SEVENTEENTH derivative)'),
    ('ECcccccccccccccccc0 * (D1 ** 15 * D2 / 1307674368000', 'EC 16th derivative SECOND appearance with the multiset (1^15,2)'),
    ('EBcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000', 'EB 18th derivative first alive (the THIRD two-char letter with an EIGHTEENTH derivative)'),
    ('EBccccccccccccccccc0 * (D1 ** 16 * D2 / 20922789888000', 'EB 17th derivative SECOND appearance with the multiset (1^16,2)'),
    ('EAccccccccccccccccccc0 * (D1 ** 19 / 121645100408832000', 'EA 19th derivative FIRST ALIVE (superscript-paren display, denominator 19!; the FIRST two-char letter with a NINETEENTH derivative, a new record -- 8th consecutive kit EC12th -> EB13th -> EA14th -> EA15th -> EA16th -> EA17th -> EA18th -> EA19th)'),
    ('EAcccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000', 'EA 18th derivative SECOND appearance with the multiset (1^17,2)'),
    ('Eccccccccccccccccccc0 * (D1 ** 18 * D2 / 6402373705728000', 'E 19th derivative SECOND appearance with the multiset (1^18,2) -- the E TRUE TOP (deg 19, first alive at n=38=2p) consumed again; E20th does NOT exist, the 2p rule exact'),
    ('Ecccccccccccccccccc0 * (D1 ** 17 * D3 / 355687428096000', 'E 18th derivative THIRD appearance with the multiset (1^17,3)'),
    ('D1 ** 16 * D2 ** 2 / 41845579776000', 'E 18th derivative SECOND multiset (1^16,2^2)'),
    ('Eccccccccccccccccc0 * (D1 ** 16 * D4 / 20922789888000', 'E 17th derivative FOURTH appearance with the multiset (1^16,4)'),
    ('D1 ** 15 * D2 * D3 / 1307674368000', 'E 17th derivative SECOND multiset (1^15,2,3)'),
    ('D1 ** 14 * D2 ** 3 / 523069747200', 'E 17th derivative THIRD multiset (1^14,2^3)'),
    ('Jcccccccccccccccccc0 * (D1 ** 17 * D4 / 355687428096000', 'J 18th derivative FOURTH appearance with the multiset (1^17,4) -- a non-first-alive consumption of the J TRUE TOP (first alive at n=36=2p)'),
    ('D1 ** 16 * D2 * D3 / 20922789888000', 'J 18th derivative SECOND multiset (1^16,2,3)'),
    ('D1 ** 15 * D2 ** 3 / 7846046208000', 'J 18th derivative THIRD multiset (1^15,2^3)'),
    ('Zccccccccccccccccc0 * (D1 ** 16 * D6 / 20922789888000', 'Z 17th derivative SIXTH appearance with the multiset (1^16,6)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D8 / 1307674368000', 'Y 16th derivative EIGHTH appearance with the multiset (1^15,8)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D10 / 87178291200', 'X 15th derivative TENTH appearance with the multiset (1^14,10)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D12 / 6227020800', 'W 14th derivative TWELFTH appearance with the multiset (1^13,12)'),
    ('Ucccccccccccc0', 'U 12th derivative (SIXTEENTH appearance, 172 multisets -- the machine is authoritative; TRUE TOP of U first alive at n=24=2p)'),
    ('ET0', 'ET(c0) bare two-char letter (position 39, two-char naming 20th application -- EA..ET)'),
    ('Tccccccccccc0', 'T 11th derivative (EIGHTEENTH appearance, 278 multisets; TRUE top of T, first alive at n=22=2p)'),
    ('D1 ** 19', 'd1^19 exponent-19 multiset (the EA19th first-alive term)'),
    ('D37', 'D-index 37 (d37 = -e38, deepest d in the n=39 equation)'),
    ('121645100408832000', 'denominator 19! (the EA19th first-alive term)'),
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
    ('Zccccccccccccccccc0', 7, 'Z17th SIXTH appearance'),
    ('Ycccccccccccccccc0', 15, 'Y16th EIGHTH appearance'),
    ('Xccccccccccccccc0', 30, 'X15th TENTH appearance'),
    ('Wcccccccccccccc0', 56, 'W14th TWELFTH appearance'),
    ('Vccccccccccccc0', 101, 'V13th FOURTEENTH appearance'),
    ('Ucccccccccccc0', 172, 'U12th SIXTEENTH appearance'),
    ('Tccccccccccc0', 278, 'T11th EIGHTEENTH appearance'),
    ('Scccccccccc0', 423, 'S10th TWENTIETH appearance'),
    ('Rccccccccc0', 598, 'R9th TWENTY-SECOND appearance'),
    ('Qcccccccc0', 764, 'Q8th TWENTY-FOURTH appearance'),
    ('Pccccccc0', 860, 'P7th TWENTY-SIXTH appearance'),
    ('Ncccccc0', 811, 'N6th TWENTY-EIGHTH appearance'),
    ('Jcccccccccccccccccc0', 3, 'J18th FOURTH appearance'),
    ('Ecccccccccccccccccc0', 2, 'E18th THIRD appearance'),
    ('Eccccccccccccccccc0', 3, 'E17th FOURTH appearance'),
    ('Eccccccccccccccccccc0', 1, 'E19th SECOND appearance'),
]:
    it = item_of(prefix)
    got = nprod(it) if it else -1
    ok = got == cnt
    print(f'  multiset count {prefix}: {got} (expect {cnt}, {desc}):'
          f' {"OK" if ok else "FAIL"}')
    match = match and ok

if reg38_ok is False:
    print('DBG-DFORM39: FAIL (n=38 regression MISMATCH)')
    raise SystemExit(1)
print('DBG-DFORM39:', 'PASS' if match else 'FAIL')

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e39-final.txt')
open(outpath, 'w', encoding='utf-8').write(dform + '\n')
print('dform-e39-final.txt written,', len(lines), 'lines')
