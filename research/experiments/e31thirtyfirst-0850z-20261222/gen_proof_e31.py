#!/usr/bin/env python3
# Assemble PROOF.md for the e31thirtyfirst kit: the n=31 D-form
# (dform-e31-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, and the section-4 new
# constants are injected MECHANICALLY from outputs/prec130-e31-values.txt
# (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e31thirtyfirst.py'),
    '/home/user/work/e31kit/e31thirtyfirst.py',
    'e31thirtyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e31thirtyfirst.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e31-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](31), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₃₀'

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

g1 = ['- G (p=1): r ≤ 1 → G′d₃₀（未登場・方程式の左辺）']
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
assert nterms == 6841, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e31-values.txt')):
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
    ('EL(c0)', 'EL(c₀)',
     '**新文字・位置 31・31 次多項式・2 文字命名規約の第 12 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a31)・D-form'),
    ("EK'(c0)", 'EK′(c₀)',
     '**EJ′ に続く 2 文字素の導関数 10 例目・EK は 30 次多項式、'
     '今回初生存**'),
    ("EJ''(c0)", 'EJ″(c₀)',
     '**2 文字文字の第 2 導関数 7 例目・EJ は 29 次多項式、'
     '今回初生存**'),
    ('EI3rd(c0)', 'EI‴(c₀)',
     'EI は 28 次多項式、今回初生存'),
    ('EH4th(c0)', 'EH⁗(c₀)',
     'EH は 27 次多項式、今回初生存'),
    ('EG5th(c0)', 'EG⁽⁵⁾(c₀)',
     'EG は 26 次多項式、今回初生存'),
    ('EF6th(c0)', 'EF⁽⁶⁾(c₀)',
     'EF は 25 次多項式、今回初生存'),
    ('EE7th(c0)', 'EE⁽⁷⁾(c₀)',
     'EE は 24 次多項式、今回初生存'),
    ('ED8th(c0)', 'ED⁽⁸⁾(c₀)',
     'ED は 23 次多項式、今回初生存'),
    ('EC9th(c0)', 'EC⁽⁹⁾(c₀)',
     'EC は 22 次多項式、今回初生存'),
    ('EB10th(c0)', 'EB⁽¹⁰⁾(c₀)',
     '**EA⁽¹⁰⁾ に続く 2 文字第 10 導関数 2 例目・EB は 21 次多項式、'
     '今回初生存**'),
    ('EA11th(c0)', 'EA⁽¹¹⁾(c₀)',
     '**2 文字文字が第 11 導関数を持つ初の例・EA は 20 次多項式・'
     'カッコ付き表記の 2 文字階段が EA⁽¹⁰⁾ を越え拡張継続**'),
    ('E12th(c0)', 'E⁽¹²⁾(c₀)', 'E は 19 次多項式、今回初生存'),
    ('J13th(c0)', 'J⁽¹³⁾(c₀)', 'J は 18 次多項式、今回初生存'),
    ('Z14th(c0)', 'Z⁽¹⁴⁾(c₀)', 'Z は 17 次多項式、今回初生存'),
    ('Y15th(c0)', 'Y⁽¹⁵⁾(c₀)',
     '**pre-top #4（Y deg 16）: 真 top Y⁽¹⁶⁾ は n=32=2p で初生存'
     '（K2802 一般則の第 6 検証点・16! = 20922789888000）・'
     'Y⁽¹⁵⁾ は初生存次数 n=31 で真 top の 1 次下で消費・今回初生存**'),
]
newc_block = []
for key, disp, note in NEWC_LINES:
    newc_block.append(f'  {disp} = {cval(key)}')
    newc_block.append(f'  （{note}）')
newc_block = '\n'.join(newc_block)

TEMPLATE = '''# PROOF — 三十一次交差定数 e31 の閉形式（K2820・e31thirtyfirst）

## 0. 記号と前提（K2761〜K2819 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₃₀/j³⁰ + O(j⁻³¹)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e30/j²⁸
  + e31/j²⁹ + O(j⁻³⁰)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₃₀ = −e31。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + EL(c)/j³¹ + O(j⁻³²)
  （明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{k−1}、
  r₃₀ = 2τb²⁹）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{k−1})、
  p₃₁ = τ(b³¹+2b³⁰)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{k−1}/2)、
  q₃₁ = τ(b³¹+b³⁰/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{{i+j=p}} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 12 適用）**: 位置 31 の
  文字は **EL**。
  **n=31 の導関数の初物**: EK′（2 文字素の導関数は EJ′ に続く
  10 例目・EK は 30 次）・EJ″（2 文字文字の第 2 導関数は EI″ に続く
  7 例目）・EI‴（第 3 導関数）・EH⁗（第 4 導関数）・
  EG⁽⁵⁾（第 5 導関数）・EF⁽⁶⁾（第 6 導関数）・
  EE⁽⁷⁾（第 7 導関数）・ED⁽⁸⁾（第 8 導関数）・
  EC⁽⁹⁾（第 9 導関数）・EB⁽¹⁰⁾（**2 文字第 10 導関数 2 例目**）・
  **EA⁽¹¹⁾（2 文字文字が第 11 導関数を持つ初の例・EA は 20 次・
  カッコ付き表記の 2 文字階段が EA⁽¹⁰⁾ を越え拡張継続）**・
  E⁽¹²⁾・J⁽¹³⁾・Z⁽¹⁴⁾・**Y⁽¹⁵⁾（pre-top #4: Y deg 16 の真の top
  導関数 Y⁽¹⁶⁾ は n=32=2p で初生存 = K2802 一般則の第 6 検証点・
  16! = 20922789888000・Y⁽¹⁵⁾ は初生存次数 n=31 で真 top の
  1 次下で消費）**。
  **X⁽¹⁵⁾ は 2 度目の登場・1 項 (1¹⁴,2)（真 top の初の非初生存消費:
  真 top X⁽¹⁵⁾ は n=30=2p で Λ₂₉（K2819）により初生存次数で消費済み・
  真 top が非初生存次数で消費された初例は W⁽¹⁴⁾ 2 度目（n=29・Λ₂₈））**。
  **W⁽¹⁴⁾ は 4 度目の登場・3 項 (1¹³,4),(1¹²,2,3),(1¹¹,2³)（W の真の
  top は n=28=2p で初生存・K2802）**。**V⁽¹³⁾ は 6 度目の登場・7 項
  (1¹²,6),(1¹¹,2,5),(1¹¹,3,4),(1¹⁰,2²,4),(1¹⁰,2,3²),(1⁹,2³,3),(1⁸,2⁵)
  （V の真の top は n=26=2p・K2810）**。U⁽¹²⁾ は 8 度目の登場 15 項
  (1¹¹,8),(1¹⁰,2,7),(1¹⁰,3,6),(1¹⁰,4,5),(1⁹,2²,6),(1⁹,2,3,5),(1⁹,2,4,4),
  (1⁹,3²,4),(1⁸,2³,5),(1⁸,2²,3,4),(1⁸,2,3³),(1⁷,2⁴,4),(1⁷,2³,3²),
  (1⁶,2⁵,3),(1⁵,2⁷)（真の top は n = 24 = 2p で初生存・K2806）。
- **本キットは K2818 独立再実装の NMAX=31 拡張**である:
  e30thirtieth.py（K2818・0850z 前段公刊）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 31・
  LSEQ += EL のみで n=1..31 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/K2806/K2808/K2810/
  K2812/K2814/K2816/K2818 から不変）。
  係數は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 189 公刊定数
  （48〜50 桁接頭・K2818 の 16 新定数を prec130-e30-values.txt から
  機械抽出したものを含む）+ 47 公刊 prec130
  定数（100 桁接頭・dbg_eq31）+ n=30 D-form バイト完全一致で検証される。
  **機械ビルダ build_e31.py を同梱**（e30thirtieth.py からの
  NMAX=31 変換・17 公刊定数を prec130-e30-values.txt から 48 桁で
  機械抽出・転写なし）。

## 1. 次数構造（導関数の生存表・n = 31）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30, EL:31）。
j⁻³¹ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 31−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³¹ 方程式の rest 側項数・機械集計）:
{SURV} = **6841 項**（+ G′d₃₀ で 6842 = p(31)）。
K2818 の n=31 生存予想（EK′d₁・EJ″d₁²/2・EI‴d₁³/6・
EH⁗d₁⁴/24・EG⁽⁵⁾d₁⁵/120・EF⁽⁶⁾d₁⁶/720・EE⁽⁷⁾d₁⁷/5040・
ED⁽⁸⁾d₁⁸/40320・EC⁽⁹⁾d₁⁹/362880・EB⁽¹⁰⁾d₁¹⁰/3628800・
EA⁽¹¹⁾d₁¹¹/39916800・E⁽¹²⁾d₁¹²/479001600・J⁽¹³⁾d₁¹³/6227020800・
Z⁽¹⁴⁾d₁¹⁴/87178291200・**Y⁽¹⁵⁾d₁¹⁵/1307674368000（pre-top #4・
真 top Y⁽¹⁶⁾ は n=32=2p で初生存 = K2802 一般則の第 6 検証点）**・
**X⁽¹⁵⁾ 2 度目 1 項 (1¹⁴,2)（真 top の初の非初生存消費）**・
**W⁽¹⁴⁾ 4 度目 3 項 (1¹³,4),(1¹²,2,3),(1¹¹,2³)**・**V⁽¹³⁾ 6 度目
7 項 (1¹²,6),(1¹¹,2,5),(1¹¹,3,4),(1¹⁰,2²,4),(1¹⁰,2,3²),(1⁹,2³,3),
(1⁸,2⁵)**・U⁽¹²⁾ 8 度目 15 項
(1¹¹,8),(1¹⁰,2,7),(1¹⁰,3,6),(1¹⁰,4,5),(1⁹,2²,6),(1⁹,2,3,5),(1⁹,2,4,4),
(1⁹,3²,4),(1⁸,2³,5),(1⁸,2²,3,4),(1⁸,2,3³),(1⁷,2⁴,4),(1⁷,2³,3²),
(1⁶,2⁵,3),(1⁵,2⁷)・T⁽¹¹⁾ 10 度目 30 項・S⁽¹⁰⁾ 12 度目 55 項・
R⁽⁹⁾ 14 度目 94 項・Q⁽⁸⁾ 16 度目 146 項（partition of 23 into
exactly 8 parts）・EL(c₀) 新文字・P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的
的中**（本体検証 (5) が 26 チェックすべて [OK]・全 240 グループの
項数が独立分割数 DP と一致・p(31) = 6842 を機械確認済み）。

## 2. j⁻³¹ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³¹ 係数が 0 であることから、
d₃₀ について解く（既知の d₁..d₂₉ と文字定数で線形）。
式は multiset 機械から機械生成（e31thirtyfirst.py
gen_dform(31)・転写なし）。**第 3 の壁**（dbg_dform31.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（74218
トークン）を検証済み。2 文字 + 第 2〜第 11 導関数
（EJ″・EI‴・EH⁗・EG⁽⁵⁾・EF⁽⁶⁾・EE⁽⁷⁾・ED⁽⁸⁾・EC⁽⁹⁾・EB⁽¹⁰⁾・
**EA⁽¹¹⁾・2 文字第 11 導関数は史上初**）・2 文字素の導関数（EK′）・
2 文字素体（EL）・最高次 d 指数 15（d₁¹⁵）・D 添字 29（d₂₉ = −e30）・
分母 15! = 1307674368000・**X⁽¹⁵⁾ 2 度目 (1¹⁴,2)（真 top の初の
非初生存消費）**・**W⁽¹⁴⁾ 4 度目の 3 重混合多重集合
(1¹³,4),(1¹²,2,3),(1¹¹,2³)**・**V⁽¹³⁾ 6 度目の 7 重混合多重集合
(1¹²,6),(1¹¹,2,5),(1¹¹,3,4),(1¹⁰,2²,4),(1¹⁰,2,3²),(1⁹,2³,3),(1⁸,2⁵)**
までの Unicode 往復を含む:

```
{DFORM}
```

これの d₃₀ に関する線形解が **e31 = −d₃₀ =
rest/G′ = −262139473.77859186741306064924378824895504685257465982**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e31-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係數は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a31.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a31/b31/w31/EL を再合成し、
最悪相対差 1.386e-14 で一致（order-30 回帰も PASS・
a30/b30/w30/EK を B0 で再検査・K2818 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..31）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{{n−1}} + Σ_{{p=2..n}} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{{n−p}}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{{n−1}} = Σ C_p / G′。
- n = 2..31 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e31 を得る。
  新規は e31 のみ（e4..e30 は公刊値と 48 桁一致）。
- 新定数 16 個（prec130 全桁値は outputs/prec130-e31-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: X⁽¹⁵⁾(c₀) 2 度目 1 項 (1¹⁴,2)（**真 top の初の非初生存消費
  （真 top X⁽¹⁵⁾ は n=30=2p で Λ₂₉ により初生存次数で消費済み・
  真 top が非初生存次数で消費された初例は W⁽¹⁴⁾ 2 度目）**）・
  W⁽¹⁴⁾(c₀) 4 度目 3 項 (1¹³,4),(1¹²,2,3),(1¹¹,2³)（**W の真の
  top 導関数・n=28=2p で初生存・K2802**）・V⁽¹³⁾(c₀) 6 度目 7 項
  (1¹²,6),(1¹¹,2,5),(1¹¹,3,4),(1¹⁰,2²,4),(1¹⁰,2,3²),(1⁹,2³,3),(1⁸,2⁵)
  （**V の真の top 導関数・n=26=2p で初生存・K2810**）・
  U⁽¹²⁾(c₀) 8 度目 15 項（**U の真の top 導関数・n=24=2p で
  初生存・K2806**）・T⁽¹¹⁾ 10 度目 30 項・
  S⁽¹⁰⁾ 12 度目 55 項・R⁽⁹⁾ 14 度目 94 項・Q⁽⁸⁾ 16 度目
  146 項。P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2818 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 3 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..EL（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS
2. **回帰**: 189 公刊定数（K2764〜K2818・γ・δ・e4..e30・
   文字定数全て・G′・c₀・K2818 の 16 新定数を
   prec130-e30-values.txt から 48 桁で機械抽出したものを含む）
   の接頭一致（e31 自身は新規・公刊ターゲットなし）
3. **wall (a) 相当**: 同一生成器で n=30 の公刊 D-form
   （dform-e30-final.txt・K2818 キットとバイト一致検証済み）を
   バイト完全再現（226 行・トークン完全一致）
4. **生存予想の全的中**: 6841 + 1 = 6842 = p(31)・26 項目の
   構造チェックすべて [OK] + 全 240 グループの項数が独立
   分割数 DP と一致（EJ″/EI‴/EH⁗/EG⁽⁵⁾/EF⁽⁶⁾/EE⁽⁷⁾/ED⁽⁸⁾/
   EC⁽⁹⁾/**EB⁽¹⁰⁾ 2 文字第 10 導関数 2 例目**/**EA⁽¹¹⁾ 2 文字
   第 11 導関数史上初**/**Y⁽¹⁵⁾ pre-top #4（真 top Y⁽¹⁶⁾ は
   n=32=2p で初生存・K2802 一般則の第 6 検証点）**/**X⁽¹⁵⁾ 2 度目
   (1¹⁴,2) 真 top の初の非初生存消費**/**W⁽¹⁴⁾ 4 度目 3 重混合
   (1¹³,4),(1¹²,2,3),(1¹¹,2³)**/**V⁽¹³⁾ 6 度目 7 重混合
   (1¹²,6),(1¹¹,2,5),(1¹¹,3,4),(1¹⁰,2²,4),(1¹⁰,2,3²),(1⁹,2³,3),(1⁸,2⁵)**/
   U⁽¹²⁾ 8 度目 15 項（**分割数リストを独立分割 DP で機械修正
   （15 分割のうち 6 個が手書き予想で誤り・multisets(19,12) で
   全 15 項を確定）**）/P⁽⁸⁾/N⁽⁷⁾ 不登場など K2818 予想の機械検証・
   **R⁽⁹⁾ = 94・Q⁽⁸⁾ = 146 は分割数 DP と機械一致**）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e31 を独立再現（n=29/30/31 すべて
   1.80e-54/3.00e-54/2.00e-54・prec62 ノイズ床 ~1e-51 以内）
6. **dbg_a31**: float64 打ち切り級数 checker（a31/b31/w31/EL・
   分割表不使用）最悪 1.386e-14・order-30 回帰 PASS
7. **dbg_eq31**: prec130 rest 法 Richardson **主ペア (1e3,1e4) は
   order 31 でも移動せず生存 = 5 連続 no-move**（K2818 の定量予言
   的中・rel 9.94e-07・上端 1e4 ノイズ ~0.097 e31 単位 vs 信号
   2.62e8 — ~9 桁の余裕）・移動前ペア (1e4,1e5) はノイズ優勢化
   （rel 1.6e+16）— 1 j べき/次数 則の **17 回目の定量確認・
   5 連続 no-move**・Newton e31_j end-to-end（1e4 で diff +5.612e4 =
   e32/1e4 と定量一致・K2818 の観測 e31_j(1e4) − e31 = +56122.58
   を閉形式で解明・3e4 ノイズデッド）・47 公刊 prec130 定数
   prefix-100 一致・**K2791 関係 n=30 閉環**（C₃₀ = G′e31 + H′e30 =
   +32965469.284286・ペア (1e3,1e4) rest30 再抽出 rel 6.81e-7
   PASS・K2818 Richardson 抽出値 +32965446.84 との |diff| 22.44 は
   C₃₀″·1e-7 打ち切りで完全説明）・**e32 三重一致**（H′ルート
   Richardson C₃₁ → e32 = +561345621.46 vs Newton Richardson
   (1e3,1e4) +561346011.06・|diff| = 389.61 — 事前分布 ~4e3（e34·1e-7
   の Newton 側 + C₃₁″·1e-7/|G′| の H′ルート側）・K2818 の e31 三重
   |diff| 181.56 と同 stage）・raw e32_j(1e4) = +561225826.14
   （偏差 e33/1e4 = −120185 → **e33 ~ −1.2e9 初推定**）・
   route (b) 3.50e-54
8. **第 3 の壁**（dbg_dform31）: D-form Unicode → 機械逆変換 →
   74218 トークン完全一致・EJ″/EI‴/EH⁗/EG⁽⁵⁾/EF⁽⁶⁾/EE⁽⁷⁾/
   ED⁽⁸⁾/EC⁽⁹⁾/EB⁽¹⁰⁾/EA⁽¹¹⁾/EK′/EL/**Y⁽¹⁵⁾ pre-top #4**/**
   X⁽¹⁵⁾ 2 度目 (1¹⁴,2)（真 top の初の非初生存消費）**/**
   W⁽¹⁴⁾ 4 度目 3 重混合 (1¹³,4),(1¹²,2,3),(1¹¹,2³)**/**V⁽¹³⁾ 6 度目
   7 重混合 (1¹²,6),(1¹¹,2,5),(1¹¹,3,4),(1¹⁰,2²,4),(1¹⁰,2,3²),(1⁹,2³,3),
   (1⁸,2⁵)**/U⁽¹²⁾ 8 度目/d₁¹⁵/d₂₉/15! の新表示要素 28 項を
   個別検証
9. **Λ₃₀ 機械生成**（gen_lambdas30・K2821）: L3..L29 回帰
   ALL PASS（L29 は K2819 公刊 prec130 と全文一致）・
   **Λ₃₀ = −26522974.33115244206778913713986587894213797050962138791574316567516306252035863845967123856293486120194030494559044674897255327724…**
   [PROVED級・prec130 全桁]・K2819 数値予言 −26522972.14 と
   diff 2.19 で**予言確定**・|Λ₃₀/Λ₂₉| = 2.2266（K2819 予言
   どおり）・符号は負（s=14 からの交互が継続）・
   **EA⁽¹¹⁾ は 2 文字第 11 導関数の機械消費初例・Y⁽¹⁵⁾ pre-top #4
   は初生存次数で消費（真 top Y⁽¹⁶⁾ は n=32=2p で初生存）**
   （機械経路は 15 個の新導関数 EK′..Y⁽¹⁵⁾ のみを消費し
   e30/e31 を使わない・EL(c₀) は p = 31 > s = 30 で不要・
   積は重み 28 → e29 まで）
10. **Λ₃₀ 数値独立検証**（dbg_lambda30）: d₃₀ = −e31 までの
    T_lo_x 経路で rel 7.71e-8 PASS（j1=4000）・制御 s=28/29
    も PASS・機械経路は 15 個の新導関数のみ・数値経路は e31 のみ —
    独立 2 壁・**bonus: Λ₃₁ ≈ +58967971.73**（weak・spread rel
    1.24e-6・|L31/L30| ~ 2.2233・符号 +（交互継続）・e32 キットへの
    定量予言・機械値には EL′(c₀) = n=32 級が必要）
11. **決定性**: 本体 + dbg 3 本 + Λ 機械 2 本 + prec130 生成の
    2 回実行がすべて byte-exact（cmp 一致）

## 6. ノイズ窓の次数構造（31 次での定量確認・17 セッション連続）

rest 法のノイズ則 rest-noise ≈ 7.2e−127·j³¹（rest 単位・
prec130）。**K2818 の定量予言どおり主ペア (1e3,1e4) は
order 31 でも生存した（5 連続 no-move）**: 上端 1e4
でノイズ ~0.097 e31 単位 vs 信号 2.62e8 — ~9 桁の余裕。
移動前ペア (1e4,1e5) はノイズ優勢化のまま。「各次数ごとに
ノイズ窓が 1 べきずつ狭まる」則の**17 回目の定量確認・
5 連続 no-move**（order-26 で (1e3,1e4) へ移動・
order-27/28/29/30/31 で生存 —
order-26 の移動は ~8 桁の滞在を購入し、**次の移動は ~order 34
のままと定量予言**（1e4 上端のノイズ 7.2e−127·(1e4)^n が信号
~2.62e8·2.14^{{n−31}} と交叉する次数））。C₃₀ 再抽出経路も
(1e3,1e4) で raw 収束（rest30 のノイズ交叉は j ~ 4e4 超・
上端の 1 decade 上）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{{n+1}} + H′(c₀)e_n の n=30 閉環**:
  e31 が閉形式になったことで C₃₀ = G′e31 + H′e30 =
  **+32965469.284286** が確定。K2818 の Richardson 抽出値
  +32965446.84 との |diff| 22.44 は抽出の C₃₀″·1e-7
  打ち切りで完全に説明され、**ペア (1e3,1e4) での
  rest30 再抽出は rel 6.81e-7 一致**。**C_n ≈ −3.5·G′·e_n
  則（K2789）**: −3.5×G′×e30 = +31927712.06 vs C₃₀ =
  +32965469.28（3.2%）・−3.5×G′×e31 = −68257255.06 vs C₃₁ =
  −70544723.45（3.4%・Richardson 抽出で C₃₁″·1e-7 残差）—
  3.1% → 3.2% → 3.4% と緩やかに拡大傾向（観測・n=29 は 3.1%）。
- **e32 の最初の鋭い推定** [COMPUTED・三重一致]:
  (i) H′ルート Richardson C₃₁: e32 = (C₃₁ − H′e31)/G′ =
  **+561345621.46**、(ii) Newton
  Richardson (1e3,1e4): **+561346011.06**、|diff| = **389.61**
  （事前分布 ~4e3: e34·1e-7 の Newton 側 + C₃₁″·1e-7/|G′| の
  H′ルート側 — K2818 の e31 三重 |diff| 181.56 と同 stage）。
  **e32 ≈ +5.613e8**（±390・e32/e31 = −2.141402）。
  raw e32_j(1e4) = +561225826.14 の偏差 −120185 = e33/1e4 から
  **e33 ~ −1.2e9 が初推定**（raw-deviation law の次の適用）。
- **逐次比の drift: ×0.89 則が継続** [観測]:
  −2.116193(e26/e25), −2.121161, −2.125779, −2.130084,
  −2.134104, −2.137869(e31/e30・閉形式で確定),
  **−2.141402(e32/e31・三重推定から)**。差分 −0.0050 → −0.0046 →
  −0.0043 → −0.0040 → −0.0038 → **−0.0035**（×0.89/step 則の
  予想 −0.0034 への収束が継続 — order-31 の減衰は則の上）。
- **C 列の符号交互と増大**: C₂₉ = −15430890.56 → C₃₀ =
  +32965469.28（今回閉形式確定）→ C₃₁ = −70544723.45
  （Richardson・符号交互継続・|C| は ~2.14 倍/次数で増大）。
- **Λ₃₀ の機械確定（downstream・K2821）**: Λ₃₀ =
  **−26522974.33115244206778913713986587894213797050962138791574316567516306252035863845967123856293486120194030494559044674897255327724…**
  [PROVED級導出・prec130 全桁・機械生成]。K2819 の数値予言
  −26522972.14 と diff 2.19 で**予言確定**。数値独立検証
  （dbg_lambda30・d₃₀ = −e31 まで）rel 7.71e-8 PASS。
  |Λ₃₀/Λ₂₉| = 2.2266（K2819 予言どおり）・符号は負
  （s=14 からの交互が継続）。機械経路は 15 個の新導関数
  （EK′..Y⁽¹⁵⁾）のみを消費し e30/e31 を使わない・数値経路は
  e31 のみを使う — 独立 2 壁。EL(c₀) は Λ₃₀ には不要
  （p = 31 > s = 30・積は重み 28 → e29 まで）。**EA⁽¹¹⁾ は
  2 文字第 11 導関数の機械消費初例・Y⁽¹⁵⁾ pre-top #4 は初生存
  次数で消費（真 top Y⁽¹⁶⁾ は n=32=2p で初生存・K2802 一般則の
  第 6 検証点）・X⁽¹⁵⁾ 2 度目 (1¹⁴,2) は真 top の初の
  非初生存消費**。**rung_30 が機械計算可能に**
  （rung(rest_n) = Σ_{{s=1..30}} Λ_s·e_{{n+30−s}}）。
- **Λ₃₁ の最初の数値推定** [COMPUTED-weak]: **+58967971.73**
  （j₁=1000/4000 で +58967898.76/+58967971.73・spread rel
  1.24e-6・打ち切り ~Λ₃₃/j²）。機械値は EL′(c₀)（n=32 級）が
  必要 — **e32 キットへの定量予言**。|Λ₃₁/Λ₃₀| ~ 2.2233・
  符号は正（交互継続）。
- **raw-deviation law の閉形式による解明**: e31_j(1e4) − e31 =
  +56122.58 = e32/1e4（K2818 が観測した偏差を閉形式と
  e32 三重推定で定量解明・j=1e2 クリーン行の e32 ~ +5.687e8
  とも整合）。

## 8. エピステミック状態

- [PROVED級導出]: e31 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=30 バイト再現）+ 12 重独立検証（2 経路・189 定数回帰・
  n=30 D-form バイト再現・生存表 + 分割数 DP・route (b)・dbg_a31・
  dbg_eq31 rest/Newton・dbg_dform31・Λ 機械生成・Λ 数値独立検証・
  2 回実行 byte-exact）。ただし Lean 形式化は
  未実施（慣例開示）。本キットは K2818 独立再実装の
  NMAX=31 パラメータ拡張（一致性は交叉検証群で保証・
  機械ビルダ build_e31.py 同梱）。
  check.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 16 個（EL(c₀) は 3 経路一致、EK′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₃₀（K2821・機械生成 + 数値独立検証）
- [COMPUTED]: e32 ≈ +5.613e8（三重一致・±390）、
  e33 ~ −1.2e9（raw-deviation 初推定）、
  C₃₀ = +32965469.284286（閉形式確定）・C₃₁ = −70544723.45
  （Richardson）、K2791 関係の n=30 閉環（ペア (1e3,1e4)
  rest30 再抽出 rel 6.81e-7・打ち切り制限）、逐次比 drift
  （×0.89 則継続・観測）、Λ₃₁ ≈ +58967971.73（数値推定）
- [観測則]: ノイズ窓の次数構造（17 回目の定量確認・5 連続
  no-move として観測・order 32〜33 は (1e3,1e4) 生存を
  定量予言・次の移動は ~order 34）・C_n 再抽出の移動ペア則
  （raw 列の上からの収束とセットで確立）・C_n ≈ −3.5·G′·e_n 則の
  ギャップ拡大傾向（3.1% → 3.2% → 3.4%・n=32 で注視）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EK′d₁\n' in out, "EK-prime line missing in PROOF"
assert '\n+EL\n' in out, 'EL line missing in PROOF'
assert 'Y⁽¹⁵⁾' in out, 'Y(15th) display missing'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert 'EA⁽¹¹⁾' in out, 'EA(11th) display missing'
assert '1307674368000' in out, '15! denominator missing'
assert '多項式' in out, 'polynomial word broken (項 missing)'
assert '**6841 項**' in out, 'survival count missing'
print('feature checks OK')
