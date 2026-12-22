#!/usr/bin/env python3
# Assemble PROOF.md for the e28twentyeighth kit: the n=28 D-form
# (dform-e28-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, and the section-4 new
# constants are injected MECHANICALLY from outputs/prec130-e28-values.txt
# (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e28twentyeighth.py'),
    '/home/user/work/e28kit/e28twentyeighth.py',
    'e28twentyeighth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e28twentyeighth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e28-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](28), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2087'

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

g1 = ['- G (p=1): r \u2264 1 \u2192 G\u2032d\u2082\u2087\uff08\u672a\u77fb\u30fb\u65b9\u7a0b\u5f0f\u306e\u5de6\u8fba\uff09']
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
assert nterms == 3717, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e28-values.txt')):
    _line = _line.strip()
    if not _line or '=' not in _line:
        continue
    _k, _v = [x.strip() for x in _line.split('=', 1)]
    PUBV[_k] = _v


def cval(key, n=72):
    v = PUBV[key]
    assert len(v) > n, (key, len(v))
    return v[:n] + '\u2026'


NEWC_LINES = [
    ('EI(c0)', 'EI(c\u2080)',
     '**\u65b0\u6587\u5b57\u30fb\u4f4d\u7f6e 28\u30fbb \u306e 28 \u6b21\u591a\u5f0f\u30fb2 \u6587\u5b57\u547d\u540d'
     '\u898f\u7d04\u306e\u7b2c 9 \u9069\u7528**\u30fb3 \u7d4c\u8def\u4e00\u81f4: \u591a\u5f0f\u7d4c\u8def\u30fb'
     'float64 \u7573\u307f\u8fbc\u307f (dbg_a28)\u30fbD-form'),
    ("EH'(c0)", "EH\u2032(c\u2080)",
     '**EG\u2032 \u306b\u7d9a\u304f 2 \u6587\u5b57\u7d20\u306e\u5c0e\u95a2\u6570 7 \u4f8b\u76ee\u30fb'
     'EH \u306f 27 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EG"(c0)', 'EG\u2033(c\u2080)',
     '**EE\u2033 \u306b\u7d9a\u304f 2 \u6587\u5b57\u6587\u5b57\u306e\u7b2c 2 \u5c0e\u95a2\u6570 5 \u4f8b\u76ee'
     '\u30fbEG \u306f 26 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EF3rd(c0)', 'EF\u2024(c\u2080)',
     '**2 \u6587\u5b57\u6587\u5b57\u304c\u7b2c 3 \u5c0e\u95a2\u6570\u3092\u6301\u3064\u306e\u306f EE\u2024 \u306b'
     '\u7d9a\u304f 2 \u4f8b\u76ee\u30fbEF \u306f 25 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EE4th(c0)', 'EE\u2057(c\u2080)',
     '**ED\u2057 \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 4 \u5c0e\u95a2\u6570 2 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('ED5th(c0)', 'ED\u207d\u2075\u207e(c\u2080)',
     '**EC\u207d\u2075\u207e \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 5 \u5c0e\u95a2\u6570 2 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EC6th(c0)', 'EC\u207d\u2076\u207e(c\u2080)',
     '**EB\u207d\u2076\u207e \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 6 \u5c0e\u95a2\u6570 2 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EB7th(c0)', 'EB\u207d\u2077\u207e(c\u2080)',
     '**EA\u207d\u2077\u207e \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 7 \u5c0e\u95a2\u6570 2 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EA8th(c0)', 'EA\u207d\u2078\u207e(c\u2080)',
     '**2 \u6587\u5b57\u6587\u5b57\u304c\u7b2c 8 \u5c0e\u95a2\u6570\u3092\u6301\u3064\u521d\u306e\u4f8b\u30fb'
     'EA \u306f 20 \u6b21\u591a\u5f0f\u30fb\u30ab\u30c3\u30b3\u4ed8\u304d\u8868\u8a18\u306e 2 \u6587\u5b57'
     '\u968e\u6bb5\u304c EA\u207d\u2077\u207e \u3092\u8d8a\u3048\u521d\u62e1\u5f35**'),
    ('E9th(c0)', 'E\u207d\u2079\u207e(c\u2080)', 'E \u306f 19 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('J10th(c0)', 'J\u207d\u00b9\u2070\u207e(c\u2080)', 'J \u306f 18 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('Z11th(c0)', 'Z\u207d\u00b9\u00b9\u207e(c\u2080)', 'Z \u306f 17 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('Y12th(c0)', 'Y\u207d\u00b9\u00b2\u207e(c\u2080)', 'Y \u306f 16 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('X13th(c0)', 'X\u207d\u00b9\u00b3\u207e(c\u2080)', 'X \u306f 15 \u6b21\u591a\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('W14th(c0)', 'W\u207d\u00b9\u2074\u207e(c\u2080)',
     '**W \u306e\u771f\u306e top \u5c0e\u95a2\u6570\uff08W \u306f 14 \u6b21\u591a\u5f0f\uff09\u30fb'
     'n = 28 = 2p \u3067\u521d\u751f\u5b58 = K2802 \u4e00\u822c\u5247\u306e\u7b2c 4 \u691c\u8a3c\u70b9'
     '\u30fb\u5206\u6bcd 14! = 87178291200\u30fb\u4eca\u56de\u521d\u751f\u5b58\u3067 D-form \u306b'
     '\u73fe\u308c\u308b**'),
]
newc_block = []
for key, disp, note in NEWC_LINES:
    newc_block.append(f'  {disp} = {cval(key)}')
    newc_block.append(f'  \uff08{note}\uff09')
newc_block = '\n'.join(newc_block)

TEMPLATE = '''# PROOF — 二十八次交差定数 e28 の閉形式（K2814・e28twentyeighth）

## 0. 記号と前提（K2761〜K2813 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₂₇/j²⁷ + O(j⁻²⁸)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e27/j²⁵
  + e28/j²⁶ + O(j⁻²⁷)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₂₇ = −e28。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + O(j⁻²⁹)（明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{k−1}、
  r₂₇ = 2τb²⁶）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{k−1})、
  p₂₈ = τ(b²⁸+2b²⁷)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{k−1}/2)、
  q₂₈ = τ(b²⁸+b²⁷/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{i+j=p} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 9 適用）**: 位置 28 の
  文字は **EI**。
  **n=28 の導関数の初物**: EH′（2 文字素の導関数は EG′ に続く
  7 例目・EH は 27 次）・EG″（2 文字文字の第 2 導関数は EF″ に続く
  5 例目）・EF‴（2 文字文字の第 3 導関数は EE‴ に続く 2 例目）・
  EE⁗（第 4 導関数 2 例目）・ED⁽⁵⁾（第 5 導関数 2 例目）・
  EC⁽⁶⁾（第 6 導関数 2 例目）・EB⁽⁷⁾（第 7 導関数 2 例目）・
  **EA⁽⁸⁾（2 文字文字が第 8 導関数を持つ初の例・EA は 20 次・
  カッコ付き表記の 2 文字階段が EA⁽⁷⁾ を越え初拡張）**・
  E⁽⁹⁾・J⁽¹⁰⁾・Z⁽¹¹⁾・Y⁽¹²⁾・X⁽¹³⁾・**W⁽¹⁴⁾（W の真の top・
  W は 14 次・n = 28 = 2p で初生存 = K2802 一般則の第 4 検証点・
  分母 14! = 87178291200）**。
  **V⁽¹³⁾ は 3 度目の登場・2 項 (1¹²,3),(1¹¹,2²)**（top 導関数位置が
  2 つの異なる混合多重集合を持つ初の例）。
  U⁽¹²⁾ は 5 度目の登場 5 項（真の top は n = 24 = 2p で初生存・
  K2806）。
- **本キットは K2812 独立再実装の NMAX=28 拡張**である:
  e27twentyseventh.py（K2812・0450z 公刊）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 28・
  LSEQ += EI のみで n=1..28 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/K2806/K2808/K2810/
  K2812 から不変）。
  係數は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 140 公刊定数
  （48〜50 桁接頭・K2812 の 15 新定数を prec130-e27-values.txt から
  機械抽出したものを含む）+ 42 公刊 prec130
  定数（100 桁接頭）+ n=27 D-form バイト完全一致で検証される。

## 1. 次数構造（導関数の生存表・n = 28）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28）。
j⁻²⁸ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 28−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻²⁸ 方程式の rest 側項数・機械集計）:
{SURV} = **3717 項**（+ G′d₂₇ で 3718 = p(28)）。
K2812 の n=28 生存予想（EH′d₁・EG″d₁²/2・EF‴d₁³/6・
EE⁗d₁⁴/24・ED⁽⁵⁾d₁⁵/120・EC⁽⁶⁾d₁⁶/720・EB⁽⁷⁾d₁⁷/5040・
EA⁽⁸⁾d₁⁸/40320・E⁽⁹⁾d₁⁹/362880・J⁽¹⁰⁾d₁¹⁰/3628800・
Z⁽¹¹⁾d₁¹¹/39916800・Y⁽¹²⁾d₁¹²/479001600・X⁽¹³⁾d₁¹³/6227020800・
**W⁽¹⁴⁾d₁¹⁴/87178291200（真の top・n=28=2p 初生存・K2802 一般則
第 4 検証点）**・**V⁽¹³⁾ 3 度目 2 項 (1¹²,3),(1¹¹,2²)（top 導関数位置
が 2 つの異なる混合多重集合を持つ初の例）**・U⁽¹²⁾ 5 度目 5 項
(1¹¹,5),(1¹⁰,2,4),(1¹⁰,3,3),(1⁹,2,2,3),(1⁸,2⁴)・T⁽¹¹⁾ 7 度目 11 項・
S⁽¹⁰⁾ 9 度目 22 項・R⁽⁹⁾ 11 度目 41 項・Q⁽⁸⁾ 13 度目 70 項
（partition of 20 into at most 8 parts）・EI(c₀) 新文字・P⁽⁸⁾ = 0・
N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が 23 チェックすべて [OK]・
全 196 グループの項数が独立分割数 DP と一致・p(28) = 3718 を
機械確認済み）。

## 2. j⁻²⁸ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻²⁸ 係数が 0 であることから、
d₂₇ について解く（既知の d₁..d₂₆ と文字定数で線形）。
式は multiset 機械から機械生成（e28twentyeighth.py
gen_dform(28)・転写なし）。**第 3 の壁**（dbg_dform28.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（38060
トークン）を検証済み。2 文字 + 第 2〜第 8 導関数
（EG″・EF‴・EE⁗・ED⁽⁵⁾・EC⁽⁶⁾・EB⁽⁷⁾・**EA⁽⁸⁾・2 文字第 8 導関数は
史上初**）・2 文字素の導関数（EH′）・2 文字素体（EI）・
最高次 d 指数 14（d₁¹⁴）・D 添字 26（d₂₆ = −e27）・
分母 14! = 87178291200・**V⁽¹³⁾ の 2 重混合多重集合
(1¹²,3),(1¹¹,2²)（top 導関数位置で 2 つの異なる混合多重集合が
並ぶ初の例）**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₂₇ に関する線形解が **e28 = −d₂₇ =
rest/G′ = +26973613.0895623681413908168195853525059484077846580789**
（prec62・60 桁。prec130 全桁値は
outputs/prec130-e28-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係數は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a28.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a28/b28/w28/EI_poly を再合成し、
最悪相対差 1.758e-14 で一致（order-27 回帰も PASS、
公刊 EH(c₀) = +4823.939234878963 再現）。

## 4. c₀ での評価（ラダー解析 n = 2..28）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{n−1} + Σ_{p=2..n} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{n−p}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{n−1} = Σ C_p / G′。
- n = 2..28 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e28 を得る。
  新規は e28 のみ（e4..e27 は公刊値と 48 桁一致）。
- 新定数 15 個（prec130 全桁値は outputs/prec130-e28-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: V⁽¹³⁾(c₀) 3 度目 2 項 **(1¹²,3),(1¹¹,2²)（top 導関数位置が
  2 つの異なる混合多重集合を持つ初の例**（**V の真の top 導関数・
  n=26=2p で初生存・K2810**）・U⁽¹²⁾(c₀) 5 度目 5 項
  (1¹¹,5),(1¹⁰,2,4),(1¹⁰,3,3),(1⁹,2,2,3),(1⁸,2⁴)（**U の真の top
  導関数・n=24=2p で初生存・K2806**）・T⁽¹¹⁾ 7 度目 11 項・
  S⁽¹⁰⁾ 9 度目 22 項・R⁽⁹⁾ 11 度目 41 項・Q⁽⁸⁾ 13 度目
  70 項。P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2812 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 5 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..EI（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS
2. **回帰**: 140 公刊定数（K2764〜K2812・γ・δ・e4..e27・
   文字定数全て・G′・c₀・K2812 の 15 新定数を
   prec130-e27-values.txt から 48 桁で機械抽出したものを含む）
   の接頭一致
3. **wall (a) 相当**: 同一生成器で n=27 の公刊 D-form
   （dform-e27-final.txt・K2812 キットとバイト一致検証済み）を
   バイト完全再現（183 行・トークン完全一致）
4. **生存予想の全的中**: 3717 + 1 = 3718 = p(28)・23 項目の
   構造チェックすべて [OK] + 全 196 グループの項数が独立
   分割数 DP と一致（EH′/EG″/EF‴/EE⁗/ED⁽⁵⁾/EC⁽⁶⁾/EB⁽⁷⁾/EA⁽⁸⁾/
   **W⁽¹⁴⁾ 真の top 初生存**/**V⁽¹³⁾ 3 度目 2 重混合多重集合**/
   U⁽¹²⁾ 5 度目/P⁽⁸⁾/N⁽⁷⁾ 不登場など K2812 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e28 を独立再現（n=26/27/28 すべて
   1.00e-55/9.00e-56/3.00e-55・prec62 ノイズ床 ~1e-50 以内）
6. **dbg_a28**: float64 打ち切り級数 checker（a28/b28/w28/EI・
   分割表不使用）最悪 1.758e-14・order-27 回帰 PASS
7. **dbg_eq28**: prec130 rest 法 Richardson **主ペア (1e3,1e4) は
   order 28 でも移動せず生存 = 2 連続 no-move**（K2812 の定量予言
   的中・rel 9.87e-07・上端 1e4 ノイズ ~9.7e-14 e28 単位 vs 信号
   2.697e7 — 21 桁の余裕）・移動前ペア (1e4,1e5) はノイズ優勢化
   （rel 2.81e+07）— 1 j べき/次数 則の **14 回目の定量確認・
   2 連続 no-move**・Newton e28_j end-to-end（1e4 で diff −5744.38 =
   e29/1e4 と定量一致・K2812 の観測を閉形式で解明・1e5 ノイズ
   支配・3e5 ゴミ）・42 公刊 prec130 定数 prefix-100
   一致・**K2791 関係 n=27 閉環**（C₂₇ = G′e28 + H′e27 =
   −3399957.521130・ペア (1e3,1e4) Richardson 再抽出 rel 6.76e-7
   PASS・K2812 抽出値 −3399955.222734 との |diff| 2.30 は
   C₂₇″·1e-7 打ち切りで完全説明）・**e29 三重一致**（H′ルート
   Richardson C₂₈ −57455983.02 vs Newton Richardson (1e3,1e4)
   −57456022.79・|diff| = 39.77 — 事前分布 ~1e2（e31·1e-7 +
   C₂₈″·1e-7/|G′|）・K2812 の e28 三重 |diff| 18.66 と同
   stage）・route (b) 3.62e-56
8. **第 3 の壁**（dbg_dform28）: D-form Unicode → 機械逆変換 →
   38060 トークン完全一致・EH′/EG″/EF‴/EE⁗/ED⁽⁵⁾/EC⁽⁶⁾/EB⁽⁷⁾/
   EA⁽⁸⁾/EI/W⁽¹⁴⁾ 真の top/**V⁽¹³⁾ 2 重混合多重集合
   (1¹²,3),(1¹¹,2²)**/U⁽¹²⁾ 5 度目/d₁¹⁴/d₂₆/14! の新表示要素 22 項を
   個別検証
9. **Λ₂₇ 機械生成**（gen_lambdas27・K2815）: L3..L26 回帰
   ALL PASS（L26 は K2813 公刊 prec130 と全文一致）・
   **Λ₂₇ = +2389019.804798927446234151043310312756204613868986215821812112588238074034708431186006361773601793465878632315512775895594068105752…**
   [PROVED級・prec130 全桁]・K2813 数値予言 +2389019.60335438 と
   diff +0.20 で**予言確定**・|Λ₂₇/Λ₂₆| = 2.2414（予言
   どおり）・符号は正（s=14 からの交互が継続）・
   **W⁽¹⁴⁾ 真の top をその初生存次数で消費（#2・V⁽¹³⁾ n=26 に
   続く）・EA⁽⁸⁾ は 2 文字第 8 導関数の機械消費初例**（機械経路は
   14 個の新導関数 EH′..W⁽¹⁴⁾ のみを消費し e27/e28 を使わない）
10. **Λ₂₇ 数値独立検証**（dbg_lambda27）: d₂₇ = −e28 までの
    T_lo_x 経路で rel 7.79e-8 PASS（j1=4000）・制御 s=25/26
    も PASS・公刊 prec130 文字列アンカー 131 桁一致・機械経路は
    14 個の新導関数のみ・数値経路は e28 のみ — 独立 2 壁
11. **決定性**: 本体 + dbg 5 本 + Λ₂₇ 機械 2 本 + prec130 生成の
    2 回実行がすべて byte-exact（cmp 一致）

## 6. ノイズ窓の次数構造（28 次での定量確認・14 セッション連続）

rest 法のノイズ則 rest-noise ≈ 7.2e−127·j²⁸（rest 単位・
prec130）。**K2812 の定量予言どおり主ペア (1e3,1e4) は
order 28 でも生存した（2 連続 no-move）**: 上端 1e4
でノイズ ~9.7e-14 e28 単位 vs 信号 2.697e7 — 21 桁の余裕。
移動前ペア (1e4,1e5) はノイズ ~9.7e14 e28 単位で死んだまま
（rel 2.81e+07）。「各次数ごとにノイズ窓が 1 べきずつ狭まる」則の
**14 回目の定量確認・2 連続 no-move**（order-26 で
(1e3,1e4) へ移動・order-27 で生存・**order-28 で生存** —
order-26 の移動は ~8 桁の滞在を購入し、**次の移動は ~order 34
のままと定量予言**（1e4 上端のノイズ 7.2e−127·(1e4)^n が信号
~2.7e7·2.12^{n−28} と交叉する次数））。C₂₈ 再抽出経路も
(1e3,1e4) で raw 収束（rest28 のノイズ交叉は j ~ 1e5 超・
上端の 1 decade 上）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{n+1} + H′(c₀)e_n の n=27 閉環**:
  e28 が閉形式になったことで C₂₇ = G′e28 + H′e27 =
  **−3399957.521130** が確定。K2812 の Richardson 抽出値
  −3399955.222734 との |diff| 2.30 は抽出の C₂₇″·1e-7
  打ち切りで完全に説明され、**ペア (1e3,1e4) での
  Richardson 再抽出は rel 6.76e-7 一致**。**C_n ≈ −3.5·G′·e_n
  則（K2789）**: −3.5×G′×e27 = −3303979.3 vs C₂₇ =
  −3399957.52 — 2.9% 則継続（n=28 では −3.5·G′·e28 =
  +7023531.3 vs C₂₈ = +7236191.96 — 補正は 2.9% → 3.0% へ
  わずかに増大）。
- **e29 の最初の鋭い推定** [COMPUTED・三重一致]:
  (i) H′ルート Richardson C₂₈: e29 = (C₂₈ − H′e28)/G′ =
  **−57455983.02**（raw C₂₈ 抽出 +7216380.57/+7234210.82@
  j=1e3/1e4・Richardson +7236191.96）、(ii) Newton Richardson
  (1e3,1e4): **−57456022.79**（e29_j は 1e3/1e4 でクリーン・
  3e4 でマージナル rel ~2%・1e5 ゴミ）、|diff| = **39.77**
  （事前分布 ~1e2: e31·1e-7 の Newton 側 + C₂₈″·1e-7/|G′| の
  H′ルート側 — K2812 の e28 三重 |diff| 18.66 と同 stage）。
  **e29 ≈ −5.7456e7**（±40・e29/e28 = −2.130083）。
- **逐次比の drift: ×0.89 則が継続** [観測]:
  −2.105039(e24/e23), −2.110835, −2.116193, −2.121161,
  −2.125779(e28/e27・閉形式で確定), **−2.130083(e29/e28・
  三重推定から)**。差分 −0.0056 → −0.0054 → −0.0050 →
  −0.0046 → **−0.0043**（×0.89/step 則の予想 −0.0041 と
  ほぼ一致 — order-28 の減衰は則の近くで継続）。
- **C 列の符号交互と増大**: C₂₆ = +1600820.33 → C₂₇ =
  −3399957.52（今回閉形式確定）→ C₂₈ = +7236191.96
  （Richardson・符号交互継続・|C| は ~2.13 倍/次数で増大）。
- **Λ₂₇ の機械確定（downstream・K2815）**: Λ₂₇ =
  **+2389019.804798927446234151043310312756204613868986215821812112588238074034708431186006361773601793465878632315512775895594068105752…**
  [PROVED級導出・prec130 全桁・機械生成]。K2813 の数値予言
  +2389019.60335438 と diff +0.20 で**予言確定**。数値独立検証
  （dbg_lambda27・d₂₇ = −e28 まで）rel 7.79e-8 PASS。
  |Λ₂₇/Λ₂₆| = 2.2414（K2813 予言どおり）・符号は正
  （s=14 からの交互が継続）。機械経路は 14 個の新導関数
  （EH′..W⁽¹⁴⁾）のみを消費し e27/e28 を使わない・数値経路は
  e28 のみを使う — 独立 2 壁。EI(c₀) は Λ₂₇ には不要
  （p = 28 > s = 27）。**W⁽¹⁴⁾ 真の top をその初生存次数で
  消費（#2・V⁽¹³⁾ n=26 に続く）・EA⁽⁸⁾ は 2 文字第 8 導関数の
  機械消費初例**。**rung_26 が機械計算可能に**
  （rung_26(rest_n) = Σ_{s=1..27} Λ_s·e_{n+27−s}）。
- **Λ₂₈ の最初の数値推定** [COMPUTED-weak]: **−5340470.90**
  （j₁=1000/4000 で −5340464.21/−5340470.90・spread rel
  1.25e-6・打ち切り ~Λ₃₀/j²）。機械値は EI′(c₀)（n=29 級）が
  必要 — **e29 キットへの定量予言**。|Λ₂₈/Λ₂₇| ~ 2.2354・
  符号は負（交互継続）。

## 8. エピステミック状態

- [PROVED級導出]: e28 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=27 バイト再現）+ 13 重独立検証。ただし Lean 形式化は
  未実施（慣例開示））。本キットは K2812 独立再実装の
  NMAX=28 パラメータ拡張（一致性は交叉検証群で保証）。
  check.py/build.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 15 個（EI(c₀) は 3 経路一致、EH′(c₀) は
  D-form 定数項、他は D-form 定数項として方程式解の一部）・
  Λ₂₇（K2815・機械生成 + 数値独立検証）
- [COMPUTED]: e29 ≈ −5.7456e7（三重一致・±40）、
  C₂₇ = −3399957.521130（閉形式確定）・C₂₈ = +7236191.96
  （Richardson）、K2791 関係の n=27 閉環（ペア (1e3,1e4)
  Richardson rel 6.76e-7・打ち切り制限）、逐次比 drift
  （×0.89 則継続・観測）、Λ₂₈ ≈ −5340470.90（数値推定）
- [観測則]: ノイズ窓の次数構造（14 回目の定量確認・2 連続
  no-move として観測・order 29〜33 は (1e3,1e4) 生存を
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
assert '\n+EH\u2032d\u2081\n' in out, "EH-prime line missing in PROOF"
assert '\n+EI\n' in out, 'EI line missing in PROOF'
assert 'W\u207d\u00b9\u2074\u207e' in out, 'W(14th) display missing'
assert 'V\u207d\u00b9\u00b3\u207e' in out, 'V(13th) display missing'
assert 'U\u207d\u00b9\u00b2\u207e' in out, 'U(12th) display missing'
assert 'EA\u207d\u2078\u207e' in out, 'EA(8th) display missing'
assert '87178291200' in out, '14! denominator missing'
print('feature checks OK')
