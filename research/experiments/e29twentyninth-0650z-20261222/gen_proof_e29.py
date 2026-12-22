#!/usr/bin/env python3
# Assemble PROOF.md for the e29twentyninth kit: the n=29 D-form
# (dform-e29-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, and the section-4 new
# constants are injected MECHANICALLY from outputs/prec130-e29-values.txt
# (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e29twentyninth.py'),
    '/home/user/work/e29kit/e29twentyninth.py',
    'e29twentyninth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e29twentyninth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e29-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](29), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2088'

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

g1 = ['- G (p=1): r \u2264 1 \u2192 G\u2032d\u2082\u2088\uff08\u672a\u77fb\u30fb\u65b9\u7a0b\u5f0f\u306e\u5de6\u8fba\uff09']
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
assert nterms == 4564, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e29-values.txt')):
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
    ('EJ(c0)', 'EJ(c\u2080)',
     '**\u65b0\u6587\u5b57\u30fb\u4f4d\u7f6e 29\u30fb29 \u6b21\u591a\u9805\u5f0f\u30fb2 \u6587\u5b57\u547d\u540d'
     '\u898f\u7d04\u306e\u7b2c 10 \u9069\u7528**\u30fb3 \u7d4c\u8def\u4e00\u81f4: \u591a\u9805\u5f0f\u7d4c\u8def\u30fb'
     'float64 \u7573\u307f\u8fbc\u307f (dbg_a29)\u30fbD-form'),
    ("EI'(c0)", "EI\u2032(c\u2080)",
     '**EH\u2032 \u306b\u7d9a\u304f 2 \u6587\u5b57\u7d20\u306e\u5c0e\u95a2\u6570 8 \u4f8b\u76ee\u30fb'
     'EI \u306f 28 \u6b21\u591a\u9805\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ("EH''(c0)", "EH\u2033(c\u2080)",
     '**EG\u2033 \u306b\u7d9a\u304f 2 \u6587\u5b57\u6587\u5b57\u306e\u7b2c 2 \u5c0e\u95a2\u6570 6 \u4f8b\u76ee'
     '\u30fbEH \u306f 27 \u6b21\u591a\u9805\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EG3rd(c0)', 'EG\u2024(c\u2080)',
     '**EF\u2024 \u306b\u7d9a\u304f 2 \u6587\u5b57\u6587\u5b57\u304c\u7b2c 3 \u5c0e\u95a2\u6570\u3092\u6301\u3064'
     ' 3 \u4f8b\u76ee\u30fbEG \u306f 26 \u6b21\u591a\u9805\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EF4th(c0)', 'EF\u2057(c\u2080)',
     '**EE\u2057 \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 4 \u5c0e\u95a2\u6570 3 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EE5th(c0)', 'EE\u207d\u2075\u207e(c\u2080)',
     '**ED\u207d\u2075\u207e \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 5 \u5c0e\u95a2\u6570 3 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('ED6th(c0)', 'ED\u207d\u2076\u207e(c\u2080)',
     '**EC\u207d\u2076\u207e \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 6 \u5c0e\u95a2\u6570 3 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EC7th(c0)', 'EC\u207d\u2077\u207e(c\u2080)',
     '**EB\u207d\u2077\u207e \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 7 \u5c0e\u95a2\u6570 3 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EB8th(c0)', 'EB\u207d\u2078\u207e(c\u2080)',
     '**EA\u207d\u2078\u207e \u306b\u7d9a\u304f 2 \u6587\u5b57\u7b2c 8 \u5c0e\u95a2\u6570 2 \u4f8b\u76ee\u3001\u4eca\u56de\u521d\u751f\u5b58**'),
    ('EA9th(c0)', 'EA\u207d\u2079\u207e(c\u2080)',
     '**2 \u6587\u5b57\u6587\u5b57\u304c\u7b2c 9 \u5c0e\u95a2\u6570\u3092\u6301\u3064\u521d\u306e\u4f8b\u30fb'
     'EA \u306f 20 \u6b21\u591a\u9805\u5f0f\u30fb\u30ab\u30c3\u30b3\u4ed8\u304d\u8868\u8a18\u306e 2 \u6587\u5b57'
     '\u968e\u6bb5\u304c EA\u207d\u2078\u207e \u3092\u8d8a\u3048\u62e1\u5f35\u7d99\u7d9a**'),
    ('E10th(c0)', 'E\u207d\u00b9\u2070\u207e(c\u2080)', 'E \u306f 19 \u6b21\u591a\u9805\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('J11th(c0)', 'J\u207d\u00b9\u00b9\u207e(c\u2080)', 'J \u306f 18 \u6b21\u591a\u9805\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('Z12th(c0)', 'Z\u207d\u00b9\u00b2\u207e(c\u2080)', 'Z \u306f 17 \u6b21\u591a\u9805\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('Y13th(c0)', 'Y\u207d\u00b9\u00b3\u207e(c\u2080)', 'Y \u306f 16 \u6b21\u591a\u9805\u5f0f\u3001\u4eca\u56de\u521d\u751f\u5b58'),
    ('X14th(c0)', 'X\u207d\u00b9\u2074\u207e(c\u2080)',
     '**X \u306e pre-top \u5c0e\u95a2\u6570 #3\uff08X \u306f 15 \u6b21\u591a\u9805\u5f0f\uff09\u30fb'
     '\u771f\u306e top X\u207d\u00b9\u2075\u207e \u306f n = 30 = 2p \u3067\u521d\u751f\u5b58 = K2802 '
     '\u4e00\u822c\u5247\u306e\u7b2c 5 \u691c\u8a3c\u70b9\uff08\u6b21\u30ad\u30c3\u30c8\u3078\uff09\u30fb'
     '\u5206\u6bcd 14! = 87178291200\u30fb\u4eca\u56de\u521d\u751f\u5b58\u3067 D-form \u306b'
     '\u73fe\u308c\u308b**'),
]
newc_block = []
for key, disp, note in NEWC_LINES:
    newc_block.append(f'  {disp} = {cval(key)}')
    newc_block.append(f'  \uff08{note}\uff09')
newc_block = '\n'.join(newc_block)

TEMPLATE = '''# PROOF — 二十九次交差定数 e29 の閉形式（K2816・e29twentyninth）

## 0. 記号と前提（K2761〜K2815 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₂₈/j²⁸ + O(j⁻²⁹)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e28/j²⁶
  + e29/j²⁷ + O(j⁻²⁸)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₂₈ = −e29。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + O(j⁻³⁰)（明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{k−1}、
  r₂₈ = 2τb²⁷）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{k−1})、
  p₂₉ = τ(b²⁹+2b²⁸)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{k−1}/2)、
  q₂₉ = τ(b²⁹+b²⁸/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{i+j=p} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 10 適用）**: 位置 29 の
  文字は **EJ**。
  **n=29 の導関数の初物**: EI′（2 文字素の導関数は EH′ に続く
  8 例目・EI は 28 次）・EH″（2 文字文字の第 2 導関数は EG″ に続く
  6 例目）・EG‴（第 3 導関数 3 例目）・EF⁗（第 4 導関数 3 例目）・
  EE⁽⁵⁾（第 5 導関数 3 例目）・ED⁽⁶⁾（第 6 導関数 3 例目）・
  EC⁽⁷⁾（第 7 導関数 3 例目）・EB⁽⁸⁾（第 8 導関数 2 例目）・
  **EA⁽⁹⁾（2 文字文字が第 9 導関数を持つ初の例・EA は 20 次・
  カッコ付き表記の 2 文字階段が EA⁽⁸⁾ を越え拡張継続）**・
  E⁽¹⁰⁾・J⁽¹¹⁾・Z⁽¹²⁾・Y⁽¹³⁾・**X⁽¹⁴⁾（X の pre-top #3・
  X は 15 次・真の top X⁽¹⁵⁾ は n = 30 = 2p で初生存 = K2802
  一般則の第 5 検証点・次キットへ・分母 14! = 87178291200）**。
  **W⁽¹⁴⁾ は 2 度目の登場・1 項 (1¹³,2)（TRUE TOP 導関数位置が
  混合多重集合を持つ初の例・W の真の top は n=28=2p で初生存・
  K2802）**。**V⁽¹³⁾ は 4 度目の登場・3 項
  (1¹²,4),(1¹¹,2,3),(1¹⁰,2³)（top 導関数位置が 3 つの異なる混合
  多重集合を持つ初の例・V の真の top は n=26=2p・K2810）**。
  U⁽¹²⁾ は 6 度目の登場 7 項（真の top は n = 24 = 2p で初生存・
  K2806）。
- **本キットは K2814 独立再実装の NMAX=29 拡張**である:
  e28twentyeighth.py（K2814・0550z 公刊）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 29・
  LSEQ += EJ のみで n=1..29 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/K2806/K2808/K2810/
  K2812/K2814 から不変）。
  係數は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 156 公刊定数
  （48〜50 桁接頭・K2814 の 15 新定数を prec130-e28-values.txt から
  機械抽出したものを含む）+ 44 公刊 prec130
  定数（100 桁接頭）+ n=28 D-form バイト完全一致で検証される。

## 1. 次数構造（導関数の生存表・n = 29）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29）。
j⁻²⁹ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 29−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻²⁹ 方程式の rest 側項数・機械集計）:
{SURV} = **4564 項**（+ G′d₂₈ で 4565 = p(29)）。
K2814 の n=29 生存予想（EI′d₁・EH″d₁²/2・EG‴d₁³/6・
EF⁗d₁⁴/24・EE⁽⁵⁾d₁⁵/120・ED⁽⁶⁾d₁⁶/720・EC⁽⁷⁾d₁⁷/5040・
EB⁽⁸⁾d₁⁸/40320・EA⁽⁹⁾d₁⁹/362880・E⁽¹⁰⁾d₁¹⁰/3628800・
J⁽¹¹⁾d₁¹¹/39916800・Z⁽¹²⁾d₁¹²/479001600・Y⁽¹³⁾d₁¹³/6227020800・
**X⁽¹⁴⁾d₁¹⁴/87178291200（pre-top #3・真の top X⁽¹⁵⁾ は
n=30=2p・次キットへ）**・**W⁽¹⁴⁾ 2 度目 1 項 (1¹³,2)（TRUE TOP
導関数位置が混合多重集合を持つ初の例）**・**V⁽¹³⁾ 4 度目 3 項
(1¹²,4),(1¹¹,2,3),(1¹⁰,2³)（top 導関数位置が 3 つの異なる混合
多重集合を持つ初の例）**・U⁽¹²⁾ 6 度目 7 項
(1¹¹,6),(1¹⁰,2,5),(1¹⁰,3,4),(1⁹,2,2,4),(1⁹,2,3,3),(1⁸,2,2,2,3),
(1⁷,2⁴)・T⁽¹¹⁾ 8 度目 15 項・S⁽¹⁰⁾ 10 度目 30 項・R⁽⁹⁾ 12 度目
54 項・Q⁽⁸⁾ 14 度目 89 項（partition of 21 into exactly 8 parts）・
EJ(c₀) 新文字・P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が
24 チェックすべて [OK]・全 210 グループの項数が独立分割数 DP と
一致・p(29) = 4565 を機械確認済み。
**手計算チェックリストの R⁽⁹⁾ = 56・Q⁽⁸⁾ = 101 は誤りで
機械が 54・89 に訂正**（p(11)/p(13) ショートカットが
exactly-r 部分の at-most-r キャップを無視していた・0350z の
V⁽¹³⁾ 訂正と同種・機械集計が権威）。

## 2. j⁻²⁹ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻²⁹ 係数が 0 であることから、
d₂₈ について解く（既知の d₁..d₂₇ と文字定数で線形）。
式は multiset 機械から機械生成（e29twentyninth.py
gen_dform(29)・転写なし）。**第 3 の壁**（dbg_dform29.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（47672
トークン）を検証済み。2 文字 + 第 2〜第 9 導関数
（EH″・EG‴・EF⁗・EE⁽⁵⁾・ED⁽⁶⁾・EC⁽⁷⁾・EB⁽⁸⁾・**EA⁽⁹⁾・2 文字
第 9 導関数は史上初**）・2 文字素の導関数（EI′）・2 文字素体
（EJ）・最高次 d 指数 14（d₁¹⁴）・D 添字 27（d₂₇ = −e28）・
分母 14! = 87178291200・**W⁽¹⁴⁾ 2 度目の混合多重集合
(1¹³,2)（TRUE TOP 導関数位置で混合が並ぶ初の例）**・
**V⁽¹³⁾ 4 度目の 3 重混合多重集合
(1¹²,4),(1¹¹,2,3),(1¹⁰,2³)（top 導関数位置で 3 つの異なる混合
多重集合が並ぶ初の例）**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₂₈ に関する線形解が **e29 = −d₂₈ =
rest/G′ = −57456048.942247047221151156600329442883485623582120237**
（prec62・60 桁。prec130 全桁値は
outputs/prec130-e29-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係數は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a29.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a29/b29/w29/EJ_poly を再合成し、
最悪相対差 5.342e-15 で一致（order-28 回帰も PASS・
a28/b28/w28/EI を B0 で再検査・K2814 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..29）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{n−1} + Σ_{p=2..n} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{n−p}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{n−1} = Σ C_p / G′。
- n = 2..29 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e29 を得る。
  新規は e29 のみ（e4..e28 は公刊値と 48 桁一致）。
- 新定数 15 個（prec130 全桁値は outputs/prec130-e29-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: W⁽¹⁴⁾(c₀) 2 度目 1 項 **(1¹³,2)（TRUE TOP 導関数位置が
  混合多重集合を持つ初の例**（**W の真の top 導関数・
  n=28=2p で初生存・K2802**）・V⁽¹³⁾(c₀) 4 度目 3 項
  (1¹²,4),(1¹¹,2,3),(1¹⁰,2³)（**top 導関数位置が 3 つの異なる混合
  多重集合を持つ初の例・V の真の top は n=26=2p で初生存・
  K2810**）・U⁽¹²⁾(c₀) 6 度目 7 項（**U の真の top
  導関数・n=24=2p で初生存・K2806**）・T⁽¹¹⁾ 8 度目 15 項・
  S⁽¹⁰⁾ 10 度目 30 項・R⁽⁹⁾ 12 度目 54 項・Q⁽⁸⁾ 14 度目
  89 項。P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2814 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 3 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..EJ（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS
2. **回帰**: 156 公刊定数（K2764〜K2814・γ・δ・e4..e28・
   文字定数全て・G′・c₀・K2814 の 15 新定数を
   prec130-e28-values.txt から 48 桁で機械抽出したものを含む）
   の接頭一致
3. **wall (a) 相当**: 同一生成器で n=28 の公刊 D-form
   （dform-e28-final.txt・K2814 キットとバイト一致検証済み）を
   バイト完全再現（197 行・トークン完全一致）
4. **生存予想の全的中**: 4564 + 1 = 4565 = p(29)・24 項目の
   構造チェックすべて [OK] + 全 210 グループの項数が独立
   分割数 DP と一致（EI′/EH″/EG‴/EF⁗/EE⁽⁵⁾/ED⁽⁶⁾/EC⁽⁷⁾/EB⁽⁸⁾/
   **EA⁽⁹⁾ 2 文字第 9 導関数史上初**/**X⁽¹⁴⁾ pre-top #3**/
   **W⁽¹⁴⁾ 2 度目 TRUE TOP 混合 (1¹³,2)**/**V⁽¹³⁾ 4 度目 3 重混合
   (1¹²,4),(1¹¹,2,3),(1¹⁰,2³)**/U⁽¹²⁾ 6 度目/P⁽⁸⁾/N⁽⁷⁾ 不登場など
   K2814 予想の機械検証・**R⁽⁹⁾ = 54・Q⁽⁸⁾ = 89 は手計算
   チェックリスト 56/101 を機械訂正**）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e29 を独立再現（n=27/28/29 すべて
   9.00e-56/3.00e-55/1.80e-54・prec62 ノイズ床 ~1e-51 以内）
6. **dbg_a29**: float64 打ち切り級数 checker（a29/b29/w29/EJ・
   分割表不使用）最悪 5.342e-15・order-28 回帰 PASS
7. **dbg_eq29**: prec130 rest 法 Richardson **主ペア (1e3,1e4) は
   order 29 でも移動せず生存 = 3 連続 no-move**（K2814 の定量予言
   的中・rel 9.89e-07・上端 1e4 ノイズ ~9.7e-10 e29 単位 vs 信号
   5.746e7 — 17 桁の余裕）・移動前ペア (1e4,1e5) はノイズ優勢化
   （rel 1.32e+12）— 1 j べき/次数 則の **15 回目の定量確認・
   3 連続 no-move**・Newton e29_j end-to-end（1e4 で diff +1.226e4 =
   e30/1e4 と定量一致・K2814 の観測 +12259.10 を閉形式で解明・
   1e5 ノイズ支配）・44 公刊 prec130 定数 prefix-100
   一致・**K2791 関係 n=28 閉環**（C₂₈ = G′e29 + H′e28 =
   +7236196.863750・ペア (1e3,1e4) rest28 再抽出 rel 6.78e-7
   PASS・K2814 抽出値 +7236191.959743 との |diff| 4.90 は
   C₂₈″·1e-7 打ち切りで完全説明）・**e30 三重一致**（H′ルート
   Richardson C₂₉ → e30 = +122617061.20 vs Newton Richardson
   (1e3,1e4) +122617146.10・|diff| = 84.89 — 事前分布 ~1e3（e32·1e-7 +
   C₂₉″·1e-7/|G′|）・K2814 の e29 三重 |diff| 39.77 と同
   stage）・route (b) 3.27e-55
8. **第 3 の壁**（dbg_dform29）: D-form Unicode → 機械逆変換 →
   47672 トークン完全一致・EI′/EH″/EG‴/EF⁗/EE⁽⁵⁾/ED⁽⁶⁾/EC⁽⁷⁾/
   EB⁽⁸⁾/EA⁽⁹⁾/EJ/X⁽¹⁴⁾ pre-top #3/**W⁽¹⁴⁾ 2 度目 TRUE TOP 混合
   (1¹³,2)**/**V⁽¹³⁾ 4 度目 3 重混合 (1¹²,4),(1¹¹,2,3),(1¹⁰,2³)**/
   U⁽¹²⁾ 6 度目/d₁¹⁴/d₂₇/14! の新表示要素 24 項を
   個別検証
9. **Λ₂₈ 機械生成**（gen_lambdas28・K2817）: L3..L27 回帰
   ALL PASS（L27 は K2815 公刊 prec130 と全文一致）・
   **Λ₂₈ = −5340471.351029218646042996791322605554134002391927758338552562077100909525312549984038848610014193568402946418112005701383626534036…**
   [PROVED級・prec130 全桁]・K2815 数値予言 −5340470.90 と
   diff −0.45 で**予言確定**・|Λ₂₈/Λ₂₇| = 2.2354（K2815 予言
   どおり）・符号は負（s=14 からの交互が継続）・
   **W⁽¹⁴⁾ TRUE TOP が非初生存次数で消費される初例（2 度目・
   n=28 初生存に対し s=28 で消費）・EA⁽⁹⁾ は 2 文字第 9 導関数の
   機械消費初例**（機械経路は 14 個の新導関数 EI′..X⁽¹⁴⁾ のみを
   消費し e28/e29 を使わない・EJ(c₀) は p = 29 > s = 28 で不要・
   積は重み 26 → e27 まで）
10. **Λ₂₈ 数値独立検証**（dbg_lambda28）: d₂₈ = −e29 までの
    T_lo_x 経路で rel 7.75e-8 PASS（j1=4000）・制御 s=26/27
    も PASS・機械経路は 14 個の新導関数のみ・数値経路は e29 のみ —
    独立 2 壁・**bonus: Λ₂₉ ≈ +11912133.44**（weak・spread rel
    1.24e-6・e30 キットへの定量予言・機械値には EJ′(c₀) = n=30
    級が必要）
11. **決定性**: 本体 + dbg 3 本 + Λ 機械 2 本 + prec130 生成の
    2 回実行がすべて byte-exact（cmp 一致）

## 6. ノイズ窓の次数構造（29 次での定量確認・15 セッション連続）

rest 法のノイズ則 rest-noise ≈ 7.2e−127·j²⁹（rest 単位・
prec130）。**K2814 の定量予言どおり主ペア (1e3,1e4) は
order 29 でも生存した（3 連続 no-move）**: 上端 1e4
でノイズ ~9.7e-10 e29 単位 vs 信号 5.746e7 — 17 桁の余裕。
移動前ペア (1e4,1e5) はノイズ ~9.7e19 e29 単位で死んだまま
（rel 1.32e+12）。「各次数ごとにノイズ窓が 1 べきずつ狭まる」則の
**15 回目の定量確認・3 連続 no-move**（order-26 で
(1e3,1e4) へ移動・order-27/28/29 で生存 —
order-26 の移動は ~8 桁の滞在を購入し、**次の移動は ~order 34
のままと定量予言**（1e4 上端のノイズ 7.2e−127·(1e4)^n が信号
~5.7e7·2.13^{n−29} と交叉する次数））。C₂₉ 再抽出経路も
(1e3,1e4) で raw 収束（rest29 のノイズ交叉は j ~ 1e5 超・
上端の 1 decade 上）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{n+1} + H′(c₀)e_n の n=28 閉環**:
  e29 が閉形式になったことで C₂₈ = G′e29 + H′e28 =
  **+7236196.863750** が確定。K2814 の Richardson 抽出値
  +7236191.959743 との |diff| 4.90 は抽出の C₂₈″·1e-7
  打ち切りで完全に説明され、**ペア (1e3,1e4) での
  rest28 再抽出は rel 6.78e-7 一致**。**C_n ≈ −3.5·G′·e_n
  則（K2789）**: −3.5×G′×e29 = −14960708.25 vs C₂₉ =
  −15430880.08 — 3.1% 則継続（n=28 では +7023531.3 vs
  C₂₈ = +7236196.86 — 補正は 2.9% → 3.0% → 3.1% へ
  単調増大）。
- **e30 の最初の鋭い推定** [COMPUTED・三重一致]:
  (i) H′ルート Richardson C₂₉: e30 = (C₂₉ − H′e29)/G′ =
  **+122617061.20**（raw C₂₉ 抽出 −15388584.18/−15426650.49@
  j=1e3/1e4・Richardson −15430880.08）、(ii) Newton Richardson
  (1e3,1e4): **+122617146.10**（e30_j は 1e3/1e4 でクリーン・
  3e4 でノイズデッド rel ~10・1e5 ゴミ）、|diff| = **84.89**
  （事前分布 ~1e3: e32·1e-7 の Newton 側 + C₂₉″·1e-7/|G′| の
  H′ルート側 — K2814 の e29 三重 |diff| 39.77 と同 stage）。
  **e30 ≈ +1.226e8**（±85・e30/e29 = −2.134103）。
- **逐次比の drift: ×0.89 則が継続** [観測]:
  −2.110835(e25/e24), −2.116193, −2.121161, −2.125779,
  −2.130084(e29/e28・閉形式で確定), **−2.134103(e30/e29・
  三重推定から)**。差分 −0.0054 → −0.0050 → −0.0046 →
  −0.0043 → **−0.0040**（×0.89/step 則の予想 −0.0038 の
  近く — order-29/30 の減衰は則の近くで継続）。
- **C 列の符号交互と増大**: C₂₇ = −3399957.52 → C₂₈ =
  +7236196.86（今回閉形式確定）→ C₂₉ = −15430880.08
  （Richardson・符号交互継続・|C| は ~2.13 倍/次数で増大）。
- **Λ₂₈ の機械確定（downstream・K2817）**: Λ₂₈ =
  **−5340471.351029218646042996791322605554134002391927758338552562077100909525312549984038848610014193568402946418112005701383626534036…**
  [PROVED級導出・prec130 全桁・機械生成]。K2815 の数値予言
  −5340470.90 と diff −0.45 で**予言確定**。数値独立検証
  （dbg_lambda28・d₂₈ = −e29 まで）rel 7.75e-8 PASS。
  |Λ₂₈/Λ₂₇| = 2.2354（K2815 予言どおり）・符号は負
  （s=14 からの交互が継続）。機械経路は 14 個の新導関数
  （EI′..X⁽¹⁴⁾）のみを消費し e28/e29 を使わない・数値経路は
  e29 のみを使う — 独立 2 壁。EJ(c₀) は Λ₂₈ には不要
  （p = 29 > s = 28・積は重み 26 → e27 まで）。**W⁽¹⁴⁾ TRUE TOP
  が非初生存次数で消費される初例（2 度目の登場・s=28）・
  EA⁽⁹⁾ は 2 文字第 9 導関数の機械消費初例**。**rung_28 が機械
  計算可能に**（rung(rest_n) = Σ_{s=1..28} Λ_s·e_{n+28−s}）。
- **Λ₂₉ の最初の数値推定** [COMPUTED-weak]: **+11912133.44**
  （j₁=1000/4000 で +11912118.61/+11912133.44・spread rel
  1.24e-6・打ち切り ~Λ₃₁/j²）。機械値は EJ′(c₀)（n=30 級）が
  必要 — **e30 キットへの定量予言**。|Λ₂₉/Λ₂₈| ~ 2.2305・
  符号は正（交互継続）。

## 8. エピステミック状態

- [PROVED級導出]: e29 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=28 バイト再現）+ 11 重独立検証。ただし Lean 形式化は
  未実施（慣例開示））。本キットは K2814 独立再実装の
  NMAX=29 パラメータ拡張（一致性は交叉検証群で保証）。
  check.py/build.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 15 個（EJ(c₀) は 3 経路一致、EI′(c₀) は
  D-form 定数項、他は D-form 定数項として方程式解の一部）・
  Λ₂₈（K2817・機械生成 + 数値独立検証）
- [COMPUTED]: e30 ≈ +1.226e8（三重一致・±85）、
  C₂₈ = +7236196.863750（閉形式確定）・C₂₉ = −15430880.08
  （Richardson）、K2791 関係の n=28 閉環（ペア (1e3,1e4)
  rest28 再抽出 rel 6.78e-7・打ち切り制限）、逐次比 drift
  （×0.89 則継続・観測）、Λ₂₉ ≈ +11912133.44（数値推定）
- [観測則]: ノイズ窓の次数構造（15 回目の定量確認・3 連続
  no-move として観測・order 30〜33 は (1e3,1e4) 生存を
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
assert '\n+EI\u2032d\u2081\n' in out, "EI-prime line missing in PROOF"
assert '\n+EJ\n' in out, 'EJ line missing in PROOF'
assert 'X\u207d\u00b9\u2074\u207e' in out, 'X(14th) display missing'
assert 'W\u207d\u00b9\u2074\u207e' in out, 'W(14th) display missing'
assert 'V\u207d\u00b9\u00b3\u207e' in out, 'V(13th) display missing'
assert 'U\u207d\u00b9\u00b2\u207e' in out, 'U(12th) display missing'
assert 'EA\u207d\u2079\u207e' in out, 'EA(9th) display missing'
assert '87178291200' in out, '14! denominator missing'
print('feature checks OK')
