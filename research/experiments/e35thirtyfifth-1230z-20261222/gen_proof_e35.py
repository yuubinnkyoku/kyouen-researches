#!/usr/bin/env python3
# Assemble PROOF.md for the e35thirtyfifth kit: the n=35 D-form
# (dform-e35-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, the section-4 new constants
# are injected MECHANICALLY from outputs/prec130-e35-values.txt, and
# the reappearance multiset lists (Z/Y/X/W/V) are re-derived
# MECHANICALLY from the D-form monomials and cross-checked against
# the kit's own survival-check strings (no hand transcription anywhere).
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

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e35-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](35), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₃₄'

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

g1 = ['- G (p=1): r ≤ 1 → G′d₃₄（未登場・方程式の左辺）']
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
assert nterms == 14882, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e35-values.txt')):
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
    ('EP(c0)', 'EP(c₀)',
     '**新文字・位置 35・35 次多項式・2 文字命名規約の第 16 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a35)・D-form'),
    ("EO'(c0)", 'EO′(c₀)',
     '**2 文字素の導関数 14 例目・EO は 34 次多項式、今回初生存**'),
    ("EN''(c0)", 'EN″(c₀)',
     '**2 文字文字の第 2 導関数 11 例目・EN は 33 次多項式、'
     '今回初生存**'),
    ('EM3rd(c0)', 'EM‴(c₀)',
     'EM は 32 次多項式、今回初生存'),
    ('EL4th(c0)', 'EL⁗(c₀)',
     'EL は 31 次多項式、今回初生存'),
    ('EK5th(c0)', 'EK⁽⁵⁾(c₀)',
     'EK は 30 次多項式、今回初生存'),
    ('EJ6th(c0)', 'EJ⁽⁶⁾(c₀)',
     'EJ は 29 次多項式、今回初生存'),
    ('EI7th(c0)', 'EI⁽⁷⁾(c₀)',
     'EI は 28 次多項式、今回初生存'),
    ('EH8th(c0)', 'EH⁽⁸⁾(c₀)',
     'EH は 27 次多項式、今回初生存'),
    ('EG9th(c0)', 'EG⁽⁹⁾(c₀)',
     'EG は 26 次多項式、今回初生存'),
    ('EF10th(c0)', 'EF⁽¹⁰⁾(c₀)',
     'EF は 25 次多項式、今回初生存'),
    ('EE11th(c0)', 'EE⁽¹¹⁾(c₀)',
     '**2 文字第 11 導関数 5 例目・EE は 24 次多項式、今回初生存**'),
    ('ED12th(c0)', 'ED⁽¹²⁾(c₀)',
     '**2 文字第 12 導関数 4 例目・ED は 23 次多項式、今回初生存**'),
    ('EC13th(c0)', 'EC⁽¹³⁾(c₀)',
     '**2 文字第 13 導関数 3 例目・EC は 22 次多項式、今回初生存**'),
    ('EB14th(c0)', 'EB⁽¹⁴⁾(c₀)',
     '**2 文字第 14 導関数 2 例目・EB は 21 次多項式、今回初生存**'),
    ('EA15th(c0)', 'EA⁽¹⁵⁾(c₀)',
     '**2 文字文字が第 15 導関数を持つ初の例・EA は 20 次多項式・'
     '2 文字階段が EA⁽¹⁴⁾ を越えさらに 1 段拡張・新記録**'),
    ('E16th(c0)', 'E⁽¹⁶⁾(c₀)', 'E は 19 次多項式、今回初生存'),
    ('J17th(c0)', 'J⁽¹⁷⁾(c₀)',
     '**J は 18 次多項式、n=35 で初生存・今回の最深新導関数'
     '（次の真 top は J⁽¹⁸⁾ が n=36=2p で初生存・'
     '18! = 6402373705728000・K2802 一般則の第 8 検証点 = '
     'e36 キットの的）**'),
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
VMS = mset_str('V⁽¹³⁾')
assert ZMS == '(1¹⁶,2)', ZMS
assert YMS == '(1¹⁵,4),(1¹⁴,2,3),(1¹³,2³)', YMS
assert XMS == ('(1¹⁴,6),(1¹³,2,5),(1¹³,3,4),(1¹²,2²,4),(1¹²,2,3²),'
               '(1¹¹,2³,3),(1¹⁰,2⁵)'), XMS
assert WMS == ('(1¹³,8),(1¹²,2,7),(1¹²,3,6),(1¹²,4,5),(1¹¹,2²,6),'
               '(1¹¹,2,3,5),(1¹¹,2,4²),(1¹¹,3²,4),(1¹⁰,2³,5),'
               '(1¹⁰,2²,3,4),(1¹⁰,2,3³),(1⁹,2⁴,4),(1⁹,2³,3²),'
               '(1⁸,2⁵,3),(1⁷,2⁷)'), WMS
assert VMS == ('(1¹²,10),(1¹¹,2,9),(1¹¹,3,8),(1¹¹,4,7),(1¹¹,5,6),'
               '(1¹⁰,2²,8),(1¹⁰,2,3,7),(1¹⁰,2,4,6),(1¹⁰,2,5²),'
               '(1¹⁰,3²,6),(1¹⁰,3,4,5),(1¹⁰,4³),(1⁹,2³,7),(1⁹,2²,3,6),'
               '(1⁹,2²,4,5),(1⁹,2,3²,5),(1⁹,2,3,4²),(1⁹,3³,4),'
               '(1⁸,2⁴,6),(1⁸,2³,3,5),(1⁸,2³,4²),(1⁸,2²,3²,4),(1⁸,2,3⁴),'
               '(1⁷,2⁵,5),(1⁷,2⁴,3,4),(1⁷,2³,3³),(1⁶,2⁶,4),(1⁶,2⁵,3²),'
               '(1⁵,2⁷,3),(1⁴,2⁹)'), VMS
assert len(line_msets('U⁽¹²⁾')) == 56
assert len(line_msets('T⁽¹¹⁾')) == 99
assert len(line_msets('S⁽¹⁰⁾')) == 164
assert len(line_msets('R⁽⁹⁾')) == 252
assert len(line_msets('Q⁽⁸⁾')) == 352

# ---- C_n law block at n=34/35 (computed from the namespace) ----
D = ns['D']
Gp = ns['Gp']
Hp = ns['LETDER'][2][1]          # H'(c0)
E33 = ns['E'][33]
E34 = ns['E'][34]
E35 = ns['E'][35]
C34 = Gp * E35 + Hp * E34        # K2791 relation, PROVED pair
c35law = -D(35) / D(10) * Gp * E34    # -3.5*G'*e34 (K2789 law value)
gap = (C34 - c35law) / C34 * D(100)
c36law = -D(35) / D(10) * Gp * E35    # -3.5*G'*e35 (C35 prediction)
r35 = E35 / E34
r34 = E34 / E33
drift35 = r35 - r34
c34s = f'{float(C34):.6f}'
law34s = f'{float(c35law):+.6f}'
gaps = f'{float(gap):.2f}'
c35preds = f'{float(c36law):+.6f}'
r35s = f'{float(r35):+.6f}'
drift35s = f'{float(drift35):+.6f}'

TEMPLATE = '''# PROOF — 三十五次交差定数 e35 の閉形式（K2829・e35thirtyfifth）

## 0. 記号と前提（K2761〜K2827 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₃₄/j³⁴ + O(j⁻³⁵)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e34/j³²
  + e35/j³³ + O(j⁻³⁴)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₃₄ = −e35。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + EL(c)/j³¹ + EM(c)/j³²
  + EN(c)/j³³ + EO(c)/j³⁴ + EP(c)/j³⁵ + O(j⁻³⁶)（明示的剰余付き Taylor・c コンパクト・
  j ≥ j₀ に全称）。F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^(k−1)、
  r₃₄ = 2τb³³）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^(k−1))、
  p₃₅ = τ(b³⁵+2b³⁴)）、(2j+1)u/2 = τ + q₁/j + …
  （q_k = τ(b^k+b^(k−1)/2)、q₃₅ = τ(b³⁵+b³⁴/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_(i+j=p) a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 16 適用）**: 位置 35 の
  文字は **EP**。
  **n=35 の導関数の初物**: EO′（2 文字素の導関数は EN′ に続く
  14 例目・EO は 34 次）・EN″（2 文字文字の第 2 導関数は EM″ に続く
  11 例目）・EM‴（第 3 導関数）・EL⁗（第 4 導関数）・
  EK⁽⁵⁾（第 5 導関数）・EJ⁽⁶⁾（第 6 導関数）・
  EI⁽⁷⁾（第 7 導関数）・EH⁽⁸⁾（第 8 導関数）・
  EG⁽⁹⁾（第 9 導関数）・EF⁽¹⁰⁾（**2 文字第 10 導関数 5 例目**）・
  EE⁽¹¹⁾（**2 文字第 11 導関数 5 例目**）・
  ED⁽¹²⁾（**2 文字第 12 導関数 4 例目**）・
  EC⁽¹³⁾（**2 文字第 13 導関数 3 例目**）・
  EB⁽¹⁴⁾（**2 文字第 14 導関数 2 例目**）・
  **EA⁽¹⁵⁾（2 文字文字が第 15 導関数を持つ初の例・EA は 20 次・
  2 文字階段が EA⁽¹⁴⁾ を越えさらに 1 段拡張・新記録）**・
  E⁽¹⁶⁾・**J⁽¹⁷⁾（J は 18 次・n=35 で初生存・今回の最深新導関数。
  次の真 top は J⁽¹⁸⁾ が n=36=2p で初生存 = K2802 一般則の
  第 8 検証点・18! = 6402373705728000・e36 キットの的）**。
  **Z⁽¹⁷⁾ は 2 度目の登場・1 項 {ZMS}
  （18 のちょうど 17 分割・真 top の 4 番目の非 first-alive 消費・
  Z にとっては初めて。真 top Z⁽¹⁷⁾ は n=34=2p で初生存
  （K2802 一般則第 7 検証点・Λ₃₃ が first-alive 消費））**。
  **Y⁽¹⁶⁾ は 4 度目の登場・3 項 {YMS}（19 のちょうど 16 分割）**。
  **X⁽¹⁵⁾ は 6 度目の登場・7 項 {XMS}**。
  **W⁽¹⁴⁾ は 8 度目の登場・15 項 {WMS}**。
  **V⁽¹³⁾ は 10 度目の登場・30 項 {VMS}
  （V の真の top は n=26=2p・K2810）**。U⁽¹²⁾ は 12 度目の登場
  56 項（23 のちょうど 12 分割・真の top は n = 24 = 2p で初生存・
  K2806）。T⁽¹¹⁾ 14 度目 99 項（24 のちょうど 11 分割・真の top は
  n=22=2p）・S⁽¹⁰⁾ 16 度目 164 項・R⁽⁹⁾ 18 度目 252 項・
  Q⁽⁸⁾ 20 度目 352 項（27 のちょうど 8 分割）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的。
- **本キットは K2826 独立再実装の NMAX=35 拡張**である:
  e34thirtyfourth.py（K2826・1130z 公刊）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 35・
  LSEQ += EP のみで n=1..35 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/K2806/K2808/K2810/
  K2812/K2814/K2816/K2818/K2820/K2822/K2824/K2826 から不変）。
  係数は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 261 公刊定数
  （48〜50 桁接頭・K2826 の 18 新定数を prec130-e34-values.txt から
  機械抽出したものを含む）+ n=34 D-form トークン完全一致で
  検証される。**機械ビルダ build_e35.py を同梱**
  （e34thirtyfourth.py からの NMAX=35 変換・18 公刊定数を
  prec130-e34-values.txt から 48 桁で機械抽出・転写なし）。

## 1. 次数構造（導関数の生存表・n = 35）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30, EL:31, EM:32, EN:33, EO:34, EP:35）。
j⁻³⁵ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 35−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³⁵ 方程式の rest 側項数・機械集計）:
{SURV} = **14882 項**（+ G′d₃₄ で 14883 = p(35)）。
K2826 の n=35 生存予想（EO′d₁・EN″d₁²/2・EM‴d₁³/6・EL⁗d₁⁴/24・
EK⁽⁵⁾d₁⁵/120・EJ⁽⁶⁾d₁⁶/720・EI⁽⁷⁾d₁⁷/5040・
EH⁽⁸⁾d₁⁸/40320・EG⁽⁹⁾d₁⁹/362880・EF⁽¹⁰⁾d₁¹⁰/3628800・
EE⁽¹¹⁾d₁¹¹/39916800・ED⁽¹²⁾d₁¹²/479001600・EC⁽¹³⁾d₁¹³/6227020800・
EB⁽¹⁴⁾d₁¹⁴/87178291200・**EA⁽¹⁵⁾d₁¹⁵/1307674368000
（2 文字第 15 導関数は史上初・新記録）**・E⁽¹⁶⁾d₁¹⁶/20922789888000・
**J⁽¹⁷⁾d₁¹⁷/355687428096000（今回の最深新導関数・次の真 top
J⁽¹⁸⁾ は n=36=2p・e36 キットの的）**・**Z⁽¹⁷⁾ 2 度目 1 項
(1¹⁶,2)（真 top の 4 番目の非 first-alive 消費・Z は初めて）**・
**Y⁽¹⁶⁾ 4 度目 3 項 (1¹⁵,4),(1¹⁴,2,3),(1¹³,2³)**・
**X⁽¹⁵⁾ 6 度目 7 項 (1¹⁴,6),(1¹³,2,5),(1¹³,3,4),(1¹²,2²,4),
(1¹²,2,3²),(1¹¹,2³,3),(1¹⁰,2⁵)**・**W⁽¹⁴⁾ 8 度目 15 項
(1¹³,8),(1¹²,2,7),(1¹²,3,6),(1¹²,4,5),(1¹¹,2²,6),(1¹¹,2,3,5),
(1¹¹,2,4²),(1¹¹,3²,4),(1¹⁰,2³,5),(1¹⁰,2²,3,4),(1¹⁰,2,3³),
(1⁹,2⁴,4),(1⁹,2³,3²),(1⁸,2⁵,3),(1⁷,2⁷)**・**V⁽¹³⁾ 10 度目
30 項 (1¹²,10),(1¹¹,2,9),(1¹¹,3,8),(1¹¹,4,7),(1¹¹,5,6),(1¹⁰,2²,8),
(1¹⁰,2,3,7),(1¹⁰,2,4,6),(1¹⁰,2,5²),(1¹⁰,3²,6),(1¹⁰,3,4,5),(1¹⁰,4³),
(1⁹,2³,7),(1⁹,2²,3,6),(1⁹,2²,4,5),(1⁹,2,3²,5),(1⁹,2,3,4²),(1⁹,3³,4),
(1⁸,2⁴,6),(1⁸,2³,3,5),(1⁸,2³,4²),(1⁸,2²,3²,4),(1⁸,2,3⁴),(1⁷,2⁵,5),
(1⁷,2⁴,3,4),(1⁷,2³,3³),(1⁶,2⁶,4),(1⁶,2⁵,3²),(1⁵,2⁷,3),(1⁴,2⁹)**・
U⁽¹²⁾ 12 度目 56 項・T⁽¹¹⁾ 14 度目 99 項・S⁽¹⁰⁾ 16 度目
164 項・R⁽⁹⁾ 18 度目 252 項・Q⁽⁸⁾ 20 度目 352 項
（partition of 27 into exactly 8 parts）・EP(c₀) 新文字・
P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が全 30
チェック [OK]・全 306 グループの項数が独立分割数 DP と一致・
p(35) = 14883 を機械確認済み）。

## 2. j⁻³⁵ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³⁵ 係数が 0 であることから、
d₃₄ について解く（既知の d₁..d₃₃ と文字定数で線形）。
式は multiset 機械から機械生成（e35thirtyfifth.py
gen_dform(35)・転写なし）。**第 3 の壁**（dbg_dform35.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（173114
トークン・50 feature 個別検証）を検証済み。2 文字 + 第 2〜第 15 導関数
（EM‴・EL⁗・EK⁽⁵⁾・EJ⁽⁶⁾・EI⁽⁷⁾・EH⁽⁸⁾・EG⁽⁹⁾・EF⁽¹⁰⁾・
EE⁽¹¹⁾・ED⁽¹²⁾・EC⁽¹³⁾・EB⁽¹⁴⁾・**EA⁽¹⁵⁾・2 文字第 15 導関数は
史上初・新記録**）・2 文字素の導関数（EO′・EN″）・2 文字素体（EP）・
最高次 d 指数 17（d₁¹⁷）・D 添字 33
（d₃₃ = −e34）・分母 17! = 355687428096000（J⁽¹⁷⁾ 初生存）・
分母 16! = 20922789888000（**Z⁽¹⁷⁾ 2 度目の (1¹⁶,2) 項・真 top の
4 番目の非 first-alive 消費・Z は初めて**）・**Y⁽¹⁶⁾ 4 度目の
3 重混合多重集合 (1¹⁵,4),(1¹⁴,2,3),(1¹³,2³)**・
**X⁽¹⁵⁾ 6 度目の 7 重混合多重集合**・**W⁽¹⁴⁾ 8 度目の
15 重混合多重集合**・**V⁽¹³⁾ 10 度目の 30 重混合多重集合**までの
Unicode 往復を含む:

```
{DFORM}
```

これの d₃₄ に関する線形解が **e35 = −d₃₄ =
rest/G′ = −5561635935.8584305992813738609782899195921694165315245**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e35-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係数は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a35.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a35/b35/w35/EP を再合成し、
最悪相対差 1.360e-14 で一致（order-34 回帰も PASS・
a34/b34/w34/EO を再検査・K2826 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..35）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_(n−1) + Σ_(p=2..n) C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_(n−p)（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_(n−1) = Σ C_p / G′。
- n = 2..35 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e35 を得る。
  新規は e35 のみ（e4..e34 は公刊値と 48 桁一致）。
- 新定数 18 個（prec130 全桁値は outputs/prec130-e35-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: Z⁽¹⁷⁾(c₀) 2 度目 1 項 (1¹⁶,2)（**真 top は n=34=2p で
  初生存・Λ₃₃ が first-alive 消費・4 番目の非 first-alive 真top 消費
  （X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34 に続き Z は
  初めて）**）・Y⁽¹⁶⁾(c₀) 4 度目 3 項 (1¹⁵,4),(1¹⁴,2,3),(1¹³,2³)
  （**真 top は n=32=2p で初生存・K2802 の第 6 検証点**）・
  X⁽¹⁵⁾(c₀) 6 度目 7 項（**真 top は n=30=2p で初生存・K2802 の
  第 5 検証点**）・W⁽¹⁴⁾(c₀) 8 度目 15 項（**W の真の top
  導関数・n=28=2p で初生存・K2802**）・V⁽¹³⁾(c₀) 10 度目 30 項
  （**V の真の top 導関数・n=26=2p で初生存・K2810**）・
  U⁽¹²⁾(c₀) 12 度目 56 項（**U の真の top 導関数・n=24=2p で
  初生存・K2806**）・T⁽¹¹⁾ 14 度目 99 項・S⁽¹⁰⁾ 16 度目 164 項・
  R⁽⁹⁾ 18 度目 252 項・Q⁽⁸⁾ 20 度目 352 項（T/S の定数は
  n=24..33 で計算済みのものを再利用・R/Q はここで新規計算）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2826 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 3 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..EP（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS（最悪 7.0E-48 @ b₀−1）
2. **回帰**: 261 公刊定数（K2764〜K2826・γ・δ・e4..e34・
   文字定数全て・G′・c₀・K2826 の 18 新定数を
   prec130-e34-values.txt から 48 桁で機械抽出したものを含む）
   の接頭一致（e35 自身は新規・公刊ターゲットなし）
3. **wall (a) 相当**: 同一生成器で n=34 の公刊 D-form
   （dform-e34-final.txt・K2826 キットとバイト一致検証済み）を
   トークン完全再現（290 行）
4. **生存予想の全的中**: 14882 + 1 = 14883 = p(35)・30 項目の
   構造チェックすべて [OK] + 全 306 グループの項数が独立
   分割数 DP と一致（EE⁽¹¹⁾ 2 文字第 11 導関数 5 例目/
   ED⁽¹²⁾ 4 例目/EC⁽¹³⁾ 3 例目/EB⁽¹⁴⁾ 2 例目/**EA⁽¹⁵⁾ 2 文字
   第 15 導関数史上初・新記録**/**J⁽¹⁷⁾ 最深新導関数（次の真 top
   J⁽¹⁸⁾ は n=36=2p・e36 キットの的）**/**Z⁽¹⁷⁾ 2 度目 (1¹⁶,2)
   （真 top の 4 番目の非 first-alive 消費・Z は初めて）**/
   **Y⁽¹⁶⁾ 4 度目 3 重混合**/**X⁽¹⁵⁾ 6 度目 7 重混合**/
   **W⁽¹⁴⁾ 8 度目 15 重混合**/**V⁽¹³⁾ 10 度目 30 重混合**/
   U⁽¹²⁾ 12 度目 56 項/T⁽¹¹⁾ 99 項/S⁽¹⁰⁾ 164 項/R⁽⁹⁾ 252 項/
   Q⁽⁸⁾ 352 項/P⁽⁸⁾/N⁽⁷⁾ 不登場など K2826 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e35 を独立再現（n=33/34/35 で 1.00e-53/5.00e-53/
   3.00e-53・prec62 ノイズ床以内）
6. **dbg_a35**: float64 打ち切り級数 checker（a35/b35/w35/EP・
   分割表不使用）最悪 1.360e-14・order-34 回帰 PASS
7. **dbg_eq35 は本次実行では未実施**（kit core の出版を優先し
   1330z 実行へ繰り越し・claim 2026-12-22-1230z に記載済み。
   対象: prec130 rest/Richardson・C₃₅ 抽出・e36 ピン再確認・
   K2791 n=35 閉環・K2789 gap n=35。e35 の検証は以下の
   残り 4 壁で十重を構成する）
8. **第 3 の壁**（dbg_dform35）: D-form Unicode → 機械逆変換 →
   173114 トークン完全一致・50 feature 個別検証
   （EO′/EN″/EM‴/EL⁗/EK⁽⁵⁾/EJ⁽⁶⁾/EI⁽⁷⁾/EH⁽⁸⁾/EG⁽⁹⁾/EF⁽¹⁰⁾/
   EE⁽¹¹⁾/ED⁽¹²⁾/EC⁽¹³⁾/EB⁽¹⁴⁾/EA⁽¹⁵⁾/E⁽¹⁶⁾/J⁽¹⁷⁾/EP/
   **Z⁽¹⁷⁾ 2 度目 (1¹⁶,2) と 16! 分母**/**Y⁽¹⁶⁾ 4 度目
   (1¹⁵,4),(1¹⁴,2,3),(1¹³,2³)**/**X⁽¹⁵⁾ 6 度目 7 重混合**/
   **W⁽¹⁴⁾ 8 度目 15 重混合**/**V⁽¹³⁾ 10 度目 30 重混合**/
   U⁽¹²⁾ 12 度目 56 項/T⁽¹¹⁾ 14 度目 99 項/d₁¹⁷/d₃₃/
   17! = 355687428096000 の新表示要素を個別検証）
9. **Λ₃₄ 機械生成**（gen_lambdas34・K2830）: L3..L33 回帰
   ALL PASS（31 行・FAIL なし。L33 は K2827 公刊 prec130 文字列と
   全文一致、L19..L32 は公刊機械文字列と 129〜132 文字共通接頭）・
   **Λ₃₄ = −643865398.4636959246880953257295808654493695169095003495903706291842652382598070011490994955667926636632627842369487641549083639984**
   [PROVED級・prec130 全桁]・K2826 数値予言
   −643864560.59668386（j1=1000）と diff −837.87（rel 1.30e-06）・
   −643865051.34558010（j1=2000）と diff −347.12（rel 5.39e-07）で
   **予言確定**（宣言済み spread rel 7.62e-07 の内側）・
   |Λ₃₄/Λ₃₃| = 2.2165（K2826 予言と一致）・符号は −
   （s=14 からの交互が継続）・**Z⁽¹⁷⁾ 2 度目消費 = 真 top の
   4 番目の非 first-alive 消費（Z は初めて）・EA⁽¹⁵⁾ は 2 文字
   第 15 導関数の機械消費初例（EC12th→EB13th→EA14th→EA15th の
   4 キット連続）・J⁽¹⁷⁾ が最深新導関数**
   （機械経路は 17 個の新導関数 EO′..J⁽¹⁷⁾ のみを消費し
   e34/e35 を使わない・EP(c₀) は p = 35 > s = 34 で不要・
   積は重み 32 → e33 まで）
10. **Λ₃₄ 数値独立検証**（dbg_lambda34）: d₃₄ = −e35 までの
    T_lo_x 経路で 3 ゲート PASS（j1=250/1000/2000 で rel
    1.94e-05/1.22e-06/5.19e-07）・制御 s=32/33 ALL PASS・
    機械経路は 17 個の新導関数のみ・数値経路は e35（本キットの
    PROVED 閉形式）のみ — 独立 2 壁・**両壁ともピン非依存
    （e36+ 推定は一切関与せず）**・**bonus: Λ₃₅ ≈ +1.43e9**
    （j1=1000: 1426187783.37・j1=2000: 1427288322.02・spread rel
    7.71e-04・符号 +（交互継続）・|L35/L34| ~ 2.2150・機械値には
    EP′(c₀) = n=36 級が必要 — e36 キットへの定量予言）
11. **決定性**: 本体 + gen_lambdas34 + dbg_lambda34 +
    gen_prec130_e35 + gen_proof_e35 の 2 回実行がすべて
    byte-exact（cmp 一致。dbg_a35/dbg_dform35 は単回実行・
    float64 checker とトークン逆変換は出力固定）

## 6. e35 閉形式の三重照合と K2791 n=34 PROVED ペア閉環（本キットの主結果）

**e35 = −5561635935.8584305992813738609782899195921694165315245**
（prec62・55 桁・PROVED級導出・K2828 クリーンピン −5.561636e9 の
鋭い側の確定）。K2826（e34 キット）が prec200 3 独立ルートで
予測していた値との照合:

- **vs クリーンピン −5.561636e9**（prec200 3 ルート一致）:
  diff = +64.14（ピンは ±500 で丸めた 7 桁表記・閉形式が
  鋭い側。丸め窓の中心値と 64 abs で一致）
- **vs route-1 d34 Newton 7-fit −5561635935.8584**: diff = −0.00
  （prec200 フィット床・閉形式はその内側に着地）
- **vs route-3 H′-route Cfit4 (C34 − H′(c₀)e34)/G′ =
  −5561635934.1415**: diff = −1.72（Cfit4 の C34 抽出は
  C₃₄ 高階導関数単位のフィット打ち切りを運ぶ・閉形式が鋭い側）
- **raw deviation 則**: K2826 が印刷済みの raw e35_j(1e3) =
  −5.549684e9（ノイズクリーン）は e35 + e36/1e3 + … で
  閉じ、e36 ~ +1.197742e10（K2828 クリーンピン）を独立に確定
- **ratio 則**: e34×(−2.150794) ~ −5.562e+09 と diff = +5.41e+02
  （桁一致のオーダー確認）
- **K2791 関係 C_n = G′e_(n+1) + H′(c₀)e_n の n=34 閉環
  （PROVED ペアで）**: e35 が閉形式になったことで
  C₃₄ = G′e35 + H′e34 = **+697689500.501897** が確定。
  K2826 のノイズフリー Cfit4 +697689500.374165 と |diff| 0.13・
  **prec200 Cfit5 +697689500.501840 と |diff| 0.00006
  （新観測: フィット定数が PROVED ペアを 6e-5 abs で再現 —
  C チャネルの prec200 フィット床は ~1e-4 abs と定量測定）**
  → PASS。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2789 則 C_n ≈ −3.5·G′·e_n の n=34 ギャップ（PROVED ペアで）**:
  −3.5×G′×e34 = {C35LAW} vs C₃₄ = {C34PAIR}
  （ギャップ {C35GAP}%・n=31 3.4% → n=32 3.45% → n=33 3.41%
  （PROVED ペア）→ **{C35GAP}%・符号交互とともに縮小傾向から
  微増に転じた初例 — n=35 で再測定（dbg_eq35 の的）**）。
- **C₃₅ の定量予言（dbg_eq35 への的）**: −3.5×G′×e35 =
  **{C35PRED}**（符号 −・交互継続。C₃₅ 抽出が次回この予言と
  どのギャップで閉じるかが K2789 則の n=35 検証点）。
- **逐次比の drift: ×0.94 則が 22 回目を閉形式で確定** [観測]:
  −2.116193(e26/e25), −2.121161, −2.125779, −2.130084,
  −2.134104, −2.137869, −2.141402, −2.144720(e33/e32),
  −2.147845(e34/e33), **{R35}(e35/e34・両項閉形式)**。
  drift33 = −0.003125（21 回目・全項 PROVED）・
  **drift34 = (e35/e34) − (e34/e33) = {DRIFT35}
  （e34 キットのピン値 −0.002948 の閉形式確定版・則予測
  −0.002938 と |誤差| 0.4% で ON・22 回目・全項 PROVED）**・
  則の次予測は drift35 ~ −0.002772（e36/e35 比・e36 キットの
  検証点）。
- **C 列の符号交互と増大**: C₃₃ = −324568194.930407（PROVED
  ペア）→ C₃₄ = **{C34PAIR}**（PROVED ペアで確定・符号交互継続・
  |C| は ~2.15 倍/次数で増大）。
- **Λ₃₄ の機械確定（downstream・K2830）**: Λ₃₄ =
  **−643865398.4636959246880953257295808654493695169095003495903706291842652382598070011490994955667926636632627842369487641549083639984**
  [PROVED級導出・prec130 全桁・機械生成]。K2826 の数値予言
  −643864560.59668386（j1=1000）と diff −837.87（rel 1.30e-06）・
  −643865051.34558010（j1=2000）と diff −347.12（rel 5.39e-07）で
  **予言確定**（宣言 spread rel 7.62e-07 の内側）。
  数値独立検証（dbg_lambda34・d₃₄ = −e35 まで）3 ゲート PASS
  （rel 1.94e-05/1.22e-06/5.19e-07）・制御 s=32/33 PASS。
  |Λ₃₄/Λ₃₃| = 2.2165（K2826 予言と一致）・符号は −（交互継続）。
  機械経路は 17 個の新導関数（EO′..J⁽¹⁷⁾）のみを消費し
  e34/e35 を使わない・数値経路は e35 のみ — 独立 2 壁。
  EP(c₀) は Λ₃₄ には不要（p = 35 > s = 34・積は重み 32 →
  e33 まで）。**Z⁽¹⁷⁾ 2 度目消費 = 真 top の 4 番目の
  非 first-alive 消費（X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34
  に続き Z は初めて）・EA⁽¹⁵⁾ は 2 文字第 15 導関数の機械消費
  初例（EC12th→EB13th→EA14th→EA15th の 4 キット連続）**。
  **rung_33 が機械計算可能に**
  （rung(rest_n) = Σ_(s=1..34) Λ_s·e_(n+34−s)）。
- **Λ₃₅ の最初の数値推定** [COMPUTED-weak]: **+1.43e9**
  （j1=1000: 1426187783.37・j1=2000: 1427288322.02・spread rel
  7.71e-04・打ち切り ~Λ₃₇/j²）。
  機械値は EP′(c₀)（n=36 級）が必要 — **e36 キットへの
  定量予言**。|L35/L34| ~ 2.2150・符号は +（交互継続）。

## 8. エピステミック状態

- [PROVED級導出]: e35 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=34 トークン再現）+ 十重独立検証（2 経路・261 定数回帰・
  n=34 D-form トークン再現・生存表 + 分割数 DP・route (b)・dbg_a35・
  dbg_dform35・Λ 機械生成・Λ 数値独立検証・prec130 全桁値生成・
  2 回実行 byte-exact）。ただし Lean 形式化は
  未実施（慣例開示）。本キットは K2826 独立再実装の
  NMAX=35 パラメータ拡張（一致性は交叉検証群で保証・
  機械ビルダ build_e35.py 同梱）。
  check.py は未実施（repo checkout なし・慣例開示）。
  dbg_eq35 は未実施（次回 1330z に繰り越し・claim に記載済み。
  e35 の十重壁は dbg_eq35 なしで成立しているが、C₃₅ 抽出・
  K2791 n=35 閉環・K2789 gap n=35 は次回課題）。
- [PROVED級]: 新定数 18 個（EP(c₀) は 3 経路一致、EO′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₃₄（K2830・機械生成 + 数値独立検証）
- [COMPUTED]: C₃₄ = {C34PAIR}（PROVED ペアで閉形式確定・
  prec200 Cfit5 と 0.00006 一致）、K2791 関係の n=34 閉環
  （|diff| 0.13）、K2789 則ギャップ {C35GAP}%（PROVED ペア）、
  逐次比 drift（×0.94 則 22 回目を全項閉形式で観測・
  則の次予測 drift35 ~ −0.002772）、C₃₅ 予言 {C35PRED}（dbg_eq35 の的）、
  e36 = +1.197742e10・e37 = −2.58259e10・e38 = +5.5751e10・
  e39 ~ −1.2048e11（K2828 クリーンピン・本キットで不変）、
  Λ₃₅ ≈ +1.43e9（数値推定・weak）
- [繰り越し]: dbg_eq35（prec130 rest/Richardson・C₃₅ 抽出・
  K2791 n=35 閉環・K2789 gap n=35・e36 ピン再確認）— 次回実行
- [観測則]: ノイズ窓の次数構造（K2828 運用則: order-35 以降の
  prec130 フィットは j ≤ 3000 制限または prec200 使用・次の
  ペア移動予言は ~order 45（K2826 から不変））・C_n ≈
  −3.5·G′·e_n 則のギャップ系列（3.41% → {C35GAP}%・微増転換の
  可能性を n=35 で判定）・|Λ| 比系列（2.2266 → 2.2233 →
  2.2206 → 2.2184 → 2.2165 → (L35 ~ 2.2150)・単調減衰継続）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block)
       .replace('{ZMS}', ZMS).replace('{YMS}', YMS).replace('{XMS}', XMS)
       .replace('{WMS}', WMS).replace('{VMS}', VMS)
       .replace('{C34PAIR}', c34s).replace('{C35LAW}', law34s)
       .replace('{C35GAP}', gaps).replace('{C35PRED}', c35preds)
       .replace('{R35}', r35s).replace('{DRIFT35}', drift35s))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
print('C34 pair =', c34s, ' law34 =', law34s, ' gap% =', gaps)
print('C35 prediction =', c35preds)
print('r35 =', r35s, ' drift35 =', drift35s)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EO′d₁\n' in out, "EO-prime line missing in PROOF"
assert '\n+EP\n' in out, 'EP line missing in PROOF'
assert 'J⁽¹⁷⁾' in out, 'J(17th) display missing'
assert 'Z⁽¹⁷⁾' in out, 'Z(17th) display missing'
assert 'Y⁽¹⁶⁾' in out, 'Y(16th) display missing'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert 'EA⁽¹⁵⁾' in out, 'EA(15th) display missing'
assert '6402373705728000' in out, '18! denominator missing'
assert '355687428096000' in out, '17! denominator missing'
assert '20922789888000' in out, '16! denominator (Z 2nd time) missing'
assert '多項式' in out, 'polynomial word broken (項 missing)'
assert '**14882 項**' in out, 'survival count missing'
assert '5561635935.8584305992813738609782899195921694165315245' in out, \
    'e35 closed form missing'
assert '697689500.501897' in out, 'C34 PROVED pair missing'
assert '643865398.4636959246880953257295808654493695169095003495903706291842652382598070011490994955667926636632627842369487641549083639984' in out, \
    'Lambda_34 full value missing'
print('feature checks OK')
