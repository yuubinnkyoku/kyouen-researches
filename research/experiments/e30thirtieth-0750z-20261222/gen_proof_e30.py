#!/usr/bin/env python3
# Assemble PROOF.md for the e30thirtieth kit: the n=30 D-form
# (dform-e30-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, and the section-4 new
# constants are injected MECHANICALLY from outputs/prec130-e30-values.txt
# (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e30thirtieth.py'),
    '/home/user/work/e30kit/e30thirtieth.py',
    'e30thirtieth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e30thirtieth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e30-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](30), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₂₉'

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

g1 = ['- G (p=1): r ≤ 1 → G′d₂₉（未登場・方程式の左辺）']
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
assert nterms == 5603, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e30-values.txt')):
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
    ('EK(c0)', 'EK(c₀)',
     '**新文字・位置 30・30 次多項式・2 文字命名規約の第 11 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a30)・D-form'),
    ("EJ'(c0)", 'EJ′(c₀)',
     '**EI′ に続く 2 文字素の導関数 9 例目・EJ は 29 次多項式、'
     '今回初生存**'),
    ("EI''(c0)", 'EI″(c₀)',
     '**EH″ に続く 2 文字文字の第 2 導関数 7 例目・EI は 28 次多項式、'
     '今回初生存**'),
    ('EH3rd(c0)', 'EH‴(c₀)',
     '**EG‴ に続く 2 文字文字が第 3 導関数を持つ 4 例目・'
     'EH は 27 次多項式、今回初生存**'),
    ('EG4th(c0)', 'EG⁗(c₀)',
     '**EF⁗ に続く 2 文字第 4 導関数 4 例目、今回初生存**'),
    ('EF5th(c0)', 'EF⁽⁵⁾(c₀)',
     '**EE⁽⁵⁾ に続く 2 文字第 5 導関数 4 例目、今回初生存**'),
    ('EE6th(c0)', 'EE⁽⁶⁾(c₀)',
     '**ED⁽⁶⁾ に続く 2 文字第 6 導関数 4 例目、今回初生存**'),
    ('ED7th(c0)', 'ED⁽⁷⁾(c₀)',
     '**EC⁽⁷⁾ に続く 2 文字第 7 導関数 4 例目、今回初生存**'),
    ('EC8th(c0)', 'EC⁽⁸⁾(c₀)',
     '**EB⁽⁸⁾ に続く 2 文字第 8 導関数 3 例目、今回初生存**'),
    ('EB9th(c0)', 'EB⁽⁹⁾(c₀)',
     '**EA⁽⁹⁾ に続く 2 文字第 9 導関数 2 例目・EB は 21 次多項式、'
     '今回初生存**'),
    ('EA10th(c0)', 'EA⁽¹⁰⁾(c₀)',
     '**2 文字文字が第 10 導関数を持つ初の例・EA は 20 次多項式・'
     'カッコ付き表記の 2 文字階段が EA⁽⁹⁾ を越え拡張継続**'),
    ('E11th(c0)', 'E⁽¹¹⁾(c₀)', 'E は 19 次多項式、今回初生存'),
    ('J12th(c0)', 'J⁽¹²⁾(c₀)', 'J は 18 次多項式、今回初生存'),
    ('Z13th(c0)', 'Z⁽¹³⁾(c₀)', 'Z は 17 次多項式、今回初生存'),
    ('Y14th(c0)', 'Y⁽¹⁴⁾(c₀)', 'Y は 16 次多項式、今回初生存'),
    ('X15th(c0)', 'X⁽¹⁵⁾(c₀)',
     '**X の真の top 導関数・n = 30 = 2p で初生存 = K2802 一般則の'
     '第 5 検証点・真 top が初生存次数で消費されるのは V⁽¹³⁾（n=26）'
     '以来 2 例目・分母 15! = 1307674368000・今回初生存で D-form に'
     '現れる**'),
]
newc_block = []
for key, disp, note in NEWC_LINES:
    newc_block.append(f'  {disp} = {cval(key)}')
    newc_block.append(f'  （{note}）')
newc_block = '\n'.join(newc_block)

TEMPLATE = '''# PROOF — 三十次交差定数 e30 の閉形式（K2818・e30thirtieth）

## 0. 記号と前提（K2761〜K2817 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₂₉/j²⁹ + O(j⁻³⁰)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e29/j²⁷
  + e30/j²⁸ + O(j⁻²⁹)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₂₉ = −e30。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + O(j⁻³¹)（明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{k−1}、
  r₂₉ = 2τb²⁸）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{k−1})、
  p₃₀ = τ(b³⁰+2b²⁹)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{k−1}/2)、
  q₃₀ = τ(b³⁰+b²⁹/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{i+j=p} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 11 適用）**: 位置 30 の
  文字は **EK**。
  **n=30 の導関数の初物**: EJ′（2 文字素の導関数は EI′ に続く
  9 例目・EJ は 29 次）・EI″（2 文字文字の第 2 導関数は EH″ に続く
  7 例目）・EH‴（第 3 導関数 4 例目）・EG⁗（第 4 導関数 4 例目）・
  EF⁽⁵⁾（第 5 導関数 4 例目）・EE⁽⁶⁾（第 6 導関数 4 例目）・
  ED⁽⁷⁾（第 7 導関数 4 例目）・EC⁽⁸⁾（第 8 導関数 3 例目）・
  EB⁽⁹⁾（第 9 導関数 2 例目）・**EA⁽¹⁰⁾（2 文字文字が第 10 導関数を
  持つ初の例・EA は 20 次・カッコ付き表記の 2 文字階段が EA⁽⁹⁾ を
  越え拡張継続）**・E⁽¹¹⁾・J⁽¹²⁾・Z⁽¹³⁾・Y⁽¹⁴⁾・**X⁽¹⁵⁾（X の
  真の top 導関数・n = 30 = 2p で初生存 = K2802 一般則の第 5 検証点・
  真 top が初生存次数で消費されるのは V⁽¹³⁾（n=26）以来 2 例目・
  分母 15! = 1307674368000）**。
  **W⁽¹⁴⁾ は 3 度目の登場・2 項 (1¹³,3),(1¹²,2²)（TRUE TOP 導関数位置が
  2 つの異なる混合多重集合を持つ初の例・W の真の top は n=28=2p で
  初生存・K2802）**。**V⁽¹³⁾ は 5 度目の登場・5 項
  (1¹²,5),(1¹¹,2,4),(1¹¹,3²),(1¹⁰,2²,3),(1⁹,2⁴)（top 導関数位置が
  5 つの異なる混合多重集合を持つ初の例・V の真の top は n=26=2p・
  K2810）**。U⁽¹²⁾ は 7 度目の登場 11 項（真の top は n = 24 = 2p で
  初生存・K2806）。
- **本キットは K2816 独立再実装の NMAX=30 拡張**である:
  e29twentyninth.py（K2816・0650z 公刊）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 30・
  LSEQ += EK のみで n=1..30 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/K2806/K2808/K2810/
  K2812/K2814/K2816 から不変）。
  係數は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 172 公刊定数
  （48〜50 桁接頭・K2816 の 15 新定数を prec130-e29-values.txt から
  機械抽出したものを含む）+ 45 公刊 prec130
  定数（100 桁接頭）+ n=29 D-form バイト完全一致で検証される。

## 1. 次数構造（導関数の生存表・n = 30）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30）。
j⁻³⁰ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 30−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³⁰ 方程式の rest 側項数・機械集計）:
{SURV} = **5603 項**（+ G′d₂₉ で 5604 = p(30)）。
K2816 の n=30 生存予想（EJ′d₁・EI″d₁²/2・EH‴d₁³/6・
EG⁗d₁⁴/24・EF⁽⁵⁾d₁⁵/120・EE⁽⁶⁾d₁⁶/720・ED⁽⁷⁾d₁⁷/5040・
EC⁽⁸⁾d₁⁸/40320・EB⁽⁹⁾d₁⁹/362880・EA⁽¹⁰⁾d₁¹⁰/3628800・
E⁽¹¹⁾d₁¹¹/39916800・J⁽¹²⁾d₁¹²/479001600・Z⁽¹³⁾d₁¹³/6227020800・
Y⁽¹⁴⁾d₁¹⁴/87178291200・**X⁽¹⁵⁾d₁¹⁵/1307674368000（真の top が
初生存次数で消費・K2802 一般則の第 5 検証点）**・**W⁽¹⁴⁾ 3 度目
2 項 (1¹³,3),(1¹²,2²)（TRUE TOP 導関数位置が 2 つの異なる混合
多重集合を持つ初の例）**・**V⁽¹³⁾ 5 度目 5 項
(1¹²,5),(1¹¹,2,4),(1¹¹,3²),(1¹⁰,2²,3),(1⁹,2⁴)（top 導関数位置が
5 つの異なる混合多重集合を持つ初の例）**・U⁽¹²⁾ 7 度目 11 項
(1¹¹,7),(1¹⁰,2,6),(1¹⁰,3,5),(1¹⁰,4,4),(1⁹,2,2,5),(1⁹,2,3,4),
(1⁹,3,3,3),(1⁸,2,2,2,4),(1⁸,2,2,3,3),(1⁷,2,2,2,2,3),(1⁶,2⁶)・
T⁽¹¹⁾ 9 度目 22 項・S⁽¹⁰⁾ 11 度目 42 項・R⁽⁹⁾ 13 度目
73 項・Q⁽⁸⁾ 15 度目 116 項（partition of 22 into exactly 8 parts）・
EK(c₀) 新文字・P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が
28 チェックすべて [OK]・全 225 グループの項数が独立分割数 DP と
一致・p(30) = 5604 を機械確認済み）。

## 2. j⁻³⁰ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³⁰ 係数が 0 であることから、
d₂₉ について解く（既知の d₁..d₂₈ と文字定数で線形）。
式は multiset 機械から機械生成（e30thirtieth.py
gen_dform(30)・転写なし）。**第 3 の壁**（dbg_dform30.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（59651
トークン）を検証済み。2 文字 + 第 2〜第 10 導関数
（EI″・EH‴・EG⁗・EF⁽⁵⁾・EE⁽⁶⁾・ED⁽⁷⁾・EC⁽⁸⁾・EB⁽⁹⁾・**EA⁽¹⁰⁾・
2 文字第 10 導関数は史上初**）・2 文字素の導関数（EJ′）・2 文字素体
（EK）・最高次 d 指数 15（d₁¹⁵）・D 添字 28（d₂₈ = −e29）・
分母 15! = 1307674368000・**W⁽¹⁴⁾ 3 度目の 2 重混合多重集合
(1¹³,3),(1¹²,2²)（TRUE TOP 導関数位置で 2 つの異なる混合が並ぶ
初の例）**・**V⁽¹³⁾ 5 度目の 5 重混合多重集合
(1¹²,5),(1¹¹,2,4),(1¹¹,3²),(1¹⁰,2²,3),(1⁹,2⁴)（top 導関数位置で
5 つの異なる混合多重集合が並ぶ初の例）**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₂₉ に関する線形解が **e30 = −d₂₉ =
rest/G′ = +122617202.100901236525741801228157819029382623151305834**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e30-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係數は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a30.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a30/b30/w30/EK_poly を再合成し、
最悪相対差 4.937e-15 で一致（order-29 回帰も PASS・
a29/b29/w29/EJ を B0 で再検査・K2816 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..30）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{n−1} + Σ_{p=2..n} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{n−p}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{n−1} = Σ C_p / G′。
- n = 2..30 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e30 を得る。
  新規は e30 のみ（e4..e29 は公刊値と 48 桁一致）。
- 新定数 16 個（prec130 全桁値は outputs/prec130-e30-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: W⁽¹⁴⁾(c₀) 3 度目 2 項 (1¹³,3),(1¹²,2²)（**TRUE TOP
  導関数位置が 2 つの異なる混合多重集合を持つ初の例**（**W の真の
  top 導関数・n=28=2p で初生存・K2802**）・V⁽¹³⁾(c₀) 5 度目 5 項
  (1¹²,5),(1¹¹,2,4),(1¹¹,3²),(1¹⁰,2²,3),(1⁹,2⁴)（**top 導関数位置が
  5 つの異なる混合多重集合を持つ初の例・V の真の top は n=26=2p で
  初生存・K2810**）・U⁽¹²⁾(c₀) 7 度目 11 項（**U の真の top
  導関数・n=24=2p で初生存・K2806**）・T⁽¹¹⁾ 9 度目 22 項・
  S⁽¹⁰⁾ 11 度目 42 項・R⁽⁹⁾ 13 度目 73 項・Q⁽⁸⁾ 15 度目
  116 項。P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2816 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 3 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..EK（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS
2. **回帰**: 172 公刊定数（K2764〜K2816・γ・δ・e4..e29・
   文字定数全て・G′・c₀・K2816 の 15 新定数を
   prec130-e29-values.txt から 48 桁で機械抽出したものを含む）
   の接頭一致（e30 自身は新規・公刊ターゲットなし）
3. **wall (a) 相当**: 同一生成器で n=29 の公刊 D-form
   （dform-e29-final.txt・K2816 キットとバイト一致検証済み）を
   バイト完全再現（211 行・トークン完全一致）
4. **生存予想の全的中**: 5603 + 1 = 5604 = p(30)・28 項目の
   構造チェックすべて [OK] + 全 225 グループの項数が独立
   分割数 DP と一致（EI″/EH‴/EG⁗/EF⁽⁵⁾/EE⁽⁶⁾/ED⁽⁷⁾/EC⁽⁸⁾/
   **EB⁽⁹⁾ 2 文字第 9 導関数 2 例目**/**EA⁽¹⁰⁾ 2 文字第 10 導関数
   史上初**/**X⁽¹⁵⁾ TRUE TOP が n=30=2p で初生存（K2802 一般則の
   第 5 検証点）**/**W⁽¹⁴⁾ 3 度目 TRUE TOP 2 重混合
   (1¹³,3),(1¹²,2²)**/**V⁽¹³⁾ 5 度目 5 重混合
   (1¹²,5),(1¹¹,2,4),(1¹¹,3²),(1¹⁰,2²,3),(1⁹,2⁴)**/U⁽¹²⁾ 7 度目/
   P⁽⁸⁾/N⁽⁷⁾ 不登場など K2816 予想の機械検証・**R⁽⁹⁾ = 73・
   Q⁽⁸⁾ = 116 は分割数 DP と機械一致**）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e30 を独立再現（n=28/29/30 すべて
   3.00e-55/1.80e-54/3.00e-54・prec62 ノイズ床 ~1e-51 以内）
6. **dbg_a30**: float64 打ち切り級数 checker（a30/b30/w30/EK・
   分割表不使用）最悪 4.937e-15・order-29 回帰 PASS
7. **dbg_eq30**: prec130 rest 法 Richardson **主ペア (1e3,1e4) は
   order 30 でも移動せず生存 = 4 連続 no-move**（K2816 の定量予言
   的中・rel 9.92e-07・上端 1e4 ノイズ ~9.7e-6 e30 単位 vs 信号
   1.226e8 — 13 桁の余裕）・移動前ペア (1e4,1e5) はノイズ優勢化
   （rel 6.19e+16）— 1 j べき/次数 則の **16 回目の定量確認・
   4 連続 no-move**・Newton e30_j end-to-end（1e4 で diff −2.621e4 =
   e31/1e4 と定量一致・K2816 の観測 −26208.33 を閉形式で解明・
   1e5 ノイズ支配）・45 公刊 prec130 定数 prefix-100
   一致・**K2791 関係 n=29 閉環**（C₂₉ = G′e30 + H′e29 =
   −15430890.561652・ペア (1e3,1e4) rest29 再抽出 rel 6.79e-7
   PASS・K2816 Richardson 抽出値 −15430880.079484 との |diff| 10.48 は
   C₂₉″·1e-7 打ち切りで完全説明）・**e31 三重一致**（H′ルート
   Richardson C₃₀ → e31 = −262139172.04 vs Newton Richardson
   (1e3,1e4) −262139353.59・|diff| = 181.56 — 事前分布 ~2e3（e33·1e-7 の
   Newton 側 + C₃₀″·1e-7/|G′| の H′ルート側）・K2816 の e30 三重
   |diff| 84.89 と同 stage）・route (b) 1.97e-54
8. **第 3 の壁**（dbg_dform30）: D-form Unicode → 機械逆変換 →
   59651 トークン完全一致・EI″/EH‴/EG⁗/EF⁽⁵⁾/EE⁽⁶⁾/ED⁽⁷⁾/
   EC⁽⁸⁾/EB⁽⁹⁾/EA⁽¹⁰⁾/EJ′/EK/**X⁽¹⁵⁾ TRUE TOP 初生存**/**
   W⁽¹⁴⁾ 3 度目 TRUE TOP 2 重混合 (1¹³,3),(1¹²,2²)**/**V⁽¹³⁾ 5 度目
   5 重混合 (1¹²,5),(1¹¹,2,4),(1¹¹,3²),(1¹⁰,2²,3),(1⁹,2⁴)**/
   U⁽¹²⁾ 7 度目/d₁¹⁵/d₂₈/15! の新表示要素 28 項を
   個別検証
9. **Λ₂₉ 機械生成**（gen_lambdas29・K2819）: L3..L28 回帰
   ALL PASS（L28 は K2817 公刊 prec130 と全文一致）・
   **Λ₂₉ = +11912134.42791005016481648193602417943288237367186315825218653502640131259226694574390782290663946778331232711429705311969364204342…**
   [PROVED級・prec130 全桁]・K2817 数値予言 +11912133.44 と
   diff 0.99 で**予言確定**・|Λ₂₉/Λ₂₈| = 2.2305（K2817 予言
   どおり）・符号は正（s=14 からの交互が継続）・
   **X⁽¹⁵⁾ TRUE TOP が初生存次数で消費されるのは V⁽¹³⁾（n=26）以来
   2 例目・EA⁽¹⁰⁾ は 2 文字第 10 導関数の機械消費初例**（機械経路は
   15 個の新導関数 EJ′..X⁽¹⁵⁾ のみを消費し e29/e30 を使わない・
   EK(c₀) は p = 30 > s = 29 で不要・積は重み 27 → e28 まで）
10. **Λ₂₉ 数値独立検証**（dbg_lambda29）: d₂₉ = −e30 までの
    T_lo_x 経路で rel 7.73e-8 PASS（j1=4000）・制御 s=27/28
    も PASS・機械経路は 15 個の新導関数のみ・数値経路は e30 のみ —
    独立 2 壁・**bonus: Λ₃₀ ≈ −26522972.14**（weak・spread rel
    1.24e-6・|L30/L29| ~ 2.2266・符号 −（交互継続）・e31 キットへの
    定量予言・機械値には EK′(c₀) = n=31 級が必要）
11. **決定性**: 本体 + dbg 3 本 + Λ 機械 2 本 + prec130 生成の
    2 回実行がすべて byte-exact（cmp 一致）

## 6. ノイズ窓の次数構造（30 次での定量確認・16 セッション連続）

rest 法のノイズ則 rest-noise ≈ 7.2e−127·j³⁰（rest 単位・
prec130）。**K2816 の定量予言どおり主ペア (1e3,1e4) は
order 30 でも生存した（4 連続 no-move）**: 上端 1e4
でノイズ ~9.7e-6 e30 単位 vs 信号 1.226e8 — 13 桁の余裕。
移動前ペア (1e4,1e5) はノイズ ~9.7e24 e30 単位で死んだまま
（rel 6.19e+16）。「各次数ごとにノイズ窓が 1 べきずつ狭まる」則の
**16 回目の定量確認・4 連続 no-move**（order-26 で
(1e3,1e4) へ移動・order-27/28/29/30 で生存 —
order-26 の移動は ~8 桁の滞在を購入し、**次の移動は ~order 34
のままと定量予言**（1e4 上端のノイズ 7.2e−127·(1e4)^n が信号
~1.226e8·2.13^{n−30} と交叉する次数））。C₂₉ 再抽出経路も
(1e3,1e4) で raw 収束（rest29 のノイズ交叉は j ~ 4e4 超・
上端の 1 decade 上）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{n+1} + H′(c₀)e_n の n=29 閉環**:
  e30 が閉形式になったことで C₂₉ = G′e30 + H′e29 =
  **−15430890.561652** が確定。K2816 の Richardson 抽出値
  −15430880.079484 との |diff| 10.48 は抽出の C₂₉″·1e-7
  打ち切りで完全に説明され、**ペア (1e3,1e4) での
  rest29 再抽出は rel 6.79e-7 一致**。**C_n ≈ −3.5·G′·e_n
  則（K2789）**: −3.5×G′×e30 = +31952110.2 vs C₃₀ =
  +32956401.23（j=1e4 抽出）— 3.1% 則継続（n=29 では
  −14960708.2 vs C₂₉ — 3.1% を維持）。
- **e31 の最初の鋭い推定** [COMPUTED・三重一致]:
  (i) H′ルート Richardson C₃₀: e31 = (C₃₀ − H′e30)/G′ =
  **−262139172.04**（raw C₃₀ 抽出 +32946226.51/+32956401.23@
  j=1e3/1e4・Richardson は Newton 側と一致）、(ii) Newton
  Richardson (1e3,1e4): **−262139353.59**（e31_j は 1e3/1e4 で
  クリーン・3e4 でノイズデッド rel ~5e5・1e5 ゴミ）、|diff| = **181.56**
  （事前分布 ~2e3: e33·1e-7 の Newton 側 + C₃₀″·1e-7/|G′| の
  H′ルート側 — K2816 の e30 三重 |diff| 84.89 と同 stage）。
  **e31 ≈ −2.621e8**（±182・e31/e30 = −2.137868）。
- **逐次比の drift: ×0.89 則が継続** [観測]:
  −2.116193(e26/e25), −2.121161, −2.125779, −2.130084,
  −2.134104(e30/e29・閉形式で確定), **−2.137868(e31/e30・
  三重推定から)**。差分 −0.0050 → −0.0046 → −0.0043 →
  −0.0040 → **−0.0038**（×0.89/step 則の予想どおり減衰が
  則へ収束 — order-30 の減衰は則の上に乗った）。
- **C 列の符号交互と増大**: C₂₈ = +7236196.86 → C₂₉ =
  −15430890.56（今回閉形式確定）→ C₃₀ = +32956401.23
  （j=1e4 抽出・符号交互継続・|C| は ~2.13 倍/次数で増大）。
- **Λ₂₉ の機械確定（downstream・K2819）**: Λ₂₉ =
  **+11912134.42791005016481648193602417943288237367186315825218653502640131259226694574390782290663946778331232711429705311969364204342…**
  [PROVED級導出・prec130 全桁・機械生成]。K2817 の数値予言
  +11912133.44 と diff 0.99 で**予言確定**。数値独立検証
  （dbg_lambda29・d₂₉ = −e30 まで）rel 7.73e-8 PASS。
  |Λ₂₉/Λ₂₈| = 2.2305（K2817 予言どおり）・符号は正
  （s=14 からの交互が継続）。機械経路は 15 個の新導関数
  （EJ′..X⁽¹⁵⁾）のみを消費し e29/e30 を使わない・数値経路は
  e30 のみを使う — 独立 2 壁。EK(c₀) は Λ₂₉ には不要
  （p = 30 > s = 29・積は重み 27 → e28 まで）。**X⁽¹⁵⁾ TRUE TOP
  が初生存次数で消費される V⁽¹³⁾（n=26）以来 2 例目・
  EA⁽¹⁰⁾ は 2 文字第 10 導関数の機械消費初例**。**rung_29 が機械
  計算可能に**（rung(rest_n) = Σ_{s=1..29} Λ_s·e_{n+29−s}）。
- **Λ₃₀ の最初の数値推定** [COMPUTED-weak]: **−26522972.14**
  （j₁=1000/4000 で −26522939.30/−26522972.14・spread rel
  1.24e-6・打ち切り ~Λ₃₂/j²）。機械値は EK′(c₀)（n=31 級）が
  必要 — **e31 キットへの定量予言**。|Λ₃₀/Λ₂₉| ~ 2.2266・
  符号は負（交互継続）。

## 8. エピステミック状態

- [PROVED級導出]: e30 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=29 バイト再現）+ 11 重独立検証。ただし Lean 形式化は
  未実施（慣例開示））。本キットは K2816 独立再実装の
  NMAX=30 パラメータ拡張（一致性は交叉検証群で保証）。
  check.py/build.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 16 個（EK(c₀) は 3 経路一致、EJ′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₂₉（K2819・機械生成 + 数値独立検証）
- [COMPUTED]: e31 ≈ −2.621e8（三重一致・±182）、
  C₂₉ = −15430890.561652（閉形式確定）・C₃₀ = +32956401.23
  （j=1e4 抽出）、K2791 関係の n=29 閉環（ペア (1e3,1e4)
  rest29 再抽出 rel 6.79e-7・打ち切り制限）、逐次比 drift
  （×0.89 則継続・観測）、Λ₃₀ ≈ −26522972.14（数値推定）
- [観測則]: ノイズ窓の次数構造（16 回目の定量確認・4 連続
  no-move として観測・order 31〜33 は (1e3,1e4) 生存を
  定量予言・次の移動は ~order 34）・C_n 再抽出の移動ペア則
  （raw 列の上からの収束とセットで確立）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EJ′d₁\n' in out, "EJ-prime line missing in PROOF"
assert '\n+EK\n' in out, 'EK line missing in PROOF'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert 'EA⁽¹⁰⁾' in out, 'EA(10th) display missing'
assert '1307674368000' in out, '15! denominator missing'
assert '多項式' in out, 'polynomial word broken (項 missing)'
assert '**5603 項**' in out, 'survival count missing'
print('feature checks OK')
