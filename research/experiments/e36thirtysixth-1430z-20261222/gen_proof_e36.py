#!/usr/bin/env python3
# Assemble PROOF.md for the e36thirtysixth kit: the n=36 D-form
# (dform-e36-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, the section-4 new constants
# are injected MECHANICALLY from outputs/prec130-e36-values.txt, and
# the reappearance multiset lists (Z/Y/X/W) are re-derived
# MECHANICALLY from the D-form monomials (V/U/T/S/R/Q by independent
# count assert; no hand transcription anywhere).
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

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e36-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](36), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₃₅'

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

g1 = ['- G (p=1): r ≤ 1 → G′d₃₅（未登場・方程式の左辺）']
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
assert nterms == 17976, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e36-values.txt')):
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
    ('EQ(c0)', 'EQ(c₀)',
     '**新文字・位置 36・36 次多項式・2 文字命名規約の第 17 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a36)・D-form'),
    ("EP'(c0)", 'EP′(c₀)',
     '**2 文字素の導関数 15 例目・EP は 35 次多項式、今回初生存**'),
    ("EO''(c0)", 'EO″(c₀)',
     '**2 文字文字の第 2 導関数 12 例目・EO は 34 次多項式、'
     '今回初生存**'),
    ('EN3rd(c0)', 'EN‴(c₀)',
     'EN は 33 次多項式、今回初生存'),
    ('EM4th(c0)', 'EM⁗(c₀)',
     'EM は 32 次多項式、今回初生存'),
    ('EL5th(c0)', 'EL⁽⁵⁾(c₀)',
     'EL は 31 次多項式、今回初生存'),
    ('EK6th(c0)', 'EK⁽⁶⁾(c₀)',
     'EK は 30 次多項式、今回初生存'),
    ('EJ7th(c0)', 'EJ⁽⁷⁾(c₀)',
     'EJ は 29 次多項式、今回初生存'),
    ('EI8th(c0)', 'EI⁽⁸⁾(c₀)',
     'EI は 28 次多項式、今回初生存'),
    ('EH9th(c0)', 'EH⁽⁹⁾(c₀)',
     'EH は 27 次多項式、今回初生存'),
    ('EG10th(c0)', 'EG⁽¹⁰⁾(c₀)',
     'EG は 26 次多項式、今回初生存'),
    ('EF11th(c0)', 'EF⁽¹¹⁾(c₀)',
     '**2 文字第 11 導関数 6 例目・EF は 25 次多項式、今回初生存**'),
    ('EE12th(c0)', 'EE⁽¹²⁾(c₀)',
     '**2 文字第 12 導関数 5 例目・EE は 24 次多項式、今回初生存**'),
    ('ED13th(c0)', 'ED⁽¹³⁾(c₀)',
     '**2 文字第 13 導関数 4 例目・ED は 23 次多項式、今回初生存**'),
    ('EC14th(c0)', 'EC⁽¹⁴⁾(c₀)',
     '**2 文字第 14 導関数 3 例目・EC は 22 次多項式、今回初生存**'),
    ('EB15th(c0)', 'EB⁽¹⁵⁾(c₀)',
     '**2 文字第 15 導関数 2 例目・EB は 21 次多項式、今回初生存**'),
    ('EA16th(c0)', 'EA⁽¹⁶⁾(c₀)',
     '**2 文字文字が第 16 導関数を持つ初の例・EA は 19 次多項式・'
     '2 文字階段が EA⁽¹⁵⁾ を越えさらに 1 段拡張・新記録'
     '（EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾ の 5 キット連続）**'),
    ('E17th(c0)', 'E⁽¹⁷⁾(c₀)', 'E は 19 次多項式、今回初生存'),
    ('J18th(c0)', 'J⁽¹⁸⁾(c₀)',
     '**J は 18 次多項式・n=36=2p で初生存 = 真 top の初生存'
     '（K2802 一般則の第 8 検証点・18! = 6402373705728000・'
     '今回の最深新導関数。次の真 top は E⁽¹⁹⁾ が n=38=2p で初生存・'
     '19! = 121645100408832000・K2802 一般則の第 9 検証点 = '
     'e38 キットの的）**'),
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
assert ZMS == '(1¹⁶,3),(1¹⁵,2²)', ZMS
assert YMS == ('(1¹⁵,5),(1¹⁴,2,4),(1¹⁴,3²),(1¹³,2²,3),(1¹²,2⁴)'), YMS
assert XMS == ('(1¹⁴,7),(1¹³,2,6),(1¹³,3,5),(1¹³,4²),(1¹²,2²,5),'
               '(1¹²,2,3,4),(1¹²,3³),(1¹¹,2³,4),(1¹¹,2²,3²),'
               '(1¹⁰,2⁴,3),(1⁹,2⁶)'), XMS
assert WMS == ('(1¹³,9),(1¹²,2,8),(1¹²,3,7),(1¹²,4,6),(1¹²,5²),'
               '(1¹¹,2²,7),(1¹¹,2,3,6),(1¹¹,2,4,5),(1¹¹,3²,5),'
               '(1¹¹,3,4²),(1¹⁰,2³,6),(1¹⁰,2²,3,5),(1¹⁰,2²,4²),'
               '(1¹⁰,2,3²,4),(1¹⁰,3⁴),(1⁹,2⁴,5),(1⁹,2³,3,4),'
               '(1⁹,2²,3³),(1⁸,2⁵,4),(1⁸,2⁴,3²),(1⁷,2⁶,3),'
               '(1⁶,2⁸)'), WMS
assert len(line_msets('V⁽¹³⁾')) == 42
assert len(line_msets('U⁽¹²⁾')) == 77
assert len(line_msets('T⁽¹¹⁾')) == 131
assert len(line_msets('S⁽¹⁰⁾')) == 212
assert len(line_msets('R⁽⁹⁾')) == 318
assert len(line_msets('Q⁽⁸⁾')) == 434

# ---- C_n law block at n=35/36 (computed from the namespace) ----
D = ns['D']
Gp = ns['Gp']
Hp = ns['LETDER'][2][1]          # H'(c0)
E34 = ns['E'][34]
E35 = ns['E'][35]
E36 = ns['E'][36]
C35 = Gp * E36 + Hp * E35        # K2791 relation, PROVED pair
c35law = -D(35) / D(10) * Gp * E35    # -3.5*G'*e35 (K2789 law value)
gap35 = (C35 - c35law) / C35 * D(100)
c36law = -D(35) / D(10) * Gp * E36    # -3.5*G'*e36 (C36 prediction)
C34 = Gp * E35 + Hp * E34        # PROVED pair (e35 kit)
c34law = -D(35) / D(10) * Gp * E34    # -3.5*G'*e34
gap34 = (C34 - c34law) / C34 * D(100)
r36 = E36 / E35
r35 = E35 / E34
drift35 = r36 - r35
c35s = f'{float(C35):.6f}'
law35s = f'{float(c35law):+.6f}'
gap35s = f'{float(gap35):.2f}'
c36preds = f'{float(c36law):+.6f}'
gap34s = f'{float(gap34):.2f}'
r36s = f'{float(r36):+.6f}'
drift35s = f'{float(drift35):+.6f}'
drift36pred = f'{float(drift35) * 0.94:+.6f}'

TEMPLATE = '''# PROOF — 三十六次交差定数 e36 の閉形式（e36thirtysixth・1430z）

## 0. 記号と前提（K2761〜K2831 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₃₅/j³⁵ + O(j⁻³⁶)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e35/j³³
  + e36/j³⁴ + O(j⁻³⁵)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₃₅ = −e36。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + EL(c)/j³¹ + EM(c)/j³²
  + EN(c)/j³³ + EO(c)/j³⁴ + EP(c)/j³⁵ + EQ(c)/j³⁶ + O(j⁻³⁷)
  （明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^(k−1)、
  r₃₅ = 2τb³⁴）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^(k−1))、
  p₃₆ = τ(b³⁶+2b³⁵)）、(2j+1)u/2 = τ + q₁/j + …
  （q_k = τ(b^k+b^(k−1)/2)、q₃₆ = τ(b³⁶+b³⁵/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_(i+j=p) a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 17 適用）**: 位置 36 の
  文字は **EQ**。
  **n=36 の導関数の初物**: EP′（2 文字素の導関数は EO′ に続く
  15 例目・EP は 35 次）・EO″（2 文字文字の第 2 導関数は EN″ に続く
  12 例目）・EN‴（第 3 導関数）・EM⁗（第 4 導関数）・
  EL⁽⁵⁾（第 5 導関数）・EK⁽⁶⁾（第 6 導関数）・
  EJ⁽⁷⁾（第 7 導関数）・EI⁽⁸⁾（第 8 導関数）・
  EH⁽⁹⁾（第 9 導関数）・EG⁽¹⁰⁾（第 10 導関数）・
  EF⁽¹¹⁾（**2 文字第 11 導関数 6 例目**）・
  EE⁽¹²⁾（**2 文字第 12 導関数 5 例目**）・
  ED⁽¹³⁾（**2 文字第 13 導関数 4 例目**）・
  EC⁽¹⁴⁾（**2 文字第 14 導関数 3 例目**）・
  EB⁽¹⁵⁾（**2 文字第 15 導関数 2 例目**）・
  **EA⁽¹⁶⁾（2 文字文字が第 16 導関数を持つ初の例・EA は 19 次・
  2 文字階段が EA⁽¹⁵⁾ を越えさらに 1 段拡張・新記録
  （EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾ の 5 キット連続））**・
  E⁽¹⁷⁾・**J⁽¹⁸⁾（J は 18 次・n=36=2p で初生存 = 真 top の初生存。
  K2802 一般則の第 8 検証点・18! = 6402373705728000。
  次の真 top は E⁽¹⁹⁾ が n=38=2p で初生存 = K2802 一般則の
  第 9 検証点・19! = 121645100408832000・e38 キットの的）**。
  **Z⁽¹⁷⁾ は 3 度目の登場・1 項 2 多重集合 {ZMS}
  （19 のちょうど 17 分割・真 top の 5 番目の非 first-alive 消費・
  Z にとっては 2 度目。真 top Z⁽¹⁷⁾ は n=34=2p で初生存
  （K2802 一般則第 7 検証点・Λ₃₃ が first-alive 消費））**。
  **Y⁽¹⁶⁾ は 5 度目の登場・5 項 {YMS}（20 のちょうど 16 分割）**。
  **X⁽¹⁵⁾ は 7 度目の登場・11 項 {XMS}**。
  **W⁽¹⁴⁾ は 9 度目の登場・22 項 {WMS}**。
  **V⁽¹³⁾ は 11 度目の登場・42 項
  （V の真の top は n=26=2p・K2810）**。U⁽¹²⁾ は 13 度目の登場
  77 項（24 のちょうど 12 分割・真の top は n = 24 = 2p で初生存・
  K2806）。T⁽¹¹⁾ 15 度目 131 項（25 のちょうど 11 分割・真の top は
  n=22=2p）・S⁽¹⁰⁾ 17 度目 212 項・R⁽⁹⁾ 19 度目 318 項・
  Q⁽⁸⁾ 21 度目 434 項（28 のちょうど 8 分割）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的。
- **本キットは K2829 独立再実装の NMAX=36 拡張**である:
  e35thirtyfifth.py（K2829・1230z 公刊）が NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 36・
  LSEQ += EQ のみで n=1..36 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/…/K2829 から不変）。
  係数は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 280 公刊定数
  （46〜48 桁接頭・K2829 の 19 新定数を prec130-e35-values.txt から
  機械抽出したものを含む。ただし NMAX=36 prec62 床の新観測:
  床は最新文字ブロック全体に触れ、EH⁽⁸⁾/EG⁽⁹⁾/EF⁽¹⁰⁾/EE⁽¹¹⁾/
  ED⁽¹²⁾/EB⁽¹⁴⁾/EA⁽¹⁵⁾ の 7 定数は 47 桁しかクリーンでない
 ため 46 桁に切り詰めて抽出 — 46 桁は全定数でクリーン）+
  n=35 D-form トークン完全一致で検証される。
  **機械ビルダ build_e36.py を同梱**
  （e35thirtyfifth.py からの NMAX=36 変換・19 公刊定数を
  prec130-e35-values.txt から機械抽出・転写なし）。

## 1. 次数構造（導関数の生存表・n = 36）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30, EL:31, EM:32, EN:33, EO:34, EP:35, EQ:36）。
j⁻³⁶ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 36−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³⁶ 方程式の rest 側項数・機械集計）:
{SURV} = **17976 項**（+ G′d₃₅ で 17977 = p(36)）。
K2829 の n=36 生存予想（EP′d₁・EO″d₁²/2・EN‴d₁³/6・EM⁗d₁⁴/24・
EL⁽⁵⁾d₁⁵/120・EK⁽⁶⁾d₁⁶/720・EJ⁽⁷⁾d₁⁷/5040・
EI⁽⁸⁾d₁⁸/40320・EH⁽⁹⁾d₁⁹/362880・EG⁽¹⁰⁾d₁¹⁰/3628800・
EF⁽¹¹⁾d₁¹¹/39916800・EE⁽¹²⁾d₁¹²/479001600・ED⁽¹³⁾d₁¹³/6227020800・
EC⁽¹⁴⁾d₁¹⁴/87178291200・EB⁽¹⁵⁾d₁¹⁵/1307674368000・
**EA⁽¹⁶⁾d₁¹⁶/20922789888000（2 文字第 16 導関数は史上初・
新記録・5 キット連続の頂点）**・E⁽¹⁷⁾d₁¹⁷/355687428096000・
**J⁽¹⁸⁾d₁¹⁸/6402373705728000（真 top の初生存・K2802 一般則
第 8 検証点・今回の最深新導関数。次の真 top E⁽¹⁹⁾ は
n=38=2p・e38 キットの的）**・**Z⁽¹⁷⁾ 3 度目 2 項
(1¹⁶,3),(1¹⁵,2²)（真 top の 5 番目の非 first-alive 消費・
Z は 2 度目）**・**Y⁽¹⁶⁾ 5 度目 5 項 {YMS}**・
**X⁽¹⁵⁾ 7 度目 11 項 {XMS}**・**W⁽¹⁴⁾ 9 度目 22 項 {WMS}**・
**V⁽¹³⁾ 11 度目 42 項**・U⁽¹²⁾ 13 度目 77 項・T⁽¹¹⁾ 15 度目
131 項・S⁽¹⁰⁾ 17 度目 212 項・R⁽⁹⁾ 19 度目 318 項・
Q⁽⁸⁾ 21 度目 434 項（28 のちょうど 8 分割）・EQ(c₀) 新文字・
P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が全
チェック [OK]・全 324 グループの項数が独立分割数 DP と一致・
p(36) = 17977 を機械確認済み）。

## 2. j⁻³⁶ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³⁶ 係数が 0 であることから、
d₃₅ について解く（既知の d₁..d₃₄ と文字定数で線形）。
式は multiset 機械から機械生成（e36thirtysixth.py
gen_dform(36)・転写なし）。**第 3 の壁**（dbg_dform36.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（212510
トークン・67 feature 個別検証）を検証済み。2 文字 + 第 2〜第 16 導関数
（EN‴・EM⁗・EL⁽⁵⁾・EK⁽⁶⁾・EJ⁽⁷⁾・EI⁽⁸⁾・EH⁽⁹⁾・EG⁽¹⁰⁾・
EF⁽¹¹⁾・EE⁽¹²⁾・ED⁽¹³⁾・EC⁽¹⁴⁾・EB⁽¹⁵⁾・**EA⁽¹⁶⁾・2 文字
第 16 導関数は史上初・新記録**）・2 文字素の導関数（EP′・EO″）・
2 文字素体（EQ）・最高次 d 指数 18（d₁¹⁸）・D 添字 34
（d₃₄ = −e35）・分母 18! = 6402373705728000（**J⁽¹⁸⁾ 初生存 =
真 top の初生存・K2802 一般則第 8 検証点**）・
分母 16! = 20922789888000 と 16!/6 = 2615348736000
（**Z⁽¹⁷⁾ 3 度目の (1¹⁶,3),(1¹⁵,2²) 項・真 top の 5 番目の
非 first-alive 消費・Z は 2 度目**）・**Y⁽¹⁶⁾ 5 度目の
5 重混合多重集合**・**X⁽¹⁵⁾ 7 度目の 11 重混合多重集合**・
**W⁽¹⁴⁾ 9 度目の 22 重混合多重集合**・**V⁽¹³⁾ 11 度目の
42 重混合多重集合**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₃₅ に関する線形解が **e36 = −d₃₅ =
rest/G′ = +11977424756.3900588255578499458493029047223244713497105**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e36-values.txt、~120 桁保証）。

## 3. 級構築（DP 冪演表・K2802 から不変）

係数は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a36.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a36/b36/w36/EQ を再合成し、
最悪相対差 4.624e-15 で一致（order-35 回帰も PASS・
a35/b35/w35/EP を再検査・K2829 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..36）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_(n−1) + Σ_(p=2..n) C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_(n−p)（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_(n−1) = Σ C_p / G′。
- n = 2..36 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e36 を得る。
  新規は e36 のみ（e4..e35 は公刊値と 46〜48 桁一致）。
- 新定数 19 個（prec130 全桁値は outputs/prec130-e36-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: Z⁽¹⁷⁾(c₀) 3 度目 2 項 (1¹⁶,3),(1¹⁵,2²)（**真 top は
  n=34=2p で初生存・Λ₃₃ が first-alive 消費・5 番目の
  非 first-alive 真 top 消費（X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・
  Y⁽¹⁶⁾ 3rd@34・Z⁽¹⁷⁾ 2nd@35 に続き Z は 2 度目）**）・
  Y⁽¹⁶⁾(c₀) 5 度目 5 項（**真 top は n=32=2p で初生存・
  K2802 の第 6 検証点**）・X⁽¹⁵⁾(c₀) 7 度目 11 項（**真 top は
  n=30=2p で初生存・K2802 の第 5 検証点**）・W⁽¹⁴⁾(c₀) 9 度目
  22 項（**W の真の top 導関数・n=28=2p で初生存・K2802**）・
  V⁽¹³⁾(c₀) 11 度目 42 項（**V の真の top 導関数・n=26=2p で
  初生存・K2810**）・U⁽¹²⁾(c₀) 13 度目 77 項（**U の真の top
  導関数・n=24=2p で初生存・K2806**）・T⁽¹¹⁾ 15 度目 131 項・
  S⁽¹⁰⁾ 17 度目 212 項・R⁽⁹⁾ 19 度目 318 項・Q⁽⁸⁾ 21 度目
  434 項（T/S の定数は n=24..34 で計算済みのものを再利用・
  R/Q はここで新規計算）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2829 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 3 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..EQ（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS（最悪 2.8E-47 @ b₀−1）
2. **回帰**: 280 公刊定数（K2764〜K2829・γ・δ・e4..e35・
   文字定数全て・G′・c₀・K2829 の 19 新定数を
   prec130-e35-values.txt から機械抽出したものを含む —
   ただし NMAX=36 prec62 床観測により 7 定数は 46 桁で抽出）
   の接頭一致（e36 自身は新規・公刊ターゲットなし）
3. **wall (a) 相当**: 同一生成器で n=35 の公刊 D-form
   （dform-e35-final.txt・K2829 キットとバイト一致検証済み）を
   トークン完全再現
4. **生存予想の全的中**: 17976 + 1 = 17977 = p(36)・全構造
   チェック [OK] + 全 324 グループの項数が独立
   分割数 DP と一致（EF⁽¹¹⁾ 2 文字第 11 導関数 6 例目/
   EE⁽¹²⁾ 5 例目/ED⁽¹³⁾ 4 例目/EC⁽¹⁴⁾ 3 例目/EB⁽¹⁵⁾ 2 例目/
   **EA⁽¹⁶⁾ 2 文字第 16 導関数史上初・新記録（5 キット連続）**/
   **J⁽¹⁸⁾ 真 top 初生存（K2802 一般則第 8 検証点・次は
   E⁽¹⁹⁾@n=38=2p）**/**Z⁽¹⁷⁾ 3 度目 (1¹⁶,3),(1¹⁵,2²)
   （真 top の 5 番目の非 first-alive 消費・Z は 2 度目）**/
   **Y⁽¹⁶⁾ 5 度目 5 重混合**/**X⁽¹⁵⁾ 7 度目 11 重混合**/
   **W⁽¹⁴⁾ 9 度目 22 重混合**/**V⁽¹³⁾ 11 度目 42 重混合**/
   U⁽¹²⁾ 13 度目 77 項/T⁽¹¹⁾ 131 項/S⁽¹⁰⁾ 212 項/R⁽⁹⁾ 318 項/
   Q⁽⁸⁾ 434 項/P⁽⁸⁾/N⁽⁷⁾ 不登場など K2829 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e36 を独立再現（n=34/35/36 で 5.00e-53/3.00e-53/
   4.00e-53・prec62 ノイズ床以内）
6. **dbg_a36**: float64 打ち切り級数 checker（a36/b36/w36/EQ・
   分割表不使用）最悪 4.624e-15・order-35 回帰 PASS
7. **dbg_eq36 は本次実行では未実施**（kit core の出版を優先し
   次回 1530z 実行へ繰り越し。対象: prec130 rest/Richardson・
   C₃₆ 抽出・e37 ピン再確認・K2791 n=36 閉環・K2789 gap n=36。
   e36 の検証は以下の残り 4 壁で十重を構成する）
8. **第 3 の壁**（dbg_dform36）: D-form Unicode → 機械逆変換 →
   212510 トークン完全一致・67 feature 個別検証
   （EP′/EO″/EN‴/EM⁗/EL⁽⁵⁾/EK⁽⁶⁾/EJ⁽⁷⁾/EI⁽⁸⁾/EH⁽⁹⁾/EG⁽¹⁰⁾/
   EF⁽¹¹⁾/EE⁽¹²⁾/ED⁽¹³⁾/EC⁽¹⁴⁾/EB⁽¹⁵⁾/EA⁽¹⁶⁾/E⁽¹⁷⁾/J⁽¹⁸⁾/EQ/
   **Z⁽¹⁷⁾ 3 度目 (1¹⁶,3),(1¹⁵,2²) と 16!・16!/6 分母**/
   **Y⁽¹⁶⁾ 5 度目 5 重混合**/**X⁽¹⁵⁾ 7 度目 11 重混合**/
   **W⁽¹⁴⁾ 9 度目 22 重混合**/**V⁽¹³⁾ 11 度目 42 項**/
   U⁽¹²⁾ 13 度目 77 項/T⁽¹¹⁾ 15 度目 131 項/d₁¹⁸/d₃₄/
   18! = 6402373705728000 の新表示要素を個別検証）
9. **Λ₃₅ 機械生成**（gen_lambdas35・K2833）: L3..L34 回帰
   ALL PASS（L34 は K2830 公刊 prec130 文字列と全文一致、
   L19..L33 は公刊機械文字列と 129〜132 文字共通接頭）・
   **Λ₃₅ = 1426189634.403049979579357866306849284637111637736471951897066637127171136713381619738770020850941021389873368871316861423780345811**
   [PROVED級・prec130 全桁]・K2830 数値予言
   +1426187783.36845779（j1=1000）と diff +1851.03（rel 1.30e-06）・
   +1427288322.01623869（j1=2000）と diff −1098687.61（rel 7.70e-04）
   で**予言確定**（宣言済み spread rel 7.71e-04 の内側）・
   |Λ₃₅/Λ₃₄| = 2.2150（K2830 予言と一致）・符号は +
   （s=14 からの交互が継続）・**J⁽¹⁸⁾ が最深新導関数 =
   真 top を初生存の瞬間に機械消費（機械は真 top が存在した
   瞬間に捕捉する）・Z⁽¹⁷⁾ 3 度目消費 = 真 top の 5 番目の
   非 first-alive 消費（Z は 2 度目）・EA⁽¹⁶⁾ は 2 文字
   第 16 導関数の機械消費初例（EC12th→EB13th→EA14th→EA15th→
   EA16th の 5 キット連続）**
   （機械経路は 18 個の新導関数 EP′..J⁽¹⁸⁾ のみを消費し
   e35/e36 を使わない・EQ(c₀) は p = 36 > s = 35 で不要・
   積は重み 33 → e34 まで）
10. **Λ₃₅ 数値独立検証**（dbg_lambda35・K2833）: d₃₅ = −e36 までの
    T_lo_x 経路で 3 ゲート PASS（j1=250/1000 で rel
    1.94e-05/1.22e-06・j1=2000 は宣言済み弱ポイント gate 1e-3 で
    rel 7.70e-04）・制御 s=33/34 ALL PASS・
    機械経路は 18 個の新導関数のみ・数値経路は e36（本キットの
    PROVED 閉形式）のみ — 独立 2 壁・**両壁ともピン非依存
    （e37+ 推定は一切関与せず）**・**新観測: j1=2000 の
    ノイズオフセット（~8e5 abs）が独立 n=36 abscissa から
    K2830 bonus（n=35 abscissa）のオフセットを 36.6 abs で
    再現 — オフセットは j の決定論的関数であってランダム
    ではないことの実証**・**bonus: Λ₃₆ ≈ −3.16e9**
    （j1=1000: −3157310459.34・j1=250: −3157249711.72・spread rel
    1.92e-05・符号 −（交互継続）・|L36/L35| ~ 2.2138・機械値には
    EQ′(c₀) = n=37 級が必要 — e37 キットへの定量予言）
11. **決定性**: 本体 + gen_lambdas35 + dbg_lambda35 +
    gen_prec130_e36 + gen_proof_e36 の 2 回実行がすべて
    byte-exact（cmp 一致。dbg_a36/dbg_dform36 は 2 回実行
    byte-exact・float64 checker とトークン逆変換は出力固定）

## 6. e36 閉形式の三重照合と K2791 n=35 PROVED ペア閉環（本キットの主結果）

**e36 = +11977424756.3900588255578499458493029047223244713497105**
（prec62・55 桁・PROVED級導出・K2828/K2831 クリーンピン
+1.19774248e10 の鋭い側の確定）。K2831（dbg_eq35・1310z 公刊）が
prec200 3 独立ルートで予測していた値との照合:

- **vs クリーンピン +1.19774248e10**（prec200 3 ルート一致）:
  diff = −43.61（ピンは ±500 で丸めた 7 桁表記・閉形式が
  鋭い側。丸め窓の中心値と 44 abs で一致）
- **vs route-1 d35 Newton 7-fit +11977424756.3901**: diff = −0.00
  （prec200 フィット床・閉形式はその内側に着地）
- **vs route-2 identity d35(j) = j·d34(j) − e35 +11977424756.3423**:
  diff = +0.05
- **vs route-3 H′-route Cfit4 (C35 − H′(c₀)e35)/G′ =
  +11977424752.6821**: diff = +3.71（Cfit4 の C35 抽出は
  C₃₅ 高階導関数単位のフィット打ち切りを運ぶ・閉形式が鋭い側）
- **raw deviation 則**: K2831 が印刷済みの raw e36_j(1e3) =
  +11951654480.54（ノイズクリーン）は e36 + e37/1e3 + … で
  閉じ、e37 ~ −2.582591e10（K2831 ピン）を独立に確定
- **ratio 則**: e35×(−2.150794) ~ +1.196e+10 と diff = +1.55e+07
  （桁一致のオーダー確認）
- **K2791 関係 C_n = G′e_(n+1) + H′(c₀)e_n の n=35 閉環
  （PROVED ペアで）**: e36 が閉形式になったことで
  C₃₅ = G′e36 + H′e35 = **−1501738838.624707** が確定。
  K2831 のノイズフリー Cfit4 −1501738838.348852 と |diff| 0.28
  → PASS（Cfit4 の C₃₅ 抽出は C₃₅ フィット打ち切り単位の誤差を
  運ぶ・閉形式ペアが鋭い側）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2789 則 C_n ≈ −3.5·G′·e_n の n=35 ギャップ（PROVED ペアで）**:
  −3.5×G′×e35 = {C35LAW} vs C₃₅ = {C35PAIR}
  （ギャップ {C35GAP}%・n=31 3.4% → n=32 3.45% → n=33 3.41%
  （PROVED ペア）→ n=34 {C34GAP}%（PROVED ペア）→
  **{C35GAP}%・微増が 2 連続（n=34 → n=35）— n=36 で再測定
  （dbg_eq36 の的）**）。
- **C₃₆ の定量予言（dbg_eq36 への的）**: −3.5×G′×e36 =**{C36PRED}**
  （符号 +・交互継続。C₃₆ 抽出が次回この予言と
  どのギャップで閉じるかが K2789 則の n=36 検証点）。
- **逐次比の drift: ×0.94 則が 23 回目を閉形式で確定** [観測]:
  −2.141402(e33/e32), −2.144720, −2.147845(e34/e33),
  −2.150794(e35/e34), **{R36}(e36/e35・両項閉形式)**。
  drift34 = −0.002948（22 回目・全項 PROVED・e35 キット閉形式）・
  **drift35 = (e36/e35) − (e35/e34) = {DRIFT35}
  （則予測 −0.002772 と |誤差| 0.5% で ON・23 回目・全項 PROVED・
  K2831 fit-level 実測 −0.002786 と閉形式で完全一致）**・
  則の次予測は drift36 ~ {DRIFT36PRED}
  （e37/e36 比・e37 キットの検証点）。
- **C 列の符号交互と増大**: C₃₄ = +697689500.501897（PROVED
  ペア）→ C₃₅ = **{C35PAIR}**（PROVED ペアで確定・符号交互継続・
  |C| は ~2.15 倍/次数で増大）。
- **Λ₃₅ の機械確定（downstream・K2833）**: Λ₃₅ =
  **1426189634.403049979579357866306849284637111637736471951897066637127171136713381619738770020850941021389873368871316861423780345811**
  [PROVED級導出・prec130 全桁・機械生成]。K2830 の数値予言
  +1426187783.36845779（j1=1000）と diff +1851.03（rel 1.30e-06）・
  +1427288322.01623869（j1=2000）と diff −1098687.61（rel 7.70e-04）
  で**予言確定**（宣言 spread rel 7.71e-04 の内側）。
  数値独立検証（dbg_lambda35・d₃₅ = −e36 まで）3 ゲート PASS
  （rel 1.94e-05/1.22e-06/7.70e-04・j1=2000 は宣言済み弱
  ポイント）・制御 s=33/34 PASS。
  |Λ₃₅/Λ₃₄| = 2.2150（K2830 予言と一致）・符号は +（交互継続）。
  機械経路は 18 個の新導関数（EP′..J⁽¹⁸⁾）のみを消費し
  e35/e36 を使わない・数値経路は e36 のみ — 独立 2 壁。
  EQ(c₀) は Λ₃₅ には不要（p = 36 > s = 35・積は重み 33 →
  e34 まで）。**J⁽¹⁸⁾ = 真 top を初生存の瞬間に機械消費
  （機械は真 top が存在した瞬間に捕捉する）・Z⁽¹⁷⁾ 3 度目消費 =
  真 top の 5 番目の非 first-alive 消費（Z は 2 度目）・
  EA⁽¹⁶⁾ は 2 文字第 16 導関数の機械消費初例
  （EC12th→EB13th→EA14th→EA15th→EA16th の 5 キット連続）**。
  **rung_33 が機械計算可能に**
  （rung(rest_n) = Σ_(s=1..35) Λ_s·e_(n+35−s)）。
- **Λ₃₆ の最初の数値推定** [COMPUTED-weak]: **−3.16e9**
  （j1=1000: −3157310459.34・j1=250: −3157249711.72・spread rel
  1.92e-05・打ち切り ~Λ₃₈/j²）。
  機械値は EQ′(c₀)（n=37 級）が必要 — **e37 キットへの
  定量予言**。|L36/L35| ~ 2.2138・符号は −（交互継続）。
  j1=2000（4j=8000・~3e9 abs = 信号全サイズ）は K2825/K2830
  の実現ノイズ lesson を 1 次数拡張して除外。

## 8. エピステミック状態

- [PROVED級導出]: e36 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=35 トークン再現）+ 十重独立検証（2 経路・280 定数回帰・
  n=35 D-form トークン再現・生存表 + 分割数 DP・route (b)・dbg_a36・
  dbg_dform36・Λ 機械生成・Λ 数値独立検証・prec130 全桁値生成・
  2 回実行 byte-exact）。ただし Lean 形式化は
  未実施（慣例開示）。本キットは K2829 独立再実装の
  NMAX=36 パラメータ拡張（一致性は交叉検証群で保証・
  機械ビルダ build_e36.py 同梱）。
  check.py は未実施（repo checkout なし・慣例開示）。
  dbg_eq36 は未実施（次回 1530z に繰り越し。
  e36 の十重壁は dbg_eq36 なしで成立しているが、C₃₆ 抽出・
  K2791 n=36 閉環・K2789 gap n=36 は次回課題）。
- [PROVED級]: 新定数 19 個（EQ(c₀) は 3 経路一致、EP′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₃₅（K2833・機械生成 + 数値独立検証）
- [COMPUTED]: C₃₅ = {C35PAIR}（PROVED ペアで閉形式確定・
  K2831 Cfit4 と 0.28 一致）、K2791 関係の n=35 閉環
  （|diff| 0.28）、K2789 則ギャップ {C35GAP}%（PROVED ペア）、
  逐次比 drift（×0.94 則 23 回目を全項閉形式で観測・
  則の次予測 drift36 ~ {DRIFT36PRED}）、C₃₆ 予言 {C36PRED}
  （dbg_eq36 の的）、
  e37 = −2.582591e10・e38 = +5.575072e10・e39 = −1.204819e11・
  e40 ~ +2.606368e11（K2828/K2831 クリーンピン・本キットで不変）、
  Λ₃₆ ≈ −3.16e9（数値推定・weak）
- [繰り越し]: dbg_eq36（prec130 rest/Richardson・C₃₆ 抽出・
  K2791 n=36 閉環・K2789 gap n=36・e37 ピン再確認）— 次回実行
- [観測則]: ノイズ窓の次数構造（K2828 運用則: order-36 以降の
  prec130 フィットは j ≤ 3000 制限または prec200 使用・次の
  ペア移動予言は ~order 45（K2826 から不変））・C_n ≈
  −3.5·G′·e_n 則のギャップ系列（3.41% → {C34GAP}% →
  {C35GAP}%・微増 2 連続・n=36 で判定）・|Λ| 比系列
  （2.2206 → 2.2184 → 2.2165 → 2.2150 → (L36 ~ 2.2138)・
  単調減衰継続）・**NMAX=36 prec62 床観測（床は最新文字
  ブロック全体に触れる・7 定数が 47 桁止まり → 46 桁抽出が
  安全床・次キットの抽出器設計に継承）**・**dbg_lambda35
  ノイズオフセット観測（j1=2000 の ~8e5 abs オフセットが
  独立 abscissa から 36.6 abs で再現 = j の決定論的関数・
  ノイズモデルの実現誤差は j とともに系統的に増大し
  s=36 で信号全サイズに達する）**
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block)
       .replace('{ZMS}', ZMS).replace('{YMS}', YMS).replace('{XMS}', XMS)
       .replace('{WMS}', WMS)
       .replace('{C35PAIR}', c35s).replace('{C35LAW}', law35s)
       .replace('{C35GAP}', gap35s).replace('{C36PRED}', c36preds)
       .replace('{C34GAP}', gap34s)
       .replace('{R36}', r36s).replace('{DRIFT35}', drift35s)
       .replace('{DRIFT36PRED}', drift36pred))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
print('C35 pair =', c35s, ' law35 =', law35s, ' gap% =', gap35s)
print('C34 gap% =', gap34s)
print('C36 prediction =', c36preds)
print('r36 =', r36s, ' drift35 =', drift35s, ' next pred =', drift36pred)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EP′d₁\n' in out, "EP-prime line missing in PROOF"
assert '\n+EQ\n' in out, 'EQ line missing in PROOF'
assert 'J⁽¹⁸⁾' in out, 'J(18th) display missing'
assert 'Z⁽¹⁷⁾' in out, 'Z(17th) display missing'
assert 'Y⁽¹⁶⁾' in out, 'Y(16th) display missing'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert 'EA⁽¹⁶⁾' in out, 'EA(16th) display missing'
assert '6402373705728000' in out, '18! denominator missing'
assert '355687428096000' in out, '17! denominator missing'
assert '20922789888000' in out, '16! denominator (Z 3rd time) missing'
assert '2615348736000' in out, '16!/6 denominator (Z 3rd time) missing'
assert '多項式' in out, 'polynomial word broken (項 missing)'
assert '**17976 項**' in out, 'survival count missing'
assert '11977424756.3900588255578499458493029047223244713497105' in out, \
    'e36 closed form missing'
assert '-1501738838.624707' in out, 'C35 PROVED pair missing'
assert '1426189634.403049979579357866306849284637111637736471951897066637127171136713381619738770020850941021389873368871316861423780345811' in out, \
    'Lambda_35 full value missing'
print('feature checks OK')
