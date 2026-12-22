#!/usr/bin/env python3
"""gen_dbg_dform41.py -- machine-generate dbg_dform41.py (K2851 candidate).

Independent construction route (vs the e41fortyfirst.py module):
  * partitions of w into exactly r parts via the subtract-1 bijection with
    partitions of w-r into at most r parts (different recursion from the
    module's multisets()), then lexicographic sort;
  * independent dterm rendering (Counter grouping, factorial denominators);
  * full item construction for all 420 n=41 columns, cross-checked EXACT
    against ns['gen_dform'](41) before anything is emitted.

Then the assert block (~129), feature list (~73) and multiset-count wall
(18) are machine-generated, and the dbg_dform40.py machinery is spliced
around them with the n=40->n=41 replacements.
"""
import math
import os
import py_compile
from collections import Counter

D = os.path.dirname(os.path.abspath(__file__))

# ---------- load the module ----------
src = open(os.path.join(D, 'e41fortyfirst.py')).read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)
LSEQ = ns['LSEQ']
N = 41

# ---------- independent partition enumeration ----------
def parts_at_most(n, k):
    """All partitions of n into at most k parts (non-decreasing tuples),
    any order; caller sorts."""
    res = []
    def rec(minp, rem, parts):
        if rem == 0:
            res.append(tuple(parts))
            return
        if len(parts) == k:
            return
        for p in range(minp, rem + 1):
            rec(p, rem - p, parts + [p])
    if n < 0:
        return []
    rec(1, n, [])
    return res

def multisets_ind(w, r):
    """Partitions of w into exactly r parts, lexicographic order.
    Bijection: subtract 1 from each part -> partition of w-r into <= r parts."""
    if r == 0:
        return [()]
    if w < r:
        return []
    out = set()
    for q in parts_at_most(w - r, r):
        out.add(tuple(sorted(tuple(v + 1 for v in q) + (1,) * (r - len(q)))))
    return sorted(out)

def dterm_ind(ms):
    if not ms:
        return '1'
    cnt = Counter(ms)
    parts = [f'D{v}' if c == 1 else f'D{v} ** {c}' for v, c in sorted(cnt.items())]
    core = ' * '.join(parts)
    den = 1
    for c in cnt.values():
        den *= math.factorial(c)
    return core if den == 1 else core + f' / {den}'

def item_ind(p, r, n=N):
    letter = LSEQ[p]
    cn = letter + 'c' * r + '0'
    if r == 0:
        return cn
    mss = multisets_ind(n - p, r)
    if r == 1:
        return f'{cn} * {dterm_ind(mss[0])}'
    return f'{cn} * (' + ' + '.join(dterm_ind(ms) for ms in mss) + ')'

# ---------- cross-checks against the module ----------
cols = ns['eq_groups'](N)
for p, r, mss in cols:
    assert multisets_ind(N - p, r) == mss, ('multisets mismatch', p, r)
print(f'cross-check 1: multisets_ind == module multisets for all {len(cols)} columns')

expr = ns['gen_dform'](N)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
machine_items = [it for it in body if it]
mine = [item_ind(p, r) for p, r, _ in cols]
assert machine_items == mine, 'item construction order/content mismatch'
print(f'cross-check 2: all {len(mine)} items EXACT (content and order)')

# regression availability: gen_dform_unicode(40) must reproduce the published file
pub = open(os.path.join(D, 'dform-e40-final.txt'), encoding='utf-8').read()
assert ns['gen_dform_unicode'](40) + '\n' == pub, 'n=40 unicode regression mismatch in generator'
print('cross-check 3: gen_dform_unicode(40) reproduces published dform-e40-final.txt')

# ---------- helpers for generated text ----------
def ords(r):
    return {1: 'prime', 2: '2nd', 3: '3rd'}.get(r, f'{r}th')

def ordw(r):
    return {1: 'FIRST', 2: 'SECOND', 3: 'THIRD', 4: 'FOURTH', 5: 'FIFTH',
            6: 'SIXTH', 7: 'SEVENTH', 8: 'EIGHTH', 9: 'NINTH', 10: 'TENTH',
            11: 'ELEVENTH', 12: 'TWELFTH', 13: 'THIRTEENTH', 14: 'FOURTEENTH',
            15: 'FIFTEENTH', 16: 'SIXTEENTH', 17: 'SEVENTEENTH',
            18: 'EIGHTEENTH', 19: 'NINETEENTH', 20: 'TWENTIETH'}.get(r, f'{r}th')

def ms_str(ms):
    cnt = Counter(ms)
    parts = []
    for v in sorted(cnt):
        c = cnt[v]
        if v == 1:
            parts.append(f'1^{c}' if c > 1 else '1')
        else:
            parts.append(f'{v}^{c}' if c > 1 else f'{v}')
    return '(' + ','.join(parts) + ')'

def cn_of(letter, r):
    return letter + 'c' * r + '0'

def pin_of(letter, r, full=True):
    """Full item text (or first-term prefix) for the assert/feature pins."""
    p = LSEQ.index(letter)
    mss = multisets_ind(N - p, r)
    cn = cn_of(letter, r)
    if r == 1:
        return f'{cn} * {dterm_ind(mss[0])}'
    s = f'{cn} * (' + dterm_ind(mss[0])
    if full:
        s += ''.join(' + ' + dterm_ind(ms) for ms in mss[1:]) + ')'
    return s

POS = {LSEQ[i]: i for i in range(1, len(LSEQ))}
def weight(letter):
    return N - POS[letter]
def count_of(letter, r):
    return len(multisets_ind(weight(letter), r))

# ---------- assert block ----------
# Rule (n=40 kit convention, shifted to n=41 weights):
#  * letters EU..EN: every order column (all counts <= 5) -- full pin
#  * EM, EL, EK: orders with count <= 5 -- full pin
#  * EJ..EB: top-5 orders + prime -- full pin (all have count <= 5)
#  * EA: r=20 (2nd time), 19, 18, 17 + prime
#  * E: r=19 (4th time), 18 (5th), 17 (6th, first-term prefix), prime
#  * J: r=18 (6th time, first-term prefix), prime
#  * Z, Y, X, W: true-top column, first-multiset prefix
#  * V, U, T: true-top column, const-name prefix only
assert_lines = []
def emit_assert(letter, r, note, full=True):
    pin = pin_of(letter, r, full=full)
    assert_lines.append(
        f"assert any(it.startswith('{pin}') for it in items), "
        f"'{letter}-{ords(r)} item missing'"
        + (f'  # {note}' if note else ''))

# EU..EN: all orders
for letter in ['EU', 'ET', 'ES', 'ER', 'EQ', 'EP', 'EO', 'EN']:
    w = weight(letter)
    top = min(POS[letter], w)
    for r in range(top, 0, -1):
        first = (r == top)
        note = f'{letter} {ordw(r).lower()} derivative ' + (
            'FIRST ALIVE' if first else f'{ordw(N - POS[letter] - r + 1).lower()} appearance')
        emit_assert(letter, r, note)
# EM, EL, EK: count<=5 orders
for letter in ['EM', 'EL', 'EK']:
    w = weight(letter)
    top = min(POS[letter], w)
    for r in range(top, 0, -1):
        if count_of(letter, r) <= 5:
            emit_assert(letter, r, '')
# EJ..EB: top-5 + prime
for letter in ['EJ', 'EI', 'EH', 'EG', 'EF', 'EE', 'ED', 'EC', 'EB']:
    w = weight(letter)
    top = min(POS[letter], w)
    for r in list(range(top, top - 5, -1)) + [1]:
        emit_assert(letter, r, '')
# EA
for r in [20, 19, 18, 17, 1]:
    emit_assert('EA', r, '')
# E
emit_assert('E', 19, 'E 19th FOURTH time (TRUE TOP consumed again)')
emit_assert('E', 18, 'E 18th FIFTH time')
emit_assert('E', 17, 'E 17th SIXTH time (7 multisets, first-term pin)', full=False)
emit_assert('E', 1, '')
# J
emit_assert('J', 18, 'J 18th SIXTH time (TRUE TOP consumed again, 7 multisets)', full=False)
emit_assert('J', 1, '')
# Z, Y, X, W: true-top first-multiset prefix
for letter in ['Z', 'Y', 'X', 'W']:
    emit_assert(letter, POS[letter], f'{letter} true-top column', full=False)
# V, U, T: const-name only
for letter in ['V', 'U', 'T']:
    r = POS[letter]
    cn = cn_of(letter, r)
    assert_lines.append(
        f"assert any(it.startswith('{cn}') for it in items), "
        f"'{letter}-{ords(r)} item missing'")
print(f'assert block: {len(assert_lines)} asserts')

# ---------- feature list ----------
feats = []
def feat(pin, desc):
    feats.append((pin, desc))

feat(pin_of('EU', 1),
     "EU'(c0) first alive at d1 (the TWENTIETH two-char letter derivative WITH a prime, beyond ET')")
feat(pin_of('ET', 2),
     "ET''(c0) first alive at d1^2/2 (the 17th two-char letter with a SECOND derivative, beyond ES'')")
feat(pin_of('ET', 1),
     "ET'(c0) SECOND appearance with the multiset (2)")
feat(pin_of('ES', 3),
     'ES 3rd derivative first alive (two-char letter with a THIRD derivative, beyond ER3rd)')
feat(pin_of('ES', 2),
     "ES''(c0) SECOND appearance with the multiset (1,2)")
feat(pin_of('ES', 1),
     "ES'(c0) THIRD appearance, multiset (3)")
feat(pin_of('ER', 4),
     'ER 4th derivative first alive (two-char letter with a FOURTH derivative, beyond EQ4th)')
feat(pin_of('ER', 3),
     'ER 3rd derivative SECOND appearance with the multiset (1,1,2)')
feat(pin_of('ER', 2),
     "ER''(c0) THIRD appearance with the multisets (1,3),(2,2)")
feat(pin_of('ER', 1),
     "ER'(c0) FOURTH appearance, multiset (4)")
feat(pin_of('EQ', 5),
     'EQ 5th derivative first alive (two-char letter with a FIFTH derivative, beyond EP5th)')
feat(pin_of('EQ', 4),
     'EQ 4th derivative SECOND appearance with the multiset (1,1,1,2)')
feat(pin_of('EQ', 3),
     'EQ 3rd derivative THIRD appearance with the multisets (1,1,3),(1,2,2)')
feat(pin_of('EQ', 2),
     "EQ''(c0) FOURTH appearance with the multisets (1,4),(2,3)")
feat(pin_of('EQ', 1),
     "EQ'(c0) FIFTH appearance, multiset (5)")
feat(pin_of('EP', 6),
     'EP 6th derivative first alive (two-char letter with a SIXTH derivative, beyond EO6th)')
feat(pin_of('EP', 5),
     'EP 5th derivative SECOND appearance with the multiset (1,1,1,1,2)')
feat(pin_of('EP', 4),
     'EP 4th derivative THIRD appearance with the multisets (1,1,1,3),(1,1,2,2)')
feat(pin_of('EP', 3),
     'EP 3rd derivative FOURTH appearance with the multisets (1,1,4),(1,2,3),(2,2,2)')
feat(pin_of('EP', 2),
     "EP''(c0) FIFTH appearance with the multisets (1,5),(2,4),(3,3)")
feat(pin_of('EP', 1),
     "EP'(c0) SIXTH appearance, multiset (6)")
feat(pin_of('EO', 7),
     'EO 7th derivative first alive (two-char letter with a SEVENTH derivative, beyond EN7th)')
feat(pin_of('EO', 6),
     'EO 6th derivative SECOND appearance with the multiset (1^5,2)')
feat(pin_of('EN', 8),
     'EN 8th derivative first alive (two-char letter with an EIGHTH derivative, beyond EM8th)')
feat(pin_of('EN', 7),
     'EN 7th derivative SECOND appearance with the multiset (1^6,2)')
feat(pin_of('EM', 9),
     'EM 9th derivative first alive (two-char letter with a NINTH derivative, beyond EL9th)')
feat(pin_of('EM', 8),
     'EM 8th derivative SECOND appearance with the multiset (1^7,2)')
feat(pin_of('EL', 10),
     'EL 10th derivative first alive (two-char letter with a TENTH derivative, beyond EK10th)')
feat(pin_of('EL', 9),
     'EL 9th derivative SECOND appearance with the multiset (1^8,2)')
feat(pin_of('EK', 11),
     'EK 11th derivative first alive (two-char letter with an ELEVENTH derivative, beyond EJ11th)')
feat(pin_of('EK', 10),
     'EK 10th derivative SECOND appearance with the multiset (1^9,2)')
feat(pin_of('EJ', 12),
     'EJ 12th derivative first alive (two-char letter with a TWELFTH derivative, beyond EI12th)')
feat(pin_of('EJ', 11),
     'EJ 11th derivative SECOND appearance with the multiset (1^10,2)')
feat(pin_of('EI', 13),
     'EI 13th derivative first alive (two-char letter with a THIRTEENTH derivative, beyond EH13th)')
feat(pin_of('EI', 12),
     'EI 12th derivative SECOND appearance with the multiset (1^11,2)')
feat(pin_of('EH', 14),
     'EH 14th derivative first alive (two-char letter with a FOURTEENTH derivative, beyond EG14th)')
feat(pin_of('EH', 13),
     'EH 13th derivative SECOND appearance with the multiset (1^12,2)')
feat(pin_of('EG', 15),
     'EG 15th derivative first alive (two-char letter with a FIFTEENTH derivative, beyond EF15th)')
feat(pin_of('EG', 14),
     'EG 14th derivative SECOND appearance with the multiset (1^13,2)')
feat(pin_of('EF', 16),
     'EF 16th derivative first alive (the ELEVENTH two-char letter with a SIXTEENTH derivative)')
feat(pin_of('EF', 15),
     'EF 15th derivative SECOND appearance with the multiset (1^14,2)')
feat(pin_of('EE', 17),
     'EE 17th derivative first alive (the TENTH two-char letter with a SEVENTEENTH derivative)')
feat(pin_of('EE', 16),
     'EE 16th derivative SECOND appearance with the multiset (1^15,2)')
feat(pin_of('ED', 18),
     'ED 18th derivative first alive (the NINTH two-char letter with an EIGHTEENTH derivative)')
feat(pin_of('ED', 17),
     'ED 17th derivative SECOND appearance with the multiset (1^16,2)')
feat(pin_of('EC', 19),
     'EC 19th derivative first alive (the EIGHTH two-char letter with a NINETEENTH derivative)')
feat(pin_of('EC', 18),
     'EC 18th derivative SECOND appearance with the multiset (1^17,2)')
feat(pin_of('EB', 20),
     'EB 20th derivative FIRST ALIVE (superscript-paren display, denominator 20!; the SECOND '
     'two-char letter with a TWENTIETH derivative, extending the record chain EC12th -> ... -> '
     'EA20th -> EB20th to an ELEVENTH column; NOT a 2p point -- the EB TRUE TOP EB21st is first '
     'alive at n=42=2p)')
feat(pin_of('EB', 19),
     'EB 19th derivative SECOND appearance with the multiset (1^18,2)')
feat(pin_of('EA', 20),
     'EA 20th derivative SECOND appearance with the multiset (1^19,2) -- the ELEVENTH '
     'NON-first-alive consumption of a TRUE TOP letter (the EA TRUE TOP first alive at n=40=2p, '
     're-consumed one order up)')
feat(pin_of('EA', 19),
     'EA 19th derivative THIRD appearance with the multiset (1^18,3)')
# E cascade: 19th FOURTH time (3 multisets), 18th FIFTH time (3), 17th SIXTH time (7)
_e19 = multisets_ind(22, 19)
_e18 = multisets_ind(22, 18)
feat(cn_of('E', 19) + ' * (' + dterm_ind(_e19[0]),
     'E 19th derivative FOURTH appearance with the multiset (1^18,4) -- the TENTH '
     'NON-first-alive consumption of a TRUE TOP letter (the E TRUE TOP, deg 19, first alive at '
     'n=38=2p, consumed again); E20th does NOT exist, the 2p rule exact')
feat(dterm_ind(_e19[1]), 'E 19th derivative SECOND multiset (1^17,2,3)')
feat(dterm_ind(_e19[2]), 'E 19th derivative THIRD multiset (1^16,2^3)')
feat(cn_of('E', 18) + ' * (' + dterm_ind(_e18[0]),
     'E 18th derivative FIFTH appearance with the multiset (1^17,5)')
feat(dterm_ind(_e18[1]), 'E 18th derivative SECOND multiset (1^16,2,4)')
feat(dterm_ind(_e18[2]), 'E 18th derivative THIRD multiset (1^16,3,3)')
_e17 = multisets_ind(22, 17)
feat(cn_of('E', 17) + ' * (' + dterm_ind(_e17[0]),
     'E 17th derivative SIXTH appearance with the multiset (1^12,2^5)')
feat(dterm_ind(_e17[1]), 'E 17th derivative SECOND multiset (1^13,2^3,3)')
# J 18th SIXTH time (7 multisets)
_j18 = multisets_ind(23, 18)
feat(cn_of('J', 18) + ' * (' + dterm_ind(_j18[0]),
     'J 18th derivative SIXTH appearance with the multiset (1^17,6) -- a non-first-alive '
     'consumption of the J TRUE TOP (first alive at n=36=2p)')
feat(dterm_ind(_j18[1]), 'J 18th derivative SECOND multiset (1^16,2,5)')
# deep true-top columns
feat(pin_of('Z', 17, full=False),
     'Z 17th derivative EIGHTH appearance with the multiset (1^16,8)')
feat(pin_of('Y', 16, full=False),
     'Y 16th derivative TENTH appearance with the multiset (1^15,10)')
feat(pin_of('X', 15, full=False),
     'X 15th derivative TWELFTH appearance with the multiset (1^14,12)')
feat(pin_of('W', 14, full=False),
     'W 14th derivative FOURTEENTH appearance with the multiset (1^13,14)')
feat(cn_of('U', 12),
     'U 12th derivative (EIGHTEENTH appearance, 285 multisets -- the machine is authoritative; '
     'TRUE TOP of U first alive at n=24=2p)')
feat(cn_of('T', 11),
     'T 11th derivative (TWENTIETH appearance, 445 multisets; TRUE top of T, first alive at '
     'n=22=2p)')
feat('EV0',
     'EV(c0) bare two-char letter (position 41, two-char naming 22nd application -- EA..EV)')
feat('D1 ** 20', 'd1^20 exponent-20 multiset (the EB20th first-alive term)')
feat('D39', 'D-index 39 (d39 = -e40, deepest d in the n=41 equation)')
feat('2432902008176640000', 'denominator 20! (the EB20th first-alive term)')
print(f'feature list: {len(feats)} features')

# sanity: every assert pin must be a prefix of some machine item
for line in assert_lines:
    pin = line.split("it.startswith('", 1)[1].split("')", 1)[0]
    assert any(it.startswith(pin) for it in machine_items), ('assert pin fails', pin)
print('assert pins: all present in machine items')

# sanity: every feature pin must be a substring of the joined machine items
flat_machine = ' '.join(machine_items)
for pin, _ in feats:
    assert pin in flat_machine, ('feature pin not in machine items', pin)
print('feature pins: all present in machine items')

# ---------- multiset-count wall ----------
wall = [
    ('Z', 17, 15, 'Z17th EIGHTH appearance'),
    ('Y', 16, 30, 'Y16th TENTH appearance'),
    ('X', 15, 56, 'X15th TWELFTH appearance'),
    ('W', 14, 101, 'W14th FOURTEENTH appearance'),
    ('V', 13, 174, 'V13th SIXTEENTH appearance'),
    ('U', 12, 285, 'U12th EIGHTEENTH appearance'),
    ('T', 11, 445, 'T11th TWENTIETH appearance'),
    ('S', 10, 653, 'S10th TWENTY-SECOND appearance'),
    ('R', 9, 887, 'R9th TWENTY-FOURTH appearance'),
    ('Q', 8, 1090, 'Q8th TWENTY-SIXTH appearance'),
    ('P', 7, 1175, 'P7th TWENTY-EIGHTH appearance'),
    ('N', 6, 1057, 'N6th THIRTIETH appearance'),
    ('J', 18, 7, 'J18th SIXTH appearance'),
    ('E', 19, 3, 'E19th FOURTH appearance'),
    ('E', 18, 5, 'E18th FIFTH appearance'),
    ('E', 17, 7, 'E17th SIXTH appearance'),
    ('EA', 20, 1, 'EA20th SECOND appearance'),
    ('EB', 20, 1, 'EB20th FIRST appearance'),
]
for letter, r, cnt, _ in wall:
    assert count_of(letter, r) == cnt, ('wall count mismatch', letter, r)
print(f'count wall: {len(wall)} entries (independent DP == emitted counts)')

# ---------- splice into the dbg_dform40.py machinery ----------
old = open(os.path.join(D, 'dbg_dform40.py'), encoding='utf-8').read()

i_imp = old.index('import hashlib')
i_src = old.index('# ---- source items (ASCII, multiset route) ----')
i_uni = old.index('# ---- Unicode D-form (published rendering) ----')
i_feat = old.index('# spot-check the new n=40 display features survived the roundtrip')

sec_b = old[i_imp:i_src]
sec_d = old[i_uni:i_feat]

# section B replacements (module + regression)
sec_b = sec_b.replace('/home/user/work/e40lambda/', '/home/user/work/dbg_dform41/')
sec_b = sec_b.replace('e40fortieth', 'e41fortyfirst')
sec_b = sec_b.replace('dform-e39-final.txt', 'dform-e40-final.txt')
sec_b = sec_b.replace('e39_final', 'e40_final')
sec_b = sec_b.replace('reg39_ok', 'reg40_ok')
sec_b = sec_b.replace('regen39', 'regen40')
sec_b = sec_b.replace('f5389ab0', '399c495a')
sec_b = sec_b.replace('n=39 regression', 'n=40 regression')
sec_b = sec_b.replace("ns['gen_dform_unicode'](39)", "ns['gen_dform_unicode'](40)")
assert 'e41fortyfirst' in sec_b and 'reg40_ok' in sec_b and '399c495a' in sec_b

# section D replacements (unicode target n=41)
sec_d = sec_d.replace("dform = ns['gen_dform_unicode'](40)", "dform = ns['gen_dform_unicode'](41)")
sec_d = sec_d.replace('d\\u2083\\u2089', 'd\\u2084\\u2080')
sec_d = sec_d.replace('DBG-DFORM40', 'DBG-DFORM41')
assert "gen_dform_unicode'](41)" in sec_d and '\\u2084\\u2080' in sec_d

header = '''# Third wall for the e41 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=41 equation (multiset route,
# gen_dform(41)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=41: TWO-CHAR letter with a prime beyond ET' (EU', position
# 40 -- the TWENTIETH two-char letter derivative with a prime), TWO-CHAR
# letter with a SECOND derivative beyond ES'' (ET'', position 39),
# TWO-CHAR letter with a THIRD derivative beyond ER3rd (ES3rd, position
# 38), the new derivative columns ER4th (37), EQ5th (36), EP6th (35),
# EO7th (34), EN8th (33), EM9th (32), EL10th (31), EK11th (30), EJ12th
# (29), EI13th (28), EH14th (27), EG15th (26), EF16th (25), EE17th
# (24), ED18th (23), EC19th (22), EB20th (21) -- the SECOND two-char
# letter with a TWENTIETH derivative, extending the record chain EC12th
# -> ... -> EA20th -> EB20th to an ELEVENTH column (NOT a 2p point: the
# EB TRUE TOP EB21st is first alive at n=42=2p), SECOND-appearance
# columns ET' (multiset (2)), ES'' ((1,2)), ER3rd ((1,1,2)), EQ4th
# ((1,1,1,2)), EP5th ((1^4,2)), EO6th ((1^5,2)), EN7th ((1^6,2)),
# EM8th ((1^7,2)), EL9th ((1^8,2)), EK10th ((1^9,2)), EJ11th
# ((1^10,2)), EI12th ((1^11,2)), EH13th ((1^12,2)), EG14th ((1^13,2)),
# EF15th ((1^14,2)), EE16th ((1^15,2)), ED17th ((1^16,2)), EC18th
# ((1^17,2)), EB19th ((1^18,2)), THIRD-appearance columns ES' (3),
# ER'' ((1,3),(2,2)), EQ3rd ((1,1,3),(1,2,2)), EP4th, EO5th, FOURTH
# and higher appearance columns (ER' (4), EQ'' ((1,4),(2,3)), EQ' (5),
# EP'' ((1,5),(2,4),(3,3)), EP' (6), EO'' ...), EA20th SECOND
# appearance (multiset (1^19,2) -- the ELEVENTH NON-first-alive
# consumption of a TRUE TOP letter: the EA TRUE TOP, first alive at
# n=40=2p, re-consumed one order up), EA19th THIRD appearance
# ((1^18,3)), E19th FOURTH appearance (3 multisets (1^18,4),(1^17,2,3),
# (1^16,2^3) -- the TENTH NON-first-alive TRUE TOP consumption; E20th
# does NOT exist, E deg 19, the 2p rule exact), E18th FIFTH appearance
# (5 multisets (1^17,5),(1^16,2,4),(1^16,3,3),(1^15,2^2,3),(1^14,2^4)),
# E17th SIXTH appearance (7 multisets), J18th SIXTH
# appearance (7 multisets -- the J TRUE TOP first alive at n=36=2p
# consumed again), Z(17th) EIGHTH appearance (15 multisets), Y(16th)
# TENTH (30), X(15th) TWELFTH (56), W(14th) FOURTEENTH (101), V(13th)
# SIXTEENTH (134 -> 174), U(12th) EIGHTEENTH (285), T(11th) TWENTIETH
# (445), S(10th) TWENTY-SECOND (653), R(9th) TWENTY-FOURTH (887), Q(8th)
# TWENTY-SIXTH (1090), P(7th) TWENTY-EIGHTH (1175), N(6th) THIRTIETH
# (1057), bare EV (position 41, two-char naming 22nd application --
# EA..EV), d-exponent up to 20 (d1^20 in the EB20th first-alive term),
# D-index up to 39 (d39 = -e40), denominator up to 20! =
# 2432902008176640000.
# The n=40 regression (published dform byte-exact, sha256-pinned in the
# e40/e41 kit MANIFESTs) runs in section (0) below; here the n=41
# roundtrip is the wall.
'''

sec_c = '''# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](41)
body = [b.strip().lstrip('+').strip() for b in expr.split('\\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D39'), items[0][:40]
assert items[-1] == 'EV0', items[-1]
''' + '\n'.join(assert_lines) + '\n'

feat_lines = []
def q(s):
    if "'" in s:
        assert '"' not in s, s
        return '"' + s + '"'
    return "'" + s + "'"
for pin, desc in feats:
    feat_lines.append(f"    ({q(pin)},\n     {q(desc)}),")
sec_e = '''# spot-check the new n=41 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
''' + '\n'.join(feat_lines) + '''
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

'''

wall_lines = []
for letter, r, cnt, desc in wall:
    wall_lines.append(f"    ('{cn_of(letter, r)}', {cnt}, '{desc}'),")
sec_f = '''# ---- programmatic multiset-count wall (top letters, machine counts) ----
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
''' + '\n'.join(wall_lines) + '''
]:
    it = item_of(prefix)
    got = nprod(it) if it else -1
    ok = got == cnt
    print(f'  multiset count {prefix}: {got} (expect {cnt}, {desc}):'
          f' {"OK" if ok else "FAIL"}')
    match = match and ok

if reg40_ok is False:
    print('DBG-DFORM41: FAIL (n=40 regression MISMATCH)')
    raise SystemExit(1)
print('DBG-DFORM41:', 'PASS' if match else 'FAIL')
if not match:
    raise SystemExit(1)

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e41-final.txt')
open(outpath, 'w', encoding='utf-8').write(dform + '\\n')
print('dform-e41-final.txt written,', len(lines), 'lines')
'''

new = header + sec_b + sec_c + sec_d + sec_e + sec_f
outpath = os.path.join(D, 'dbg_dform41.py')
open(outpath, 'w', encoding='utf-8').write(new)
py_compile.compile(outpath, doraise=True)
print(f'WROTE {outpath}: {len(new.splitlines())} lines, py_compile OK')
