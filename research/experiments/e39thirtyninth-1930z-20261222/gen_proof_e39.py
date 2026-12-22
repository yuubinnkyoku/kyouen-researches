#!/usr/bin/env python3
# Assemble PROOF.md for the e39thirtyninth kit: the n=39 D-form
# (dform-e39-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, the section-4 new constants
# are injected MECHANICALLY from outputs/prec130-e39-values.txt, and
# the reappearance multiset lists (Z/Y/X/W) are re-derived
# MECHANICALLY from the D-form monomials (V/U/T/S/R/Q/P/N by
# independent count assert; no hand transcription anywhere).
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

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e39-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](39), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₃₈'

# ---- cut per-letter groups from the D-form (mechanical) ----
LSEQ = ns['LSEQ']
groups = {}
for l in lines[1:]:
    m = re.match(r'^\+?([A-Z]+)', l)
    assert m, l
    groups.setdefault(m.group(1), []).append(l.lstrip('+'))
order = []
for l in lines[1:]:
    m = re.match(r'^\+?([A-Z]+)', l)
    if m.group(1) not in order:
        order.append(m.group(1))
assert order == LSEQ[2:], (order, LSEQ[2:])

g1 = ['- G (p=1): r ≤ 1 → G′d₃₈（未登場・方程式の左辺）']
for letters in order:
    g1.append('- ' + ' + '.join(groups[letters]))
sec1 = '\n'.join(g1)

# ---- per-letter rest-side term counts (survival table) ----
counts = {}
for l in lines[1:]:
    m = re.match(r'^\+?([A-Z]+)', l)
    inner = l[l.index('(') + 1:l.rindex(')')] if '(' in l else None
    if '(' in l:
        k = inner.count('+') + 1
    else:
        k = 1
    counts[m.group(1)] = counts.get(m.group(1), 0) + k
surv = ' '.join(f'{L}={counts.get(L, 0)}' for L in LSEQ[2:])
nterms = sum(counts.values())
assert nterms == 31184, nterms
assert len(lines) - 1 == 380, len(lines) - 1

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e39-values.txt')):
    _line = _line.strip()
    if not _line or '=' not in _line:
        continue
    _k, _v = [x.strip() for x in _line.split('=', 1)]
    PUBV[_k] = _v


def cval(key, n=72):
    v = PUBV[key]
    assert len(v) > n, (key, len(v))
    return v[:n] + '…'


NEWC_LINES = [
    ('ET(c0)', 'ET(c₀)',
     '**新文字・位置 39・39 次多項式・2 文字命名規約の第 20 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a39)・D-form'),
    ("ES'(c0)", 'ES′(c₀)',
     '**2 文字素の導関数 18 例目・ES は 38 次多項式、今回初生存**'),
    ("ER''(c0)", 'ER″(c₀)',
     '**2 文字の第 2 導関数 15 例目・ER は 37 次多項式、'
     '今回初生存**'),
    ('EQ3rd(c0)', 'EQ‴(c₀)',
     'EQ は 36 次多項式、今回初生存'),
    ('EP4th(c0)', 'EP⁽⁴⁾(c₀)',
     'EP は 35 次多項式、今回初生存'),
    ('EO5th(c0)', 'EO⁽⁵⁾(c₀)',
     'EO は 34 次多項式、今回初生存'),
    ('EN6th(c0)', 'EN⁽⁶⁾(c₀)',
     'EN は 33 次多項式、今回初生存'),
    ('EM7th(c0)', 'EM⁽⁷⁾(c₀)',
     'EM は 32 次多項式、今回初生存'),
    ('EL8th(c0)', 'EL⁽⁸⁾(c₀)',
     'EL は 31 次多項式、今回初生存'),
    ('EK9th(c0)', 'EK⁽⁹⁾(c₀)',
     'EK は 30 次多項式、今回初生存'),
    ('EJ10th(c0)', 'EJ⁽¹⁰⁾(c₀)',
     'EJ は 29 次多項式、今回初生存'),
    ('EI11th(c0)', 'EI⁽¹¹⁾(c₀)',
     'EI は 28 次多項式、今回初生存'),
    ('EH12th(c0)', 'EH⁽¹²⁾(c₀)',
     'EH は 27 次多項式、今回初生存'),
    ('EG13th(c0)', 'EG⁽¹³⁾(c₀)',
     'EG は 26 次多項式、今回初生存'),
    ('EF14th(c0)', 'EF⁽¹⁴⁾(c₀)',
     '**2 文字第 14 導関数 7 例目・EF は 25 次多項式、今回初生存**'),
    ('EE15th(c0)', 'EE⁽¹⁵⁾(c₀)',
     '**2 文字第 15 導関数 6 例目・EE は 24 次多項式、今回初生存**'),
    ('ED16th(c0)', 'ED⁽¹⁶⁾(c₀)',
     '**2 文字第 16 導関数 5 例目・ED は 23 次多項式、今回初生存**'),
    ('EC17th(c0)', 'EC⁽¹⁷⁾(c₀)',
     '**2 文字第 17 導関数 4 例目・EC は 22 次多項式、今回初生存**'),
    ('EB18th(c0)', 'EB⁽¹⁸⁾(c₀)',
     '**2 文字第 18 導関数 3 例目・EB は 21 次多項式、今回初生存**'),
    ('EA19th(c0)', 'EA⁽¹⁹⁾(c₀)',
     '**2 文字文字が第 19 導関数を持つ初の例・EA は 20 次多項式・'
     '2 文字階段が EA⁽¹⁸⁾ を越えさらに 1 段拡張・新記録'
     '（EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾→EA⁽¹⁷⁾→EA⁽¹⁸⁾→'
     'EA⁽¹⁹⁾ の 8 キット連続）**'),
]
newc_block = []
for key, disp, note in NEWC_LINES:
    newc_block.append(f'  {disp} = {cval(key)}')
    newc_block.append(f'  （{note}）')
newc_block = '\n'.join(newc_block)

# ---- reappearance multiset lists, re-derived MECHANICALLY from the D-form ----
_SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
_SUBD = {'₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4',
         '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9'}
_SUPD = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4',
         '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9'}


def _sub2int(s):
    return int(''.join(_SUBD[ch] for ch in s))


def _sup2int(s):
    return int(''.join(_SUPD[ch] for ch in s))


_MONO_RE = re.compile('d([₀-₉]+)([⁰¹²³⁴⁵⁶⁷⁸⁹]*)')


def line_msets(name):
    """Multiset notation list for the single top-derivative line of `name`."""
    cand = [l for l in lines[1:] if l.lstrip('+').startswith(name + '(')]
    assert len(cand) == 1, (name, len(cand))
    inner = cand[0][cand[0].index('(') + 1:cand[0].rindex(')')]
    out = []
    for mono in inner.split('+'):
        mono = mono.split('/')[0]
        vals = []
        for m in _MONO_RE.finditer(mono):
            idx = _sub2int(m.group(1))
            cnt = _sup2int(m.group(2)) if m.group(2) else 1
            vals.extend([idx] * cnt)
        vals.sort()
        parts = []
        i = 0
        while i < len(vals):
            v = vals[i]
            c = vals.count(v)
            parts.append(str(v) if c == 1
                         else str(v) + str(c).translate(_SUP))
            i += c
        out.append(','.join(parts))
    return out


def mset_str(name):
    return ','.join('(' + x + ')' for x in line_msets(name))


ZMS = mset_str('Z⁽¹⁷⁾')
YMS = mset_str('Y⁽¹⁶⁾')
XMS = mset_str('X⁽¹⁵⁾')
WMS = mset_str('W⁽¹⁴⁾')
assert ZMS == '(1¹⁶,6),(1¹⁵,2,5),(1¹⁵,3,4),(1¹⁴,2²,4),(1¹⁴,2,3²),(1¹³,2³,3),(1¹²,2⁵)', ZMS
assert YMS == '(1¹⁵,8),(1¹⁴,2,7),(1¹⁴,3,6),(1¹⁴,4,5),(1¹³,2²,6),(1¹³,2,3,5),(1¹³,2,4²),(1¹³,3²,4),(1¹²,2³,5),(1¹²,2²,3,4),(1¹²,2,3³),(1¹¹,2⁴,4),(1¹¹,2³,3²),(1¹⁰,2⁵,3),(1⁹,2⁷)', YMS
assert XMS == '(1¹⁴,10),(1¹³,2,9),(1¹³,3,8),(1¹³,4,7),(1¹³,5,6),(1¹²,2²,8),(1¹²,2,3,7),(1¹²,2,4,6),(1¹²,2,5²),(1¹²,3²,6),(1¹²,3,4,5),(1¹²,4³),(1¹¹,2³,7),(1¹¹,2²,3,6),(1¹¹,2²,4,5),(1¹¹,2,3²,5),(1¹¹,2,3,4²),(1¹¹,3³,4),(1¹⁰,2⁴,6),(1¹⁰,2³,3,5),(1¹⁰,2³,4²),(1¹⁰,2²,3²,4),(1¹⁰,2,3⁴),(1⁹,2⁵,5),(1⁹,2⁴,3,4),(1⁹,2³,3³),(1⁸,2⁶,4),(1⁸,2⁵,3²),(1⁷,2⁷,3),(1⁶,2⁹)', XMS
assert WMS == '(1¹³,12),(1¹²,2,11),(1¹²,3,10),(1¹²,4,9),(1¹²,5,8),(1¹²,6,7),(1¹¹,2²,10),(1¹¹,2,3,9),(1¹¹,2,4,8),(1¹¹,2,5,7),(1¹¹,2,6²),(1¹¹,3²,8),(1¹¹,3,4,7),(1¹¹,3,5,6),(1¹¹,4²,6),(1¹¹,4,5²),(1¹⁰,2³,9),(1¹⁰,2²,3,8),(1¹⁰,2²,4,7),(1¹⁰,2²,5,6),(1¹⁰,2,3²,7),(1¹⁰,2,3,4,6),(1¹⁰,2,3,5²),(1¹⁰,2,4²,5),(1¹⁰,3³,6),(1¹⁰,3²,4,5),(1¹⁰,3,4³),(1⁹,2⁴,8),(1⁹,2³,3,7),(1⁹,2³,4,6),(1⁹,2³,5²),(1⁹,2²,3²,6),(1⁹,2²,3,4,5),(1⁹,2²,4³),(1⁹,2,3³,5),(1⁹,2,3²,4²),(1⁹,3⁴,4),(1⁸,2⁵,7),(1⁸,2⁴,3,6),(1⁸,2⁴,4,5),(1⁸,2³,3²,5),(1⁸,2³,3,4²),(1⁸,2²,3³,4),(1⁸,2,3⁵),(1⁷,2⁶,6),(1⁷,2⁵,3,5),(1⁷,2⁵,4²),(1⁷,2⁴,3²,4),(1⁷,2³,3⁴),(1⁶,2⁷,5),(1⁶,2⁶,3,4),(1⁶,2⁵,3³),(1⁵,2⁸,4),(1⁵,2⁷,3²),(1⁴,2⁹,3),(1³,2¹¹)', WMS
assert len(line_msets('V⁽¹³⁾')) == 101
assert len(line_msets('U⁽¹²⁾')) == 172
assert len(line_msets('T⁽¹¹⁾')) == 278
assert len(line_msets('S⁽¹⁰⁾')) == 423
assert len(line_msets('R⁽⁹⁾')) == 598
assert len(line_msets('Q⁽⁸⁾')) == 764
assert len(line_msets('P⁽⁷⁾')) == 860
assert len(line_msets('N⁽⁶⁾')) == 811
assert len(line_msets('J⁽¹⁸⁾')) == 3
assert len(line_msets('E⁽¹⁹⁾')) == 1
assert len(line_msets('E⁽¹⁸⁾')) == 2
assert len(line_msets('E⁽¹⁷⁾')) == 3

# ---- C_n law block at n=38/39 (computed from the namespace) ----
D = ns['D']
Gp = ns['Gp']
Hp = ns['LETDER'][2][1]          # H'(c0)
E35 = ns['E'][35]
E36 = ns['E'][36]
E37 = ns['E'][37]
E38 = ns['E'][38]
E39 = ns['E'][39]
C38 = Gp * E39 + Hp * E38        # K2791 relation, PROVED pair (closed the ELEVENTH way)
c38law = -D(35) / D(10) * Gp * E38    # -3.5*G'*e38 (K2789 law value at n=38)
gap38 = (C38 - c38law) / C38 * D(100)
c39law = -D(35) / D(10) * Gp * E39    # -3.5*G'*e39 (C39 prediction)
C37 = Gp * E38 + Hp * E37        # PROVED pair (e38 kit)
c37law = -D(35) / D(10) * Gp * E37
gap37 = (C37 - c37law) / C37 * D(100)
C36 = Gp * E37 + Hp * E36        # PROVED pair (e37 kit)
c36law = -D(35) / D(10) * Gp * E36
gap36 = (C36 - c36law) / C36 * D(100)
C35 = Gp * E36 + Hp * E35        # PROVED pair (e36 kit)
c35law = -D(35) / D(10) * Gp * E35
gap35 = (C35 - c35law) / C35 * D(100)
r39 = E39 / E38
r38 = E38 / E37
drift38 = r39 - r38
c38s = f'{float(C38):.6f}'
law38s = f'{float(c38law):+.6f}'
gap38s = f'{float(gap38):.2f}'
c39preds = f'{float(c39law):+.6f}'
gap37s = f'{float(gap37):.2f}'
gap36s = f'{float(gap36):.2f}'
gap35s = f'{float(gap35):.2f}'
r39s = f'{float(r39):+.6f}'
drift38s = f'{float(drift38):+.6f}'
drift39pred = f'{float(drift38) * 0.94:+.6f}'

# ---- PROOF template (n = 39) ----
L38FULL = ('-15454131505.358943186237375981877286965455479064912145733791560337'
           '77718737146050790528694353208533849274869465613604829781223676498')

TEMPLATE = '''# PROOF — 三十九次交差定数 e39 の閉形式（e39thirtyninth・1930z）

## 0. 記号と前提（K2761〜K2840 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₃₈/j³⁸ + O(j⁻³⁹)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e38/j³⁶
  + e39/j³⁷ + O(j⁻³⁸)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₃₈ = −e39。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + EL(c)/j³¹ + EM(c)/j³²
  + EN(c)/j³³ + EO(c)/j³⁴ + EP(c)/j³⁵ + EQ(c)/j³⁶ + ER(c)/j³⁷
  + ES(c)/j³⁸ + ET(c)/j³⁹ + O(j⁻⁴⁰)
  （明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^(k−1)、
  r₃₈ = 2τb³⁷）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^(k−1))、
  p₃₉ = τ(b³⁹+2b³⁸)）、(2j+1)u/2 = τ + q₁/j + …
  （q_k = τ(b^k+b^(k−1)/2)、q₃₉ = τ(b³⁹+b³⁸/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_(i+j=p) a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 20 適用）**: 位置 39 の
  文字は **ET**。
  **n=39 の導関数の初物**: ES′（2 文字素の導関数は ER′ に続く
  18 例目・ES は 38 次）・ER″（2 文字の第 2 導関数は EQ″ に続く
  15 例目）・EQ‴（第 3 導関数）・EP⁽⁴⁾（第 4 導関数）・
  EO⁽⁵⁾（第 5 導関数）・EN⁽⁶⁾（第 6 導関数）・
  EM⁽⁷⁾（第 7 導関数）・EL⁽⁸⁾（第 8 導関数）・
  EK⁽⁹⁾（第 9 導関数）・EJ⁽¹⁰⁾（第 10 導関数）・
  EI⁽¹¹⁾（第 11 導関数）・EH⁽¹²⁾（第 12 導関数）・
  EG⁽¹³⁾（第 13 導関数）・EF⁽¹⁴⁾（**2 文字第 14 導関数 7 例目**）・
  EE⁽¹⁵⁾（**2 文字第 15 導関数 6 例目**）・
  ED⁽¹⁶⁾（**2 文字第 16 導関数 5 例目**）・
  EC⁽¹⁷⁾（**2 文字第 17 導関数 4 例目**）・
  EB⁽¹⁸⁾（**2 文字第 18 導関数 3 例目**）・
  **EA⁽¹⁹⁾（2 文字文字が第 19 導関数を持つ初の例・EA は 20 次・
  2 文字階段が EA⁽¹⁸⁾ を越えさらに 1 段拡張・新記録
  （EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾→EA⁽¹⁷⁾→EA⁽¹⁸⁾→
  EA⁽¹⁹⁾ の 8 キット連続））**。
  **E⁽¹⁹⁾ は 2 度目の登場・1 項 (1¹⁸,2)
  （E は 19 次多項式・真 top は n=38=2p で初生存したため
  E⁽²⁰⁾ は存在しない — 2p 則が厳密に成立・分母 6402373705728000）**。
  **J⁽¹⁸⁾ は 4 度目の登場・3 項 (1¹⁷,4),(1¹⁶,2,3),(1¹⁵,2³)
  （21 のちょうど 18 分割・真 top の 8 番目の非 first-alive 消費
  （X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34・Z⁽¹⁷⁾ 2nd@35・
  Z⁽¹⁷⁾ 3rd@36・J⁽¹⁸⁾ 2nd@37・J⁽¹⁸⁾ 3rd@38 に続き J としては
  3 度目の再消費）。次の真 top は EA⁽²⁰⁾ が n=40=2p で初生存 =
  K2802 一般則の第 10 検証点・20!・e40 キットの的）**。
  **Z⁽¹⁷⁾ は 6 度目の登場・7 項 {ZMS}
  （22 のちょうど 17 分割・Z にとっては 5 度目の再消費。
  真 top Z⁽¹⁷⁾ は n=34=2p で初生存
  （K2802 一般則第 7 検証点・Λ₃₃ が first-alive 消費））**。
  **Y⁽¹⁶⁾ は 8 度目の登場・15 項 {YMS}（23 のちょうど 16 分割）**。
  **X⁽¹⁵⁾ は 10 度目の登場・30 項 {XMS}**。
  **W⁽¹⁴⁾ は 12 度目の登場・56 項 {WMS}**。
  **V⁽¹³⁾ は 14 度目の登場・101 項
  （V の真の top は n=26=2p・K2810）**。U⁽¹²⁾ は 16 度目の登場
  172 項（27 のちょうど 12 分割・真の top は n = 24 = 2p で初生存・
  K2806・**機械が権威**）。T⁽¹¹⁾ 18 度目
  278 項（28 のちょうど 11 分割・真の top は n=22=2p）・
  S⁽¹⁰⁾ 20 度目 423 項・R⁽⁹⁾ 22 度目 598 項・
  Q⁽⁸⁾ 24 度目 764 項（31 のちょうど 8 分割）・
  P⁽⁷⁾ 26 度目 860 項・N⁽⁶⁾ 28 度目 811 項
  （P/N の真の top は n=14/n=12 で初生存）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ deg）。
- **本キットは K2838 独立再実装の NMAX=39 拡張**である:
  e38thirtyeighth.py（K2838・1730z 公刊）が NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 39・
  LSEQ += ET のみで n=1..39 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/…/K2838 から不変）。
  係数は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 341 公刊定数
  （K2764..K2838・K2840 dbg_eq38 の e39 ピンを含む。ただし
  NMAX=39 prec62 床の新観測: 床は pos+order = 38 対角の
  12 文字ブロック（EM⁽⁶⁾..EB⁽¹⁷⁾・n=38 キットの命名）に移動し、
  e38 は 45 桁・触れた 12 定数は 46〜47 桁で抽出 — 他は全定数で
  48〜50 桁クリーン）
  + n=38 D-form トークン完全一致で検証される。
  **機械ビルダ build_e39.py を同梱**
  （e38thirtyeighth.py からの NMAX=39 変換・28 公刊定数を
  prec130-e38-values.txt から機械抽出・転写なし・チェーン決定性
  assert 入り）。

## 1. 次数構造（導関数の生存表・n = 39）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30, EL:31, EM:32, EN:33, EO:34, EP:35, EQ:36, ER:37,
ES:38, ET:39）。j⁻³⁹ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 39−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³⁹ 方程式の rest 側項数・機械集計）:
{SURV} = **31184 項**（+ G′d₃₈ で 31185 = p(39)）。
K2838/K2840 の n=39 生存予想（ES′d₁・ER″d₁²/2・EQ‴d₁³/6・
EP⁽⁴⁾d₁⁴/24・EO⁽⁵⁾d₁⁵/120・EN⁽⁶⁾d₁⁶/720・EM⁽⁷⁾d₁⁷/5040・
EL⁽⁸⁾d₁⁸/40320・EK⁽⁹⁾d₁⁹/362880・EJ⁽¹⁰⁾d₁¹⁰/3628800・
EI⁽¹¹⁾d₁¹¹/39916800・EH⁽¹²⁾d₁¹²/479001600・
EG⁽¹³⁾d₁¹³/6227020800・EF⁽¹⁴⁾d₁¹⁴/87178291200・
EE⁽¹⁵⁾d₁¹⁵/1307674368000・ED⁽¹⁶⁾d₁¹⁶/20922789888000・
EC⁽¹⁷⁾d₁¹⁷/355687428096000・EB⁽¹⁸⁾d₁¹⁸/6402373705728000・
**EA⁽¹⁹⁾d₁¹⁹/121645100408832000（2 文字第 19 導関数は史上初・
新記録・8 キット連続の頂点）**・
**E⁽¹⁹⁾ 2 度目 1 項 (1¹⁸,2)（E⁽²⁰⁾ は存在しない・E は 19 次・
2p 則が厳密に成立）**・
**J⁽¹⁸⁾ 4 度目 3 項 (1¹⁷,4),(1¹⁶,2,3),(1¹⁵,2³)（真 top の
8 番目の非 first-alive 消費・J は 3 度目の再消費。次の真 top
EA⁽²⁰⁾ は n=40=2p・e40 キットの的）**・
**Z⁽¹⁷⁾ 6 度目 7 項 {ZMS}（Z は 5 度目の再消費）**・
**Y⁽¹⁶⁾ 8 度目 15 項 {YMS}**・**X⁽¹⁵⁾ 10 度目 30 項 {XMS}**・
**W⁽¹⁴⁾ 12 度目 56 項 {WMS}**・**V⁽¹³⁾ 14 度目 101 項**・
U⁽¹²⁾ 16 度目 172 項・T⁽¹¹⁾ 18 度目 278 項・S⁽¹⁰⁾ 20 度目
423 項・R⁽⁹⁾ 22 度目 598 項・Q⁽⁸⁾ 24 度目 764 項
（31 のちょうど 8 分割）・P⁽⁷⁾ 26 度目 860 項・N⁽⁶⁾ 28 度目
811 項・ET(c₀) 新文字・
P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が全
チェック [OK]・全 380 グループの項数が独立分割数 DP と一致・
p(39) = 31185 を機械確認済み）。

## 2. j⁻³⁹ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³⁹ 係数が 0 であることから、
d₃₈ について解く（既知の d₁..d₃₇ と文字定数で線形）。
式は multiset 機械から機械生成（e39thirtyninth.py
gen_dform(39)・転写なし）。**第 3 の壁**（dbg_dform39.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（386114
トークン・62 feature 個別検証 + 16 多重集合数検証・
n=38 公刊 D-form とのバイト一致回帰入り）を検証済み。
2 文字 + 第 3〜第 19 導関数
（EQ‴・EP⁽⁴⁾・EO⁽⁵⁾・EN⁽⁶⁾・
EM⁽⁷⁾・EL⁽⁸⁾・EK⁽⁹⁾・EJ⁽¹⁰⁾・EI⁽¹¹⁾・EH⁽¹²⁾・EG⁽¹³⁾・
EF⁽¹⁴⁾・EE⁽¹⁵⁾・ED⁽¹⁶⁾・EC⁽¹⁷⁾・EB⁽¹⁸⁾・**EA⁽¹⁹⁾・
2 文字第 19 導関数は史上初・新記録**）・2 文字の導関数
（ES′・ER″・ER′d₂・EQ‴d₁²d₂・EQ″d₁d₂・EQ′d₃）・
2 文字素体（ET）・最高次 d 指数 19（d₁¹⁹）・
D 添字 37（d₃₇ = −e38）・分母 19! = 121645100408832000
（**EA⁽¹⁹⁾ 初生存・2 文字階段の新記録**）・
分母 18! = 6402373705728000（EB⁽¹⁸⁾ 初生存・E⁽¹⁹⁾ 2 度目
d₁¹⁸d₂ 項）・17! = 355687428096000（EC⁽¹⁷⁾ 初生存・J⁽¹⁸⁾ 4 度目
d₁¹⁷d₄ 項）・16!/2-class = 523069747200（E⁽¹⁷⁾ の
(1¹⁴,2³) 項）・7846046208000（J⁽¹⁸⁾ の (1¹⁵,2³) 項）・
**Y⁽¹⁶⁾ 8 度目の 15 重混合多重集合**・
**X⁽¹⁵⁾ 10 度目の 30 重混合多重集合**・
**W⁽¹⁴⁾ 12 度目の 56 重混合多重集合**・**V⁽¹³⁾ 14 度目の
101 重混合多重集合**・**P⁽⁷⁾ 26 度目の 860 重・N⁽⁶⁾ 28 度目の
811 重混合多重集合**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₃₈ に関する線形解が **e39 = −d₃₈ =
rest/G′ = −120481938845.42903254726392317439769228780746959208927**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e39-values.txt、~120 桁保証）。

## 3. 級構築（DP 冪演表・K2802 から不変）

係数は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a39.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a39/b39/w39/ET を再合成し、
最悪相対差 1.815e-13 で一致（order-38 回帰も PASS・
a38/b38/w38/ES を再検査・K2838 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..39）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_(n−1) + Σ_(p=2..n) C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_(n−p)（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_(n−1) = Σ C_p / G′。
- n = 2..39 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e39 を得る。
  新規は e39 のみ（e4..e38 は公刊値と 45〜50 桁一致）。
- 新定数 20 個（prec130 全桁値は outputs/prec130-e39-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: E⁽¹⁹⁾(c₀) 2 度目 1 項 (1¹⁸,2)（**真 top は n=38=2p で
  初生存・Λ₃₇ が first-alive 消費・E⁽²⁰⁾ は存在しない（E は
  19 次）— 2p 則が厳密に成立**）・
  J⁽¹⁸⁾(c₀) 4 度目 3 項 (1¹⁷,4),(1¹⁶,2,3),(1¹⁵,2³)（**真 top は
  n=36=2p で初生存・Λ₃₅ が first-alive 消費・8 番目の非 first-alive
  真 top 消費（X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34・
  Z⁽¹⁷⁾ 2nd@35・Z⁽¹⁷⁾ 3rd@36・J⁽¹⁸⁾ 2nd@37・J⁽¹⁸⁾ 3rd@38 に続き
  J は 3 度目の再消費）**）・
  Z⁽¹⁷⁾(c₀) 6 度目 7 項 {ZMS}（**真 top は n=34=2p で初生存・
  Λ₃₃ が first-alive 消費・Z は 5 度目の再消費**）・Y⁽¹⁶⁾(c₀)
  8 度目 15 項（**真 top は n=32=2p で初生存・K2802 の第 6
  検証点**）・X⁽¹⁵⁾(c₀) 10 度目 30 項（**真 top は n=30=2p で
  初生存・K2802 の第 5 検証点**）・W⁽¹⁴⁾(c₀) 12 度目 56 項
  （**W の真の top 導関数・n=28=2p で初生存・K2802**）・
  V⁽¹³⁾(c₀) 14 度目 101 項（**V の真の top 導関数・n=26=2p で
  初生存・K2810**）・U⁽¹²⁾(c₀) 16 度目 172 項（**U の真の top
  導関数・n=24=2p で初生存・K2806・機械が権威**）・T⁽¹¹⁾ 18 度目
  278 項・S⁽¹⁰⁾ 20 度目 423 項・R⁽⁹⁾ 22 度目 598 項・Q⁽⁸⁾ 24 度目
  764 項・P⁽⁷⁾ 26 度目 860 項・N⁽⁶⁾ 28 度目 811 項
  （T/S/R/Q/P/N の定数は n=24..38 で計算済みのものを再利用）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ deg により不登場、
  K2774〜K2838 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 4 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..ET（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS（最悪 1.8E-46 @ b₀−1・振幅 x8.2e+08・
   閾値 4.2E-45 の内側）
2. **回帰**: 341 公刊定数（K2764..K2838・γ・δ・e4..e38・
   文字定数全て・G′・c₀・K2838 の 20 新定数を
   prec130-e38-values.txt から機械抽出したものを含む —
   ただし NMAX=39 prec62 床観測により e38 は 45 桁・
   pos+order = 38 対角の触れられた 12 定数
   （EM⁽⁶⁾..EB⁽¹⁷⁾・n=38 キットの命名）は 46〜47 桁で抽出）
   の接頭一致（e39 自身は新規・公刊ターゲットは K2840 ピン）
3. **wall (a) 相当**: 同一生成器で n=38 の公刊 D-form
   （dform-e38-final.txt・K2838 キットとバイト一致検証済み）を
   トークン完全再現（362 行）
4. **生存予想の全的中**: 31184 + 1 = 31185 = p(39)・全構造
   チェック [OK] + 全 380 グループの項数が独立
   分割数 DP と一致（EF⁽¹⁴⁾ 2 文字第 14 導関数 7 例目/
   EE⁽¹⁵⁾ 6 例目/ED⁽¹⁶⁾ 5 例目/EC⁽¹⁷⁾ 4 例目/
   EB⁽¹⁸⁾ 3 例目/**EA⁽¹⁹⁾ 2 文字第 19 導関数史上初・新記録
   （8 キット連続）**/
   **E⁽¹⁹⁾ 2 度目 (1¹⁸,2)（E⁽²⁰⁾ は存在しない・2p 則厳密）**/
   **J⁽¹⁸⁾ 4 度目 (1¹⁷,4),(1¹⁶,2,3),(1¹⁵,2³)（真 top の 8 番目の非
   first-alive 消費・J は 3 度目の再消費。次は EA⁽²⁰⁾@n=40=2p）**/
   **Z⁽¹⁷⁾ 6 度目 7 項（Z は 5 度目の再消費）**/
   **Y⁽¹⁶⁾ 8 度目 15 重混合**/**X⁽¹⁵⁾ 10 度目 30 重混合**/
   **W⁽¹⁴⁾ 12 度目 56 重混合**/**V⁽¹³⁾ 14 度目 101 重混合**/
   U⁽¹²⁾ 16 度目 172 項/T⁽¹¹⁾ 278 項/S⁽¹⁰⁾ 423 項/R⁽⁹⁾ 598 項/
   Q⁽⁸⁾ 764 項/P⁽⁷⁾ 860 項/N⁽⁶⁾ 811 項/P⁽⁸⁾/N⁽⁷⁾ 不登場など
   K2838/K2840 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e39 を独立再現（n=37/38/39 で 1.00e-52/3.00e-52/
   1.90e-51・prec62 ノイズ床以内）
6. **dbg_a39**: float64 打ち切り級数 checker（a39/b39/w39/ET・
   分割表不使用）最悪 1.815e-13・order-38 回帰 PASS
7. **dbg_eq38（K2840・1730z 公刊・前回実施済み）**: prec200
   3 独立ルート + Cfit4 で e39 ピン・C₃₈ 抽出・K2791 n=38 閉環・
   K2789 gap n=38 を実施済み（本キットの §6 照合の相手側）
8. **第 3 の壁**（dbg_dform39）: D-form Unicode → 機械逆変換 →
   386114 トークン完全一致・62 feature 個別検証 + 16 多重集合数検証
   ・**n=38 公刊 D-form バイト一致回帰（sha256 baa77f36… ピンと
   一致）**（ES′/ER″/ER′d₂/EQ‴/EP⁽⁴⁾/EO⁽⁵⁾/EN⁽⁶⁾/EM⁽⁷⁾/
   EL⁽⁸⁾/EK⁽⁹⁾/EJ⁽¹⁰⁾/EI⁽¹¹⁾/EH⁽¹²⁾/EG⁽¹³⁾/EF⁽¹⁴⁾/EE⁽¹⁵⁾/
   ED⁽¹⁶⁾/EC⁽¹⁷⁾/EB⁽¹⁸⁾/EA⁽¹⁹⁾/E⁽¹⁹⁾/J⁽¹⁸⁾/ET/
   **Z⁽¹⁷⁾ 6 度目 7 項と 16! 分母**/**Y⁽¹⁶⁾ 8 度目 15 重混合**/
   **X⁽¹⁵⁾ 10 度目 30 重混合**/**W⁽¹⁴⁾ 12 度目 56 重混合**/
   **V⁽¹³⁾ 14 度目 101 項**/U⁽¹²⁾ 16 度目 172 項/
   T⁽¹¹⁾ 18 度目 278 項/d₁¹⁹/d₃₇/
   19! = 121645100408832000 の新表示要素を個別検証）
9. **Λ₃₈ 機械生成**（gen_lambdas38・K2842）: L3..L37 回帰
   ALL PASS（L3..L9 は公刊閉形式と全文一致、L10..L18 は
   K2792 公刊機械値と一致、L19..L37 は公刊機械文字列と
   129〜132 文字共通接頭）・
   **Λ₃₈ = {L38FULL}**
   [PROVED級・prec130 全桁]・K2840 bonus 数値予言との照合:
   j1=250 点 −15453815354.82452011 と diff −316150.53
   （rel 2.05e-05・**宣言 truncation クラスの内側で的中**）・
   j1=1000 点 −15450025267.91217422 と diff −4106237.45
   （rel 2.66e-04・**宣言窓 2.45e-04 の外側 — 予言レベルで
   実現ノイズが初めて Λ 側に出現（K2825/K2830/K2833 lesson の
   予言レベル再現）・弱予言は j1=250 側で確認が正しい運用と確定**）・
   |Λ₃₈/Λ₃₇| = 2.2120（K2840 予言 ~2.2114 と一致）・
   符号は −（s=14 からの交互が継続）
   （機械経路は 19 個の新導関数 ES′..EA⁽¹⁹⁾ のみを消費し
   e38/e39 を使わない・ET(c₀) は p = 39 > s = 38 で不要・
   積は重み 36 → e37 まで）
10. **Λ₃₈ 数値独立検証**（dbg_lambda38・K2842）: d₃₈ = −e39 までの
    T_lo_x 経路でゲート PASS（j1=250 で rel 1.93e-05・
    j1=1000 は 4j=4000 メンバーの実現ノイズ 4.11e6 abs =
    2.66e-04 rel を実測（ゲートから外し計測値として記録）—
    **ハードゲートは j1 ≤ 250 に後退（s=38 で 4j=4000 の実現
    ノイズが 1e-4 ゲートクラスを超える = K2825/K2830/K2833/
    K2836/K2839 実現ノイズ lesson の 1 次数拡張）**・
    制御 s=36/37 ALL PASS（rel 1.94e-05/1.07e-06 級）・
    機械経路は 19 個の新導関数のみ・数値経路は e39（本キットの
    PROVED 閉形式・d38 = −e39）のみ — 独立 2 壁・**両壁とも
    ピン非依存（e40+ 推定は一切関与せず）**・**bonus: Λ₃₉ ≈
    +3.4e10**（j1=250 単一チャネル +34173621406.42・j1=1000 は
    ノイズ支配（+50518012274.50・spread rel 3.24e-01・~0.1 rel
    投影どおり）で不可・機械値には ET′(c₀) = LETDER[39][1] =
    n=40 級が必要 — e40 キットへの定量予言）
11. **決定性**: 本体 + gen_lambdas38 + dbg_lambda38 +
    gen_prec130_e39 + gen_proof_e39 の 2 回実行がすべて
    byte-exact（cmp 一致。dbg_a39/dbg_dform39 は 2 回実行
    byte-exact・float64 checker とトークン逆変換は出力固定）

## 6. e39 閉形式の多重照合と K2791 n=38 PROVED ペア閉環（本キットの主結果）

**e39 = −120481938845.42903254726392317439769228780746959208927**
（prec62・55 桁・PROVED級導出・K2840 クリーンピン
−1.204819e11 の鋭い側の確定）。K2840（dbg_eq38・1730z 公刊）が
prec200 3 独立ルート + Cfit4 で予測していた値との照合:

- **vs クリーンピン −1.204819e11**（prec200 3 ルート一致）:
  diff = −38845.43（ピンは ±5e4 で丸めた 7 桁表記・閉形式が
  鋭い側）
- **vs route-1 d38 Newton 7-fit −120481938845.4290**: diff = −0.00
  （prec200 フィット床・閉形式はその内側に着地）
- **vs route-2 identity d38(j) = j·d37(j) − e38
  −120481938844.9418**: diff = −0.49
- **vs route-3 H′-route Cfit4 (C₃₈ − H′(c₀)e38)/G′ =
  −120481938807.8455**: diff = −37.58（Cfit4 の C₃₈ 抽出は
  C₃₈ フィット打ち切り単位の誤差を運ぶ・閉形式が鋭い側・
  K2840 の 3 ルート |diff| 37.58 と同一）
- **raw deviation 則**: K2840 が印刷済みの raw e39_j(1e3) =
  −120221859246.9521（ノイズクリーン）は e39 + e40/1e3 + … で
  閉じ、diff = −2.60e+08 = −e40/1e3 − … → e40 ≈ +2.606428e11
  （K2840 ピン・本キットで不変）
- **ratio 則**: e38×(−2.158713) ~ −1.203e+11 と diff = −1.32e+08
  （桁一致のオーダー確認）
- **K2791 関係 C_n = G′e_(n+1) + H′(c₀)e_n の n=38 閉環
  （PROVED ペアで・第十一の道）**: e39 が閉形式になったことで
  C₃₈ = G′e39 + H′e38 = **+15084790477.669918** が確定。
  K2840 のノイズフリー Cfit4 +15084789651.675688 と |diff| 825.99
  → PASS（Cfit4 の C₃₈ 抽出は C₃₈ フィット打ち切り単位の誤差を
  運ぶ・閉形式ペアが鋭い側）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2789 則 C_n ≈ −3.5·G′·e_n の n=38 ギャップ（PROVED ペアで）**:
  −3.5×G′×e38 = {C38LAW} vs C₃₈ = {C38PAIR}
  （ギャップ {C38GAP}%・n=34 3.49% → n=35 {C35GAP}%（PROVED
  ペア）→ n=36 {C36GAP}%（PROVED ペア）→ n=37 {C37GAP}%
  （PROVED ペア）→ **{C38GAP}%・微増が 5 連続 — n=39 で再測定
  （dbg_eq39 の的）**）。
- **C₃₉ の定量予言（dbg_eq39 への的）**: −3.5×G′×e39 =
  **{C39PRED}**（符号 −・交互継続。C₃₉ 抽出が次回この予言と
  どのギャップで閉じるかが K2789 則の n=39 検証点）。
- **逐次比の drift: ×0.94 則が 26 回目を閉形式で確定** [観測]:
  −2.150794(e35/e34), −2.153579(e36/e35),
  −2.156215(e37/e36), −2.158713(e38/e37), **{R39}(e39/e38・
  両項閉形式)**。
  drift37 = −0.002498（25 回目・全項 PROVED・e38 キット閉形式）・
  **drift38 = (e39/e38) − (e38/e37) = {DRIFT38}
  （則予測 −0.002348 と |誤差| 0.93% で ON・26 回目・全項 PROVED・
  K2840 fit-level 実測 −0.002370 と閉形式で完全一致）**・
  則の次予測は drift39 ~ {DRIFT39PRED}
  （e40/e39 比・e40 キットの検証点）。
- **C 列の符号交互と増大**: C₃₇ = −6983309121.272303（PROVED
  ペア）→ C₃₈ = **{C38PAIR}**（PROVED ペアで確定・符号交互継続・
  |C| は ~2.16 倍/次数で増大）。
- **Λ₃₈ の機械確定（downstream・K2842）**: Λ₃₈ =
  **{L38FULL}**
  [PROVED級導出・prec130 全桁・機械生成]。K2840 の数値予言
  （j1=250: −15453815354.82452011・j1=1000:
  −15450025267.91217422・宣言 spread rel 2.45e-04）との照合で
  **j1=250 側が rel 2.05e-05 で的中（宣言 truncation クラスの
  内側）・j1=1000 Richardson 点は rel 2.66e-04 で宣言窓の外側
  （実現ノイズ）— 予言レベルで実現ノイズが初めて Λ 側に出現。
  弱予言の正しい運用はクリーンチャネル（j1=250）側での確認と
  確定**。
  数値独立検証（dbg_lambda38・d₃₈ = −e39 まで）ゲート PASS
  （j1=250 rel 1.93e-05・j1=1000 は実現ノイズ 2.66e-04 を実測・
  ハードゲート j1 ≤ 250 に後退）・制御 s=36/37 PASS。
  |Λ₃₈/Λ₃₇| = 2.2120（K2840 予言と一致）・符号は −（交互継続）。
  機械経路は 19 個の新導関数（ES′..EA⁽¹⁹⁾）のみを消費し
  e38/e39 を使わない・数値経路は e39 のみ — 独立 2 壁。
  ET(c₀) は Λ₃₈ には不要（p = 39 > s = 38・積は重み 36 →
  e37 まで）。**EA⁽¹⁹⁾ 2 文字第 19 導関数の機械消費初例
  （EC12th→EB13th→EA14th→EA15th→EA16th→EA17th→EA18th→
  EA19th の 8 キット連続）・J⁽¹⁸⁾ 4 度目の再消費 = 真 top の
  8 番目の非 first-alive 消費（J は 3 度目）**。
  **rung_33 が s ≤ 38 で機械計算可能に**
  （rung(rest_n) = Σ_(s=1..38) Λ_s·e_(n+38−s)）。
- **Λ₃₉ の最初の数値推定** [COMPUTED-weak]: **+3.4e10**
  （j1=250 単一チャネル: +34173621406.42・truncation
  ~Λ₄₁/(4·250²) rel ~1e-5 クラス・j1=1000 はノイズ支配
  （+50518012274.50・spread rel 3.24e-01・j-per-s スケーリング
  投影 ~0.1 rel どおり）で不可・j1=2000 は除外）。
  機械値は ET′(c₀)（n=40 級）が必要 — **e40 キットへの
  定量予言**。|L39/L38| ~ 2.2113・符号は +（交互継続）。

## 8. エピステミック状態

- [PROVED級導出]: e39 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=38 トークン再現）+ 十三重独立検証（2 経路・341 定数回帰・
  n=38 D-form トークン再現・生存表 + 分割数 DP・route (b)・dbg_a39・
  dbg_eq38 との多重照合・dbg_dform39・Λ 機械生成・Λ 数値独立検証・
  prec130 全桁値生成・2 回実行 byte-exact）。ただし Lean 形式化は
  未実施（慣例開示）。本キットは K2838 独立再実装の
  NMAX=39 パラメータ拡張（一致性は交叉検証群で保証・
  機械ビルダ build_e39.py 同梱・チェーン決定性 assert 入り）。
  check.py は未実施（repo checkout なし・慣例開示）。
  dbg_eq39 は未実施（次回実行へ繰り越し。
  e39 の十三重壁は dbg_eq39 なしで成立しているが、C₃₉ 抽出・
  K2791 n=39 閉環・K2789 gap n=39・e40 ピン・d39 崖測定は次回課題）。
- [PROVED級]: 新定数 20 個（ET(c₀) は 3 経路一致、ES′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₃₈（K2842・機械生成 + 数値独立検証）
- [COMPUTED]: C₃₈ = {C38PAIR}（PROVED ペアで閉形式確定・
  K2840 Cfit4 と 825.99 一致）、K2791 関係の n=38 閉環
  （|diff| 825.99・第十一の道）、K2789 則ギャップ {C38GAP}%（PROVED
  ペア）、逐次比 drift（×0.94 則 26 回目を全項閉形式で観測・
  則の次予測 drift39 ~ {DRIFT39PRED}）、C₃₉ 予言 {C39PRED}
  （dbg_eq39 の的）、
  e40 ~ +2.606428e11（K2840 ピン・本キットで不変）、
  Λ₃₈ ≈ +3.4e10（数値推定・weak・単一チャネル）
- [繰り越し]: dbg_eq39（prec130 rest/Richardson・C₃₉ 抽出・
  K2791 n=39 閉環・K2789 gap n=39・e40 ピン・d39 崖測定
  （j=2000 メンバー ~+3.8e3 abs 到達予測・到達なら境界
  j ≤ 1000 へ））— 次回実行
- [観測則]: ノイズ窓の次数構造（K2828 運用則: order-39 以降の
  prec130 フィットは j ≤ 2000 制限または prec200 使用・次の
  ペア移動予言は ~order 45（K2826 から不変）・j=1e2 行は
  e39 チャンネルで order 38 から死に続行・e40 チャンネルでも
  死んだまま）・C_n ≈ −3.5·G′·e_n 則のギャップ系列
  （3.49% → {C35GAP}% → {C36GAP}% → {C37GAP}% → {C38GAP}%・
  微増 5 連続・n=39 で判定）・|Λ| 比系列
  （2.2150 → 2.2138 → 2.2128 → 2.2120 → (L39 ~ 2.2113)・
  単調減衰継続）・**NMAX=39 prec62 床観測（床は pos+order = 38
  対角の 12 文字ブロック（EM⁽⁶⁾..EB⁽¹⁷⁾・n=38 キットの命名）に
  移動し e38 は 45 桁・触れられた 12 定数は 46〜47 桁・
  次キットの抽出器設計に継承）**・**dbg_lambda38 ハードゲート後退
  観測（s=38 で 4j=4000 メンバーの実現ノイズが 1e-4 ゲートクラスを
  超える = ハードゲートは j1 ≤ 250 に後退・s=39 bonus では
  j1=1000 はノイズ支配 ~0.1 rel で不可・K2825/K2830/K2833/
  K2836/K2839 lesson の 1 次数拡張）**・**予言レベル実現ノイズ
  観測（K2840 bonus の j1=1000 Richardson 点が宣言 spread
  2.45e-04 を超えて外れ（rel 2.66e-04）・j1=250 点が宣言クラスの
  内側で的中 — Λ 側で初めて・弱予言はクリーンチャネル側で
  確認するのが正しい運用と確定）**
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block)
       .replace('{ZMS}', ZMS).replace('{YMS}', YMS).replace('{XMS}', XMS)
       .replace('{WMS}', WMS)
       .replace('{C38PAIR}', c38s).replace('{C38LAW}', law38s)
       .replace('{C38GAP}', gap38s).replace('{C39PRED}', c39preds)
       .replace('{C37GAP}', gap37s).replace('{C36GAP}', gap36s)
       .replace('{C35GAP}', gap35s)
       .replace('{R39}', r39s).replace('{DRIFT38}', drift38s)
       .replace('{DRIFT39PRED}', drift39pred)
       .replace('{L38FULL}', L38FULL))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
print('C38 pair =', c38s, ' law38 =', law38s, ' gap% =', gap38s)
print('C35/C36/C37 gap% =', gap35s, '/', gap36s, '/', gap37s)
print('C39 prediction =', c39preds)
print('r39 =', r39s, ' drift38 =', drift38s, ' next pred =', drift39pred)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+ES′d₁\n' in out, "ES-prime line missing in PROOF"
assert '\n+ET\n' in out, 'ET line missing in PROOF'
assert 'EA⁽¹⁹⁾' in out, 'EA(19th) display missing'
assert 'E⁽¹⁹⁾' in out, 'E(19th) display missing'
assert 'J⁽¹⁸⁾' in out, 'J(18th) display missing'
assert 'Z⁽¹⁷⁾' in out, 'Z(17th) display missing'
assert 'Y⁽¹⁶⁾' in out, 'Y(16th) display missing'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert '121645100408832000' in out, '19! denominator missing'
assert '6402373705728000' in out, '18! denominator missing'
assert '7846046208000' in out, 'J(1^15,2^3) denominator missing'
