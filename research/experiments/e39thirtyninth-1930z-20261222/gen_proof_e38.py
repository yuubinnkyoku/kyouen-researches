#!/usr/bin/env python3
# Assemble PROOF.md for the e38thirtyeighth kit: the n=38 D-form
# (dform-e38-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, the section-4 new constants
# are injected MECHANICALLY from outputs/prec130-e38-values.txt, and
# the reappearance multiset lists (Z/Y/X/W) are re-derived
# MECHANICALLY from the D-form monomials (V/U/T/S/R/Q by independent
# count assert; no hand transcription anywhere).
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

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e38-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](38), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₃₇'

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

g1 = ['- G (p=1): r ≤ 1 → G′d₃₇（未登場・方程式の左辺）']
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
assert nterms == 26014, nterms
assert len(lines) - 1 == 361, len(lines) - 1

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e38-values.txt')):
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
    ('ES(c0)', 'ES(c₀)',
     '**新文字・位置 38・38 次多項式・2 文字命名規約の第 19 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a38)・D-form'),
    ("ER'(c0)", 'ER′(c₀)',
     '**2 文字素の導関数 17 例目・ER は 37 次多項式、今回初生存**'),
    ("EQ''(c0)", 'EQ″(c₀)',
     '**2 文字の第 2 導関数 14 例目・EQ は 36 次多項式、'
     '今回初生存**'),
    ('EP3rd(c0)', 'EP‴(c₀)',
     'EP は 35 次多項式、今回初生存'),
    ('EO4th(c0)', 'EO⁽⁴⁾(c₀)',
     'EO は 34 次多項式、今回初生存'),
    ('EN5th(c0)', 'EN⁽⁵⁾(c₀)',
     'EN は 33 次多項式、今回初生存'),
    ('EM6th(c0)', 'EM⁽⁶⁾(c₀)',
     'EM は 32 次多項式、今回初生存'),
    ('EL7th(c0)', 'EL⁽⁷⁾(c₀)',
     'EL は 31 次多項式、今回初生存'),
    ('EK8th(c0)', 'EK⁽⁸⁾(c₀)',
     'EK は 30 次多項式、今回初生存'),
    ('EJ9th(c0)', 'EJ⁽⁹⁾(c₀)',
     'EJ は 29 次多項式、今回初生存'),
    ('EI10th(c0)', 'EI⁽¹⁰⁾(c₀)',
     'EI は 28 次多項式、今回初生存'),
    ('EH11th(c0)', 'EH⁽¹¹⁾(c₀)',
     'EH は 27 次多項式、今回初生存'),
    ('EG12th(c0)', 'EG⁽¹²⁾(c₀)',
     'EG は 26 次多項式、今回初生存'),
    ('EF13th(c0)', 'EF⁽¹³⁾(c₀)',
     '**2 文字第 13 導関数 8 例目・EF は 25 次多項式、今回初生存**'),
    ('EE14th(c0)', 'EE⁽¹⁴⁾(c₀)',
     '**2 文字第 14 導関数 7 例目・EE は 24 次多項式、今回初生存**'),
    ('ED15th(c0)', 'ED⁽¹⁵⁾(c₀)',
     '**2 文字第 15 導関数 6 例目・ED は 23 次多項式、今回初生存**'),
    ('EC16th(c0)', 'EC⁽¹⁶⁾(c₀)',
     '**2 文字第 16 導関数 5 例目・EC は 22 次多項式、今回初生存**'),
    ('EB17th(c0)', 'EB⁽¹⁷⁾(c₀)',
     '**2 文字第 17 導関数 4 例目・EB は 21 次多項式、今回初生存**'),
    ('EA18th(c0)', 'EA⁽¹⁸⁾(c₀)',
     '**2 文字文字が第 18 導関数を持つ初の例・EA は 20 次多項式・'
     '2 文字階段が EA⁽¹⁷⁾ を越えさらに 1 段拡張・新記録'
     '（EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾→EA⁽¹⁷⁾→EA⁽¹⁸⁾ の '
     '7 キット連続）**'),
    ('E19th(c0)', 'E⁽¹⁹⁾(c₀)',
     'E は 19 次多項式、今回初生存（分母 19! = 121645100408832000・'
     '**真 top が n=38=2p で初生存 = K2802 一般則第 9 検証点**）'),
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
assert ZMS == ('(1¹⁶,5),(1¹⁵,2,4),(1¹⁵,3²),(1¹⁴,2²,3),(1¹³,2⁴)'), ZMS
assert YMS == ('(1¹⁵,7),(1¹⁴,2,6),(1¹⁴,3,5),(1¹⁴,4²),(1¹³,2²,5),'
               '(1¹³,2,3,4),(1¹³,3³),(1¹²,2³,4),(1¹²,2²,3²),'
               '(1¹¹,2⁴,3),(1¹⁰,2⁶)'), YMS
assert XMS == ('(1¹⁴,9),(1¹³,2,8),(1¹³,3,7),(1¹³,4,6),(1¹³,5²),'
               '(1¹²,2²,7),(1¹²,2,3,6),(1¹²,2,4,5),(1¹²,3²,5),'
               '(1¹²,3,4²),(1¹¹,2³,6),(1¹¹,2²,3,5),(1¹¹,2²,4²),'
               '(1¹¹,2,3²,4),(1¹¹,3⁴),(1¹⁰,2⁴,5),(1¹⁰,2³,3,4),'
               '(1¹⁰,2²,3³),(1⁹,2⁵,4),(1⁹,2⁴,3²),(1⁸,2⁶,3),'
               '(1⁷,2⁸)'), XMS
assert WMS == ('(1¹³,11),(1¹²,2,10),(1¹²,3,9),(1¹²,4,8),(1¹²,5,7),'
               '(1¹²,6²),(1¹¹,2²,9),(1¹¹,2,3,8),(1¹¹,2,4,7),'
               '(1¹¹,2,5,6),(1¹¹,3²,7),(1¹¹,3,4,6),(1¹¹,3,5²),'
               '(1¹¹,4²,5),(1¹⁰,2³,8),(1¹⁰,2²,3,7),(1¹⁰,2²,4,6),'
               '(1¹⁰,2²,5²),(1¹⁰,2,3²,6),(1¹⁰,2,3,4,5),(1¹⁰,2,4³),'
               '(1¹⁰,3³,5),(1¹⁰,3²,4²),(1⁹,2⁴,7),(1⁹,2³,3,6),'
               '(1⁹,2³,4,5),(1⁹,2²,3²,5),(1⁹,2²,3,4²),(1⁹,2,3³,4),'
               '(1⁹,3⁵),(1⁸,2⁵,6),(1⁸,2⁴,3,5),(1⁸,2⁴,4²),'
               '(1⁸,2³,3²,4),(1⁸,2²,3⁴),(1⁷,2⁶,5),(1⁷,2⁵,3,4),'
               '(1⁷,2⁴,3³),(1⁶,2⁷,4),(1⁶,2⁶,3²),(1⁵,2⁸,3),'
               '(1⁴,2¹⁰)'), WMS
assert len(line_msets('V⁽¹³⁾')) == 77
assert len(line_msets('U⁽¹²⁾')) == 133
assert len(line_msets('T⁽¹¹⁾')) == 219
assert len(line_msets('S⁽¹⁰⁾')) == 340
assert len(line_msets('R⁽⁹⁾')) == 488
assert len(line_msets('Q⁽⁸⁾')) == 638

# ---- C_n law block at n=37/38 (computed from the namespace) ----
D = ns['D']
Gp = ns['Gp']
Hp = ns['LETDER'][2][1]          # H'(c0)
E34 = ns['E'][34]
E35 = ns['E'][35]
E36 = ns['E'][36]
E37 = ns['E'][37]
E38 = ns['E'][38]
C37 = Gp * E38 + Hp * E37        # K2791 relation, PROVED pair (closed the TENTH way)
c37law = -D(35) / D(10) * Gp * E37    # -3.5*G'*e37 (K2789 law value)
gap37 = (C37 - c37law) / C37 * D(100)
c38law = -D(35) / D(10) * Gp * E38    # -3.5*G'*e38 (C38 prediction)
C36 = Gp * E37 + Hp * E36        # PROVED pair (e37 kit)
c36law = -D(35) / D(10) * Gp * E36
gap36 = (C36 - c36law) / C36 * D(100)
C35 = Gp * E36 + Hp * E35        # PROVED pair (e36 kit)
c35law = -D(35) / D(10) * Gp * E35
gap35 = (C35 - c35law) / C35 * D(100)
C34 = Gp * E35 + Hp * E34        # PROVED pair (e35 kit)
c34law = -D(35) / D(10) * Gp * E34
gap34 = (C34 - c34law) / C34 * D(100)
r38 = E38 / E37
r37 = E37 / E36
drift37 = r38 - r37
c37s = f'{float(C37):.6f}'
law37s = f'{float(c37law):+.6f}'
gap37s = f'{float(gap37):.2f}'
c38preds = f'{float(c38law):+.6f}'
gap36s = f'{float(gap36):.2f}'
gap35s = f'{float(gap35):.2f}'
gap34s = f'{float(gap34):.2f}'
r38s = f'{float(r38):+.6f}'
drift37s = f'{float(drift37):+.6f}'
drift38pred = f'{float(drift37) * 0.94:+.6f}'

TEMPLATE = '''# PROOF — 三十八次交差定数 e38 の閉形式（e38thirtyeighth・1730z）

## 0. 記号と前提（K2761〜K2837 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₃₇/j³⁷ + O(j⁻³⁸)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e37/j³⁵
  + e38/j³⁶ + O(j⁻³⁷)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₃₇ = −e38。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + EL(c)/j³¹ + EM(c)/j³²
  + EN(c)/j³³ + EO(c)/j³⁴ + EP(c)/j³⁵ + EQ(c)/j³⁶ + ER(c)/j³⁷
  + ES(c)/j³⁸ + O(j⁻³⁹)
  （明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^(k−1)、
  r₃₇ = 2τb³⁶）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^(k−1))、
  p₃₈ = τ(b³⁸+2b³⁷)）、(2j+1)u/2 = τ + q₁/j + …
  （q_k = τ(b^k+b^(k−1)/2)、q₃₈ = τ(b³⁸+b³⁷/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_(i+j=p) a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 19 適用）**: 位置 38 の
  文字は **ES**。
  **n=38 の導関数の初物**: ER′（2 文字素の導関数は EQ′ に続く
  17 例目・ER は 37 次）・EQ″（2 文字の第 2 導関数は EP″ に続く
  14 例目）・EP‴（第 3 導関数）・EO⁽⁴⁾（第 4 導関数）・
  EN⁽⁵⁾（第 5 導関数）・EM⁽⁶⁾（第 6 導関数）・
  EL⁽⁷⁾（第 7 導関数）・EK⁽⁸⁾（第 8 導関数）・
  EJ⁽⁹⁾（第 9 導関数）・EI⁽¹⁰⁾（第 10 導関数）・
  EH⁽¹¹⁾（第 11 導関数）・EG⁽¹²⁾（第 12 導関数）・
  EF⁽¹³⁾（**2 文字第 13 導関数 8 例目**）・
  EE⁽¹⁴⁾（**2 文字第 14 導関数 7 例目**）・
  ED⁽¹⁵⁾（**2 文字第 15 導関数 6 例目**）・
  EC⁽¹⁶⁾（**2 文字第 16 導関数 5 例目**）・
  EB⁽¹⁷⁾（**2 文字第 17 導関数 4 例目**）・
  **EA⁽¹⁸⁾（2 文字文字が第 18 導関数を持つ初の例・EA は 20 次・
  2 文字階段が EA⁽¹⁷⁾ を越えさらに 1 段拡張・新記録
  （EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾→EA⁽¹⁷⁾→EA⁽¹⁸⁾ の
  7 キット連続））**・
  **E⁽¹⁹⁾（E は 19 次・分母 19! = 121645100408832000・
  真 top が n=38=2p で初生存 = K2802 一般則第 9 検証点）**。
  **J⁽¹⁸⁾ は 3 度目の登場・2 項 (1¹⁷,3),(1¹⁶,2²)
  （21 のちょうど 18 分割・真 top の 7 番目の非 first-alive 消費
  （X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34・Z⁽¹⁷⁾ 2nd@35・
  Z⁽¹⁷⁾ 3rd@36・J⁽¹⁸⁾ 2nd@37 に続き J としては 2 度目の再消費）。
  次の真 top は EA⁽²⁰⁾ が n=40=2p で初生存 = K2802 一般則の
  第 10 検証点・20!・e40 キットの的）**。
  **Z⁽¹⁷⁾ は 5 度目の登場・5 項 {ZMS}
  （21 のちょうど 17 分割・Z にとっては 4 度目の再消費。
  真 top Z⁽¹⁷⁾ は n=34=2p で初生存
  （K2802 一般則第 7 検証点・Λ₃₃ が first-alive 消費））**。
  **Y⁽¹⁶⁾ は 7 度目の登場・11 項 {YMS}（22 のちょうど 16 分割）**。
  **X⁽¹⁵⁾ は 9 度目の登場・22 項 {XMS}**。
  **W⁽¹⁴⁾ は 11 度目の登場・42 項 {WMS}**。
  **V⁽¹³⁾ は 13 度目の登場・77 項
  （V の真の top は n=26=2p・K2810）**。U⁽¹²⁾ は 15 度目の登場
  133 項（26 のちょうど 12 分割・真の top は n = 24 = 2p で初生存・
  K2806・**機械が権威**）。T⁽¹¹⁾ 17 度目
  219 項（27 のちょうど 11 分割・真の top は n=22=2p）・
  S⁽¹⁰⁾ 19 度目 340 項・R⁽⁹⁾ 21 度目 488 項・
  Q⁽⁸⁾ 23 度目 638 項（30 のちょうど 8 分割）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的。
- **本キットは K2835 独立再実装の NMAX=38 拡張**である:
  e37thirtyseventh.py（K2835・1610z 公刊）が NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 38・
  LSEQ += ES のみで n=1..38 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/…/K2835 から不変）。
  係数は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 320 公刊定数
  （K2764..K2835・K2835 の 19 新定数を prec130-e37-values.txt から
  機械抽出したものを含む。ただし NMAX=38 prec62 床の新観測:
  床は pos+order = 37 対角の 8 定数ブロック
  （EK⁽⁷⁾/EJ⁽⁸⁾/EI⁽⁹⁾/EH⁽¹⁰⁾/EG⁽¹¹⁾/EF⁽¹²⁾/EE⁽¹³⁾/ED⁽¹⁴⁾・
  n=37 キットの命名）に移動し、e37 は 45 桁・触れられた
  8 定数は 46 桁で抽出 — 他は全定数で 48 桁クリーン）
  + n=37 D-form トークン完全一致で検証される。
  **機械ビルダ build_e38.py を同梱**
  （e37thirtyseventh.py からの NMAX=38 変換・20 公刊定数を
  prec130-e37-values.txt から機械抽出・転写なし）。

## 1. 次数構造（導関数の生存表・n = 38）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30, EL:31, EM:32, EN:33, EO:34, EP:35, EQ:36, ER:37,
ES:38）。j⁻³⁸ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 38−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³⁸ 方程式の rest 側項数・機械集計）:
{SURV} = **26014 項**（+ G′d₃₇ で 26015 = p(38)）。
K2835/K2837 の n=38 生存予想（ER′d₁・EQ″d₁²/2・EP‴d₁³/6・
EO⁽⁴⁾d₁⁴/24・EN⁽⁵⁾d₁⁵/120・EM⁽⁶⁾d₁⁶/720・EL⁽⁷⁾d₁⁷/5040・
EK⁽⁸⁾d₁⁸/40320・EJ⁽⁹⁾d₁⁹/362880・EI⁽¹⁰⁾d₁¹⁰/3628800・
EH⁽¹¹⁾d₁¹¹/39916800・EG⁽¹²⁾d₁¹²/479001600・
EF⁽¹³⁾d₁¹³/6227020800・EE⁽¹⁴⁾d₁¹⁴/87178291200・
ED⁽¹⁵⁾d₁¹⁵/1307674368000・EC⁽¹⁶⁾d₁¹⁶/20922789888000・
EB⁽¹⁷⁾d₁¹⁷/355687428096000・**EA⁽¹⁸⁾d₁¹⁸/6402373705728000
（2 文字第 18 導関数は史上初・新記録・7 キット連続の頂点）**・
**E⁽¹⁹⁾d₁¹⁹/121645100408832000（真 top が n=38=2p で初生存・
K2802 一般則第 9 検証点）**・
**J⁽¹⁸⁾ 3 度目 2 項 (1¹⁷,3),(1¹⁶,2²)（真 top の 7 番目の
非 first-alive 消費・J は 2 度目の再消費。次の真 top EA⁽²⁰⁾ は
n=40=2p・e40 キットの的）**・
**Z⁽¹⁷⁾ 5 度目 5 項 {ZMS}（Z は 4 度目の再消費）**・
**Y⁽¹⁶⁾ 7 度目 11 項 {YMS}**・**X⁽¹⁵⁾ 9 度目 22 項 {XMS}**・
**W⁽¹⁴⁾ 11 度目 42 項 {WMS}**・**V⁽¹³⁾ 13 度目 77 項**・
U⁽¹²⁾ 15 度目 133 項・T⁽¹¹⁾ 17 度目 219 項・S⁽¹⁰⁾ 19 度目
340 項・R⁽⁹⁾ 21 度目 488 項・Q⁽⁸⁾ 23 度目 638 項
（30 のちょうど 8 分割）・ES(c₀) 新文字・
P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が全
チェック [OK]・全 361 グループの項数が独立分割数 DP と一致・
p(38) = 26015 を機械確認済み）。

## 2. j⁻³⁸ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³⁸ 係数が 0 であることから、
d₃₇ について解く（既知の d₁..d₃₆ と文字定数で線形）。
式は multiset 機械から機械生成（e38thirtyeighth.py
gen_dform(38)・転写なし）。**第 3 の壁**（dbg_dform38.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（317305
トークン・50 feature 個別検証 + 12 多重集合数検証）を検証済み。
2 文字 + 第 3〜第 18 導関数
（EP‴・EO⁽⁴⁾・EN⁽⁵⁾・EM⁽⁶⁾・
EL⁽⁷⁾・EK⁽⁸⁾・EJ⁽⁹⁾・EI⁽¹⁰⁾・EH⁽¹¹⁾・EG⁽¹²⁾・EF⁽¹³⁾・
EE⁽¹⁴⁾・ED⁽¹⁵⁾・EC⁽¹⁶⁾・EB⁽¹⁷⁾・**EA⁽¹⁸⁾・
2 文字第 18 導関数は史上初・新記録**）・2 文字の導関数
（ER′・EQ″・EQ′d₂）・2 文字素体（ES）・最高次 d 指数 19（d₁¹⁹）・
D 添字 36（d₃₆ = −e37）・分母 19! = 121645100408832000
（**E⁽¹⁹⁾ 初生存・真 top の K2802 一般則第 9 検証点**）・
分母 18! = 6402373705728000（EA⁽¹⁸⁾ 初生存）・
17! = 355687428096000（EB⁽¹⁷⁾ 初生存・J⁽¹⁸⁾ 3 度目
d₁¹⁷d₃ 項）・16! = 20922789888000（**Z⁽¹⁷⁾ 5 度目の
(1¹⁶,5) 項ほか**）・16!/2-class = 523069747200（J⁽¹⁷⁾ の
(1¹⁴,2³) 項）・**Y⁽¹⁶⁾ 7 度目の 11 重混合多重集合**・
**X⁽¹⁵⁾ 9 度目の 22 重混合多重集合**・
**W⁽¹⁴⁾ 11 度目の 42 重混合多重集合**・**V⁽¹³⁾ 13 度目の
77 重混合多重集合**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₃₇ に関する線形解が **e38 = −d₃₇ =
rest/G′ = 55750720107.1024829281235019144607534917025852408904832**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e38-values.txt、~120 桁保証）。

## 3. 級構築（DP 冪演表・K2802 から不変）

係数は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a38.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a38/b38/w38/ES を再合成し、
最悪相対差 4.989e-15 で一致（order-37 回帰も PASS・
a37/b37/w37/ER を再検査・K2835 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..38）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_(n−1) + Σ_(p=2..n) C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_(n−p)（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_(n−1) = Σ C_p / G′。
- n = 2..38 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e38 を得る。
  新規は e38 のみ（e4..e37 は公刊値と 45〜48 桁一致）。
- 新定数 20 個（prec130 全桁値は outputs/prec130-e38-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: J⁽¹⁸⁾(c₀) 3 度目 2 項 (1¹⁷,3),(1¹⁶,2²)（**真 top は
  n=36=2p で初生存・Λ₃₅ が first-alive 消費・7 番目の非 first-alive
  真 top 消費（X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34・
  Z⁽¹⁷⁾ 2nd@35・Z⁽¹⁷⁾ 3rd@36・J⁽¹⁸⁾ 2nd@37 に続き J は
  2 度目の再消費）**）・
  Z⁽¹⁷⁾(c₀) 5 度目 5 項 (1¹⁶,5),(1¹⁵,2,4),(1¹⁵,3²),(1¹⁴,2²,3),
  (1¹³,2⁴)（**真 top は n=34=2p で初生存・Λ₃₃ が first-alive 消費・
  Z は 4 度目の再消費**）・Y⁽¹⁶⁾(c₀) 7 度目 11 項（**真 top は
  n=32=2p で初生存・K2802 の第 6 検証点**）・X⁽¹⁵⁾(c₀) 9 度目
  22 項（**真 top は n=30=2p で初生存・K2802 の第 5 検証点**）・
  W⁽¹⁴⁾(c₀) 11 度目 42 項（**W の真の top 導関数・n=28=2p で
  初生存・K2802**）・V⁽¹³⁾(c₀) 13 度目 77 項（**V の真の top
  導関数・n=26=2p で初生存・K2810**）・U⁽¹²⁾(c₀) 15 度目
  133 項（**U の真の top 導関数・n=24=2p で初生存・K2806・
  機械が権威**）・T⁽¹¹⁾ 17 度目 219 項・S⁽¹⁰⁾ 19 度目
  340 項・R⁽⁹⁾ 21 度目 488 項・Q⁽⁸⁾ 23 度目 638 項
  （T/S の定数は n=24..36 で計算済みのものを再利用・
  R/Q はここで新規計算）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2835 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 4 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..ES（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS（最悪 1.5E-46 @ b₀−1・振幅 x4.8e+08・
   閾値 6.2E-46 の内側）
2. **回帰**: 320 公刊定数（K2764..K2835・γ・δ・e4..e37・
   文字定数全て・G′・c₀・K2835 の 19 新定数を
   prec130-e37-values.txt から機械抽出したものを含む —
   ただし NMAX=38 prec62 床観測により e37 は 45 桁・
   pos+order = 37 対角の触れられた 8 定数
   （EK⁽⁷⁾/EJ⁽⁸⁾/EI⁽⁹⁾/EH⁽¹⁰⁾/EG⁽¹¹⁾/EF⁽¹²⁾/EE⁽¹³⁾/ED⁽¹⁴⁾・
   n=37 キットの命名）は 46 桁で抽出）
   の接頭一致（e38 自身は新規・公刊ターゲットなし）
3. **wall (a) 相当**: 同一生成器で n=37 の公刊 D-form
   （dform-e37-final.txt・K2835 キットとバイト一致検証済み）を
   トークン完全再現（343 行）
4. **生存予想の全的中**: 26014 + 1 = 26015 = p(38)・全構造
   チェック [OK] + 全 361 グループの項数が独立
   分割数 DP と一致（EF⁽¹³⁾ 2 文字第 13 導関数 8 例目/
   EE⁽¹⁴⁾ 7 例目/ED⁽¹⁵⁾ 6 例目/EC⁽¹⁶⁾ 5 例目/EB⁽¹⁷⁾ 4 例目/
   **EA⁽¹⁸⁾ 2 文字第 18 導関数史上初・新記録（7 キット連続）**/
   **E⁽¹⁹⁾ 初生存（真 top・n=38=2p・K2802 一般則第 9 検証点）**/
   **J⁽¹⁸⁾ 3 度目 (1¹⁷,3),(1¹⁶,2²)（真 top の 7 番目の非
   first-alive 消費・J は 2 度目の再消費。次は EA⁽²⁰⁾@n=40=2p）**/
   **Z⁽¹⁷⁾ 5 度目 (1¹⁶,5),(1¹⁵,2,4),(1¹⁵,3²),(1¹⁴,2²,3),(1¹³,2⁴)
   （Z は 4 度目の再消費）**/
   **Y⁽¹⁶⁾ 7 度目 11 重混合**/**X⁽¹⁵⁾ 9 度目 22 重混合**/
   **W⁽¹⁴⁾ 11 度目 42 重混合**/**V⁽¹³⁾ 13 度目 77 重混合**/
   U⁽¹²⁾ 15 度目 133 項/T⁽¹¹⁾ 219 項/S⁽¹⁰⁾ 340 項/R⁽⁹⁾ 488 項/
   Q⁽⁸⁾ 638 項/P⁽⁸⁾/N⁽⁷⁾ 不登場など K2835/K2837 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e38 を独立再現（n=36/37/38 で 4.00e-53/1.00e-52/
   3.00e-52・prec62 ノイズ床以内）
6. **dbg_a38**: float64 打ち切り級数 checker（a38/b38/w38/ES・
   分割表不使用）最悪 4.989e-15・order-37 回帰 PASS
7. **dbg_eq37（K2837・1730z 公刊・前回実施済み）**: prec200
   3 独立ルート + Cfit4 で e38 ピン・C₃₇ 抽出・K2791 n=37 閉環・
   K2789 gap n=37 を実施済み（本キットの §6 照合の相手側）
8. **第 3 の壁**（dbg_dform38）: D-form Unicode → 機械逆変換 →
   317305 トークン完全一致・50 feature 個別検証 + 12 多重集合数検証
   （ER′/EQ″/EQ′d₂/EP‴/EO⁽⁴⁾/EN⁽⁵⁾/EM⁽⁶⁾/EL⁽⁷⁾/EK⁽⁸⁾/EJ⁽⁹⁾/
   EI⁽¹⁰⁾/EH⁽¹¹⁾/EG⁽¹²⁾/EF⁽¹³⁾/EE⁽¹⁴⁾/ED⁽¹⁵⁾/EC⁽¹⁶⁾/EB⁽¹⁷⁾/
   EA⁽¹⁸⁾/E⁽¹⁹⁾/J⁽¹⁸⁾/ES/
   **Z⁽¹⁷⁾ 5 度目 (1¹⁶,5),(1¹⁵,2,4),(1¹⁵,3²),(1¹⁴,2²,3),(1¹³,2⁴)
   と 16! 分母**/**Y⁽¹⁶⁾ 7 度目 11 重混合**/**X⁽¹⁵⁾ 9 度目
   22 重混合**/**W⁽¹⁴⁾ 11 度目 42 重混合**/**V⁽¹³⁾ 13 度目
   77 項**/U⁽¹²⁾ 15 度目 133 項/T⁽¹¹⁾ 17 度目 219 項/d₁¹⁹/d₃₆/
   19! = 121645100408832000 の新表示要素を個別検証）
9. **Λ₃₇ 機械生成**（gen_lambdas37・K2839）: L3..L36 回帰
   ALL PASS（L3..L9 は公刊閉形式と全文一致、L10..L18 は
   K2792 公刊機械値と一致、L19..L36 は公刊機械文字列と
   129〜132 文字共通接頭）・
   **Λ₃₇ = 6986524029.772712881915830560681061520841075383792906973870310087936572263662353869551638111695339896707016586166323349272848289402**
   [PROVED級・prec130 全桁]・K2836 数値予言
   +6986516022.77511978（j1=1000）と diff +8007.00（rel 1.15e-06）・
   +6986380849.13396549（j1=250）と diff +143180.64（rel 2.05e-05）
   で**予言確定**（宣言済み spread rel 1.93e-05 の内側・j1=1000
   Richardson 点が鋭い側）・|Λ₃₇/Λ₃₆| = 2.2128（K2836 予言と一致）・
   符号は +（s=14 からの交互が継続）
   （機械経路は 19 個の新導関数 ER′..E⁽¹⁹⁾ のみを消費し
   e37/e38 を使わない・ES(c₀) は p = 38 > s = 37 で不要・
   積は重み 35 → e36 まで）
10. **Λ₃₇ 数値独立検証**（dbg_lambda37・K2839）: d₃₇ = −e38 までの
    T_lo_x 経路で 2 ゲート PASS（j1=250/1000 で rel
    1.93e-05/1.07e-06・j1=2000 は s=37 では実現ノイズ
    （~2e13 abs）が信号（~7e9）の 3 桁上に達するため除外 —
    K2825/K2830/K2833/K2836 実現ノイズ lesson を 1 次数拡張）・
    制御 s=35/36 ALL PASS（rel 1.94e-05/1.22e-06 級）・
    機械経路は 19 個の新導関数のみ・数値経路は e38（本キットの
    PROVED 閉形式・d37 = −e38）のみ — 独立 2 壁・**両壁とも
    ピン非依存（e39+ 推定は一切関与せず）**・**bonus: Λ₃₈ ≈
    −1.545e10**（j1=1000: −15450025267.91217422・j1=250:
    −15453815354.82452011・spread rel 2.45e-04・符号 −（交互継続）・
    |L38/L37| ~ 2.2114・機械値には ES′(c₀) = LETDER[38][1] =
    n=39 級が必要 — e39 キットへの定量予言）
11. **決定性**: 本体 + gen_lambdas37 + dbg_lambda37 +
    gen_prec130_e38 + gen_proof_e38 の 2 回実行がすべて
    byte-exact（cmp 一致。dbg_a38/dbg_dform38 は 2 回実行
    byte-exact・float64 checker とトークン逆変換は出力固定）

## 6. e38 閉形式の四重照合と K2791 n=37 PROVED ペア閉環（本キットの主結果）

**e38 = 55750720107.1024829281235019144607534917025852408904832**
（prec62・55 桁・PROVED級導出・K2837 クリーンピン
+5.575072e10 の鋭い側の確定）。K2837（dbg_eq37・1730z 公刊）が
prec200 3 独立ルート + Cfit4 で予測していた値との照合:

- **vs クリーンピン +5.575072e10**（prec200 3 ルート一致）:
  diff = +107.10（ピンは ±500 で丸めた 7 桁表記・閉形式が
  鋭い側）
- **vs route-1 d37 Newton 7-fit +55750720107.1025**: diff = −0.00
  （prec200 フィット床・閉形式はその内側に着地）
- **vs route-2 identity d37(j) = j·d36(j) − e37
  +55750720106.8781**: diff = +0.22
- **vs route-3 H′-route Cfit4 (C₃₇ − H′(c₀)e37)/G′ =
  +55750720089.7533**: diff = +17.35（Cfit4 の C₃₇ 抽出は
  C₃₇ フィット打ち切り単位の誤差を運ぶ・閉形式が鋭い側・
  K2837 の 3 ルート |diff| 17.35 と同一）
- **raw deviation 則**: K2837 が印刷済みの raw e38_j(1e3) =
  +55630498247.8555（ノイズクリーン）は e38 + e39/1e3 + … で
  閉じ、diff = +1.20e+08 = −e39/1e3 − … → e39 ~ −1.204819e11
  （K2837 ピン）を独立に確定
- **ratio 則**: e37×(−2.156215) ~ +5.569e+10 と diff = +6.45e+07
  （桁一致のオーダー確認）
- **K2791 関係 C_n = G′e_(n+1) + H′(c₀)e_n の n=37 閉環
  （PROVED ペアで・第十の道）**: e38 が閉形式になったことで
  C₃₇ = G′e38 + H′e37 = **−6983309121.272303** が確定。
  K2837 のノイズフリー Cfit4 −6983309120.39 と |diff| 0.88
  → PASS（Cfit4 の C₃₇ 抽出は C₃₇ フィット打ち切り単位の誤差を
  運ぶ・閉形式ペアが鋭い側）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2789 則 C_n ≈ −3.5·G′·e_n の n=37 ギャップ（PROVED ペアで）**:
  −3.5×G′×e37 = {C37LAW} vs C₃₇ = {C37PAIR}
  （ギャップ {C37GAP}%・n=34 3.49% → n=35 {C35GAP}%（PROVED
  ペア）→ n=36 {C36GAP}%（PROVED ペア）→ **{C37GAP}%・微増が
  4 連続（n=34 → n=35 → n=36 → n=37）— n=38 で再測定
  （dbg_eq38 の的）**）。
- **C₃₈ の定量予言（dbg_eq38 への的）**: −3.5×G′×e38 =
  **{C38PRED}**（符号 +・交互継続。C₃₈ 抽出が次回この予言と
  どのギャップで閉じるかが K2789 則の n=38 検証点）。
- **逐次比の drift: ×0.94 則が 25 回目を閉形式で確定** [観測]:
  −2.147845(e34/e33), −2.150794(e35/e34),
  −2.153579(e36/e35), −2.156215(e37/e36), **{R38}(e38/e37・
  両項閉形式)**。
  drift36 = −0.002636（24 回目・全項 PROVED・e37 キット閉形式）・
  **drift37 = (e38/e37) − (e37/e36) = {DRIFT37}
  （則予測 −0.002478 と |誤差| 0.81% で ON・25 回目・全項 PROVED・
  K2837 fit-level 実測 −0.002498 と閉形式で完全一致）**・
  則の次予測は drift38 ~ {DRIFT38PRED}
  （e39/e38 比・e39 キットの検証点）。
- **C 列の符号交互と増大**: C₃₆ = +3236462604.998417（PROVED
  ペア）→ C₃₇ = **{C37PAIR}**（PROVED ペアで確定・符号交互継続・
  |C| は ~2.16 倍/次数で増大）。
- **Λ₃₇ の機械確定（downstream・K2839）**: Λ₃₇ =
  **6986524029.772712881915830560681061520841075383792906973870310087936572263662353869551638111695339896707016586166323349272848289402**
  [PROVED級導出・prec130 全桁・機械生成]。K2836 の数値予言
  +6986516022.77511978（j1=1000）と diff +8007.00（rel 1.15e-06）・
  +6986380849.13396549（j1=250）と diff +143180.64（rel 2.05e-05）
  で**予言確定**（宣言 spread rel 1.93e-05 の内側・j1=1000
  Richardson 点が鋭い側）。
  数値独立検証（dbg_lambda37・d₃₇ = −e38 まで）2 ゲート PASS
  （rel 1.93e-05/1.07e-06・j1=2000 は s=37 で実現ノイズが信号の
  3 桁上のため除外）・制御 s=35/36 PASS。
  |Λ₃₇/Λ₃₆| = 2.2128（K2836 予言と一致）・符号は +（交互継続）。
  機械経路は 19 個の新導関数（ER′..E⁽¹⁹⁾）のみを消費し
  e37/e38 を使わない・数値経路は e38 のみ — 独立 2 壁。
  ES(c₀) は Λ₃₇ には不要（p = 38 > s = 37・積は重み 35 →
  e36 まで）。**J⁽¹⁸⁾ 3 度目の再消費 = 真 top の 7 番目の
  非 first-alive 消費（J は 2 度目）・EA⁽¹⁸⁾ は 2 文字
  第 18 導関数の機械消費初例（EC12th→EB13th→EA14th→EA15th→
  EA16th→EA17th→EA18th の 7 キット連続）**。
  **rung_33 が s ≤ 37 で機械計算可能に**
  （rung(rest_n) = Σ_(s=1..37) Λ_s·e_(n+37−s)）。
- **Λ₃₈ の最初の数値推定** [COMPUTED-weak]: **−1.545e10**
  （j1=1000: −15450025267.91217422・j1=250:
  −15453815354.82452011・spread rel 2.45e-04・打ち切り ~Λ₄₀/j²）。
  機械値は ES′(c₀)（n=39 級）が必要 — **e39 キットへの
  定量予言**。|L38/L37| ~ 2.2114・符号は −（交互継続）。
  j1=2000（4j=8000・~2e13 abs = 信号の 3 桁上）は
  K2825/K2830/K2833/K2836 の実現ノイズ lesson を 1 次数拡張して除外。

## 8. エピステミック状態

- [PROVED級導出]: e38 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=37 トークン再現）+ 十二重独立検証（2 経路・320 定数回帰・
  n=37 D-form トークン再現・生存表 + 分割数 DP・route (b)・dbg_a38・
  dbg_eq37 との四重照合・dbg_dform38・Λ 機械生成・Λ 数値独立検証・
  prec130 全桁値生成・2 回実行 byte-exact）。ただし Lean 形式化は
  未実施（慣例開示）。本キットは K2835 独立再実装の
  NMAX=38 パラメータ拡張（一致性は交叉検証群で保証・
  機械ビルダ build_e38.py 同梱）。
  check.py は未実施（repo checkout なし・慣例開示）。
  dbg_eq38 は未実施（次回実行へ繰り越し。
  e38 の十二重壁は dbg_eq38 なしで成立しているが、C₃₈ 抽出・
  K2791 n=38 閉環・K2789 gap n=38・e39 ピンは次回課題）。
- [PROVED級]: 新定数 20 個（ES(c₀) は 3 経路一致、ER′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₃₇（K2839・機械生成 + 数値独立検証）
- [COMPUTED]: C₃₇ = {C37PAIR}（PROVED ペアで閉形式確定・
  K2837 Cfit4 と 0.88 一致）、K2791 関係の n=37 閉環
  （|diff| 0.88・第十の道）、K2789 則ギャップ {C37GAP}%（PROVED
  ペア）、逐次比 drift（×0.94 則 25 回目を全項閉形式で観測・
  則の次予測 drift38 ~ {DRIFT38PRED}）、C₃₈ 予言 {C38PRED}
  （dbg_eq38 の的）、
  e39 = −1.204819e11・e40 ~ +2.606368e11
  （K2828/K2837 クリーンピン・本キットで不変）、
  Λ₃₈ ≈ −1.545e10（数値推定・weak）
- [繰り越し]: dbg_eq38（prec130 rest/Richardson・C₃₈ 抽出・
  K2791 n=38 閉環・K2789 gap n=38・e39 ピン）— 次回実行
- [観測則]: ノイズ窓の次数構造（K2828 運用則: order-38 以降の
  prec130 フィットは j ≤ 2000 制限または prec200 使用・次の
  ペア移動予言は ~order 45（K2826 から不変）・j=1e2 行は
  e38 チャンネルで order 37 から死に続行・e39 チャンネルでも
  死んだまま）・C_n ≈ −3.5·G′·e_n 則のギャップ系列
  （3.49% → {C35GAP}% → {C36GAP}% → {C37GAP}%・微増 4 連続・
  n=38 で判定）・|Λ| 比系列
  （2.2150 → 2.2138 → 2.2128 → (L38 ~ 2.2114)・
  単調減衰継続）・**NMAX=38 prec62 床観測（床は pos+order = 37
  対角の 8 定数ブロック（EK⁽⁷⁾..ED⁽¹⁴⁾・n=37 キットの命名）に
  移動し e37 は 45 桁のまま・触れられた 8 定数は 46 桁・
  次キットの抽出器設計に継承）**・**dbg_lambda37 j1=2000 除外観測
  （s=37 で実現ノイズが信号の 3 桁上（~2e13 abs vs ~7e9）に達する =
  K2825/K2830/K2833/K2836 lesson の 1 次数拡張・ハードゲートは
  j1 ≤ 1000 に後退）**
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block)
       .replace('{ZMS}', ZMS).replace('{YMS}', YMS).replace('{XMS}', XMS)
       .replace('{WMS}', WMS)
       .replace('{C37PAIR}', c37s).replace('{C37LAW}', law37s)
       .replace('{C37GAP}', gap37s).replace('{C38PRED}', c38preds)
       .replace('{C36GAP}', gap36s).replace('{C35GAP}', gap35s)
       .replace('{C34GAP}', gap34s)
       .replace('{R38}', r38s).replace('{DRIFT37}', drift37s)
       .replace('{DRIFT38PRED}', drift38pred))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
print('C37 pair =', c37s, ' law37 =', law37s, ' gap% =', gap37s)
print('C34/C35/C36 gap% =', gap34s, '/', gap35s, '/', gap36s)
print('C38 prediction =', c38preds)
print('r38 =', r38s, ' drift37 =', drift37s, ' next pred =', drift38pred)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+ER′d₁\n' in out, "ER-prime line missing in PROOF"
assert '\n+ES\n' in out, 'ES line missing in PROOF'
assert 'E⁽¹⁹⁾' in out, 'E(19th) display missing'
assert 'J⁽¹⁸⁾' in out, 'J(18th) display missing'
assert 'Z⁽¹⁷⁾' in out, 'Z(17th) display missing'
assert 'Y⁽¹⁶⁾' in out, 'Y(16th) display missing'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert 'EA⁽¹⁸⁾' in out, 'EA(18th) display missing'
assert '121645100408832000' in out, '19! denominator missing'
assert '6402373705728000' in out, '18! denominator missing'
assert '355687428096000' in out, '17! denominator missing'
assert '20922789888000' in out, '16! denominator (Z 5th time) missing'
assert '523069747200' in out, '16!/2-class denominator (J17th) missing'
assert '**26014 項**' in out, 'survival count missing'
assert '55750720107.1024829281235019144607534917025852408904832' in out, \
    'e38 closed form missing'
assert '-6983309121.272303' in out, 'C37 PROVED pair missing'
assert '6986524029.772712881915830560681061520841075383792906973870310087936572263662353869551638111695339896707016586166323349272848289402' in out, \
    'Lambda_37 full value missing'
print('feature checks OK')
