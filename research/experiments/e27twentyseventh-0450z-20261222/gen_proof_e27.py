#!/usr/bin/env python3
# Assemble PROOF.md for the e27twentyseventh kit: the n=27 D-form
# (dform-e27-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, and the section-1 per-letter group expressions are
# cut mechanically from the same D-form (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e27twentyseventh.py'),
    '/home/user/work/e27kit/e27twentyseventh.py',
    'e27twentyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e27twentyseventh.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e27-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](27), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2086'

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

g1 = ['- G (p=1): r \u2264 1 \u2192 G\u2032d\u2082\u2086\uff08\u672a\u77fb\u30fb\u65b9\u7a0b\u5f0f\u306e\u5de6\u8fba\uff09']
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
assert nterms == 3009, nterms

TEMPLATE = '''# PROOF — 二十七次交差定数 e27 の閉形式（K2812・e27twentyseventh）

## 0. 記号と前提（K2761〜K2811 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₂₆/j²⁶ + O(j⁻²⁷)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e26/j²⁴
  + e27/j²⁵ + O(j⁻²⁶)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₂₆ = −e27。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + O(j⁻²⁸)（明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{k−1}、
  r₂₆ = 2τb²⁵）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{k−1})、
  p₂₇ = τ(b²⁷+2b²⁶)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{k−1}/2)、
  q₂₇ = τ(b²⁷+b²⁶/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{i+j=p} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 8 適用）**: 位置 27 の
  文字は **EH**。
  **n=27 の導関数の初物**: EG′（2 文字素の導関数は EF′ に続く
  6 例目・EG は 26 次）・EF″（2 文字文字の第 2 導関数は EE″ に続く
  4 例目）・EE‴（2 文字文字が第 3 導関数を持つのは EE‴ が初・
  ED‴ に続く 2 例目）・ED⁗・EC⁽⁵⁾・EB⁽⁶⁾・**EA⁽⁷⁾（2 文字文字が
  第 7 導関数を持つ初の例・EA は 20 次）**・E⁽⁸⁾・J⁽⁹⁾・Z⁽¹⁰⁾・
  Y⁽¹¹⁾・X⁽¹²⁾・**W⁽¹³⁾（pre-top #2・W は 14 次・真の top
  W⁽¹⁴⁾ は n = 28 = 2p で初生存 = K2802 一般則の第 4 検証点）**。
  **V⁽¹³⁾ は 2 度目の登場**（真の top・n = 26 = 2p で初生存・
  K2810。**今回の多重集合は (1¹²,2) で (1¹³) ではない** — 0350z
  スモークの予想を実機が訂正した最初の例・top 導関数位置での
  初の混合多重集合）。U⁽¹²⁾ は 4 度目の登場（真の top は
  n = 24 = 2p で初生存・K2806）。
- **本キットは K2810 独立再実装の NMAX=27 拡張**である:
  e26twentysixth.py（K2810・0350z 公刊）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 27・
  LSEQ += EH のみで n=1..27 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/K2806/K2808/K2810 から不変）。
  係數は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 125 公刊定数
  （48 桁接頭・K2810 の 15 新定数を prec130-e26-values.txt から
  機械抽出したものを含む）+ 41 公刊 prec130
  定数（100 桁接頭）+ n=26 D-form バイト完全一致で検証される。

## 1. 次数構造（導関数の生存表・n = 27）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27）。j⁻²⁷ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 27−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻²⁷ 方程式の rest 側項数・機械集計）:
{SURV} = **3009 項**（+ G′d₂₆ で 3010 = p(27)）。
K2810 の n=27 生存予想（EG′d₁・EF″d₁²/2・EE‴d₁³/6・
ED⁗d₁⁴/24・EC⁽⁵⁾d₁⁵/120・EB⁽⁶⁾d₁⁶/720・EA⁽⁷⁾d₁⁷/5040・
E⁽⁸⁾d₁⁸/40320・J⁽⁹⁾d₁⁹/362880・Z⁽¹⁰⁾d₁¹⁰/3628800・
Y⁽¹¹⁾d₁¹¹/39916800・X⁽¹²⁾d₁¹²/479001600・**W⁽¹³⁾d₁¹³/6227020800
（pre-top #2・真の top W⁽¹⁴⁾ は n=28=2p・K2802 一般則第 4 検証点）**
・**V⁽¹³⁾ 2 度目 1 項 (1¹²,2)（(1¹³) ではない・0350z スモーク
訂正）**・U⁽¹²⁾ 4 度目 3 項 (1¹¹,4),(1¹⁰,2,3),(1⁹,2³)・
T⁽¹¹⁾ 6 度目 7 項・S⁽¹⁰⁾ 8 度目 15 項・R⁽⁹⁾ 10 度目 30 項・
Q⁽⁸⁾ 12 度目 52 項（partition of 19 into at most 8 parts）・
EH(c₀) 新文字・P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**
（本体検証 (5) が 22 チェックすべて [OK]・全 182 グループの項数が
独立分割数 DP と一致・K2810 の独立分割 DP と 0350z NMAX=27
スモークが p(27) = 3010 を機械確認済み）。

## 2. j⁻²⁷ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻²⁷ 係数が 0 であることから、
d₂₆ について解く（既知の d₁..d₂₅ と文字定数で線形）。
式は multiset 機械から機械生成（e27twentyseventh.py
gen_dform(27)・転写なし）。**第 3 の壁**（dbg_dform27.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（30186
トークン）を検証済み。2 文字 + 第 2〜第 7 導関数
（EF″・EE‴・ED⁗・EC⁽⁵⁾・EB⁽⁶⁾・**EA⁽⁷⁾・2 文字第 7 導関数は
史上初**）・2 文字素の導関数（EG′）・2 文字素体（EH）・
最高次 d 指数 13（d₁¹³）・D 添字 25（d₂₅ = −e26）・
分母 13! = 6227020800・**V⁽¹³⁾ の混合多重集合 (1¹²,2)
（top 導関数位置での初の混合多重集合）**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₂₆ に関する線形解が **e27 = −d₂₆ =
rest/G′ = −12688810.982460320923061466010170178806941052559303484**
（prec62・60 桁。prec130 全桁値は
outputs/prec130-e27-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係數は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a27.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a27/b27/w27/EH_poly を再合成し、
最悪相対差 6.954e-14 で一致（order-26 回帰も PASS、
公刊 EG(c₀) = −3671.336405699883 再現）。

## 4. c₀ での評価（ラダー解析 n = 2..27）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{n−1} + Σ_{p=2..n} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{n−p}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{n−1} = Σ C_p / G′。
- n = 2..27 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e27 を得る。
  新規は e27 のみ（e4..e26 は公刊値と 48 桁一致）。
- 新定数 14 個（prec130 全桁値は outputs/prec130-e27-values.txt）:
  EH(c₀) = +4823.93923487896262861869062223307335912245893930125014…
  （**新文字・位置 27・b の 27 次多項式・2 文字命名
  規約の第 8 適用**・3 経路一致: 多項式経路・float64
  畳み込み (dbg_a27)・D-form）
  EG′(c₀) = −14779.645511397879077140154279770561320171898151480475…
  （**EF′ に続く 2 文字素の導関数 6 例目・EG は 26 次多項式**）
  EF″(c₀) = +37628.7662074294175086340512599018608628472395621267175…
  （**EE″ に続く 2 文字文字の第 2 導関数 4 例目・EF は 25 次多項式**）
  EE‴(c₀) = −79251.489509958679044697972662015565250899755810376481…
  （**2 文字文字が第 3 導関数を持つのは EE‴ が初・EE は 24 次多項式**）
  ED⁗(c₀) = +135874.594198743510568468808280979427142790831184253001…
  EC⁽⁵⁾(c₀) = −184197.56750902924957915692112888329461027398278375500…
  EB⁽⁶⁾(c₀) = +187664.785054438546867525105385926363789556496792802291…
  EA⁽⁷⁾(c₀) = −129450.52373956510555658831984351848567015572073609590…
  （**2 文字文字が第 7 導関数を持つ初の例・EA は 20 次多項式**）
  E⁽⁸⁾(c₀) = +42462.0719568156333003993397288870333452368418169333141…
  J⁽⁹⁾(c₀) = +15306.6387568496496463971105211096473857103610478943150…
  Z⁽¹⁰⁾(c₀) = −23314.073471770608978576768627253868603168822948019308…
  Y⁽¹¹⁾(c₀) = +9835.53006358511202196015092982209384996555436061027791…
  X⁽¹²⁾(c₀) = −1625.1441556233094139261532392884146152912362339355633…
  W⁽¹³⁾(c₀) = +70.7695219159099926838486253787307631562743676893735908…
  （**pre-top #2・W は 14 次・真の top W⁽¹⁴⁾ は n=28=2p で初生存**
  — 一般則「文字 p の最後の新導関数は n = 2p の top p⁽ᵖ⁾」の
  第 4 検証点・**Λ 機械（K2813）が pre-top をその初生存次数で
  消費する #2（V⁽¹²⁾ n=25 に続く）**）
  再登場: V⁽¹³⁾(c₀) 2 度目 1 項 **(1¹²,2)（(1¹³) ではない・0350z
  スモーク予想を機械が訂正・top 導関数位置での初の混合多重集合**
  （**V の真の top 導関数・n=26=2p で初生存・K2810**）・
  U⁽¹²⁾(c₀) 4 度目 3 項 (1¹¹,4),(1¹⁰,2,3),(1⁹,2³)（**U の真の top
  導関数・n=24=2p で初生存・K2806**）・T⁽¹¹⁾ 6 度目 7 項・
  S⁽¹⁰⁾(c₀) 8 度目 15 項・R⁽⁹⁾ 10 度目 30 項・Q⁽⁸⁾ 12 度目
  52 項。P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2810 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 6 本 ALL PASS）

1. **2 経路文字一致** G..EH（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS
2. **回帰**: 125 公刊定数（K2764〜K2810・γ・δ・e4..e26・
   文字定数全て・G′・c₀・K2810 の 15 新定数を
   prec130-e26-values.txt から 48 桁で機械抽出したものを含む）
   の接頭一致
3. **wall (a) 相当**: 同一生成器で n=26 の公刊 D-form
   （dform-e26-final.txt・K2810 キットとバイト一致検証済み）を
   バイト完全再現（170 行・トークン完全一致）
4. **生存予想の全的中**: 3009 + 1 = 3010 = p(27)・22 項目の
   構造チェックすべて [OK] + 全 182 グループの項数が独立
   分割数 DP と一致（EG′/EF″/EE‴/ED⁗/EC⁽⁵⁾/EB⁽⁶⁾/EA⁽⁷⁾/
   **W⁽¹³⁾ pre-top #2 初生存**/**V⁽¹³⁾ 2 度目 (1¹²,2) スモーク
   訂正**/U⁽¹²⁾ 4 度目/P⁽⁸⁾/N⁽⁷⁾ 不登場など K2810 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e27 を独立再現（n=25/26/27 すべて
   9.00e-56/1.00e-55/9.00e-56・prec62 ノイズ床 ~1e-50 以内）
6. **dbg_a27**: float64 打ち切り級数 checker（a27/b27/w27/EH・
   分割表不使用）最悪 6.954e-14・order-26 回帰 PASS
7. **dbg_eq27**: prec130 rest 法 Richardson **主ペア (1e3,1e4) は
   order 27 で移動せず生存**（K2810 の定量予言的中・rel 9.85e-07・
   order 25 以来初の no-move・**次の移動は ~order 34 と定量予言**
   — order-26 の移動は ~7 桁の滞在を購入）・移動前ペア (1e4,1e5)
   はノイズ優勢化（rel 5.98e+02・noise ~9.7e9 e27 単位 vs 信号
   1.27e7）— 1 j べき/次数 則の **13 回目の定量確認・初の
   no-move**・Newton e27_j end-to-end（1e4 で diff +2697 =
   e28/1e4 と定量一致・K2810 の観測 +2696.78 を閉形式で解明・
   1e5 ノイズ支配・3e5 ゴミ）・41 公刊 prec130 定数 prefix-100
   一致・**K2791 関係 n=26 閉環**（C₂₆ = G′e27 + H′e26 =
   +1600820.331819・ペア (1e3,1e4) Richardson 再抽出 rel 6.74e-7
   PASS・K2810 抽出値 +1600819.252557 との |diff| 1.08 は
   C₂₆″·1e-7 打ち切りで完全説明）・**e28 三重一致**（H′ルート
   Richardson C₂₇ +26973582.20 vs Newton Richardson (1e3,1e4)
   +26973600.86・|diff| = 18.66 — 事前分布 ~1e2（e30·1e-7 +
   C₂₇″·1e-7/|G′|）・K2810 の e27 三重 |diff| 8.77 と同
   stage）・route (b) 1.56e-55
8. **第 3 の壁**（dbg_dform27）: D-form Unicode → 機械逆変換 →
   30186 トークン完全一致・EG′/EF″/EE‴/ED⁗/EC⁽⁵⁾/EB⁽⁶⁾/EA⁽⁷⁾/
   EH/W⁽¹³⁾ pre-top #2/**V⁽¹³⁾ 混合多重集合 (1¹²,2)**/U⁽¹²⁾
   4 度目/d₁¹³/d₂₅/13! の新表示要素 20 項を個別検証
9. **Λ₂₆ 機械生成**（gen_lambdas26・K2813）: L3..L25 回帰
   ALL PASS（L25 は K2811 公刊 prec130 と 131 桁一致）・
   **Λ₂₆ = −1065842.896675273270052316253105163784491513483905223964974323652146841101464340424049296803054803572561490522724534440448212772814…**
   [PROVED級・prec130 全桁]・K2811 数値予言 −1065842.81 と
   diff −0.091 で**予言確定**・|Λ₂₆/Λ₂₅| = 2.2489（予言
   どおり）・符号は負（s=14 からの交互が継続）・
   **W⁽¹³⁾ pre-top 消費 #2・EA⁽⁷⁾ は 2 文字第 7 導関数の
   機械消費初例**（機械経路は 13 個の新導関数 EG′..W⁽¹³⁾ のみを
   消費し e25/e26/e27 を使わない）
10. **Λ₂₆ 数値独立検証**（dbg_lambda26）: d₂₆ = −e27 までの
    T_lo_x 経路で rel 7.82e-8 PASS（j1=4000）・制御 s=24/25
    も PASS・公刊 prec130 文字列アンカー 132 桁一致・機械経路は
    13 個の新導関数のみ・数値経路は e27 のみ — 独立 2 壁
11. **決定性**: 本体 + dbg 5 本 + Λ₂₆ 機械 2 本 + prec130 生成の
    2 回実行がすべて byte-exact（cmp 一致）

## 6. ノイズ窓の次数構造（27 次での定量確認・13 セッション連続）

rest 法のノイズ則 rest-noise ≈ 7.2e−127·j²⁷（rest 単位・
prec130）。**K2810 の定量予言どおり主ペア (1e3,1e4) は
order 27 でも生存した（order 25 以来初の no-move）**: 上端 1e4
でノイズ ~9.7e-18 e27 単位 vs 信号 1.27e7 — 24 桁の余裕。
移動前ペア (1e4,1e5) はノイズ ~9.7e9 e27 単位で死んだまま
（rel 5.98e+02）。「各次数ごとにノイズ窓が 1 べきずつ狭まる」則の
**13 回目の定量確認・初の no-move**（order-24 で
(3e4,3e5)→(1e4,1e5)・order-25 で生存・order-26 で
(1e3,1e4) へ移動・**order-27 で生存** — order-26 の移動は
~7 桁の滞在を購入し、**次の移動は ~order 34 と定量予言**
（1e4 上端のノイズ 7.2e−127·(1e4)^n が信号 ~1e8·10^{n−27}
と交叉する次数））。C₂₇ 再抽出経路も (1e3,1e4) で rel 6.7e-7
（rest27 のノイズ交叉は j ~ 1e5 超・上端の 1 decade 上）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{n+1} + H′(c₀)e_n の n=26 閉環**:
  e27 が閉形式になったことで C₂₆ = G′e27 + H′e26 =
  **+1600820.331819** が確定。K2810 の Richardson 抽出値
  +1600819.252557 との |diff| 1.08 は抽出の C₂₆″·1e-7
  打ち切りで完全に説明され、**ペア (1e3,1e4) での
  Richardson 再抽出は rel 6.74e-7 一致**。**C_n ≈ −3.5·G′·e_n
  則（K2789）**: −3.5×G′×e27 = +3305979.35 vs C₂₇ =
  −3399955.22 — 2.8% 則継続。
- **e28 の最初の鋭い推定** [COMPUTED・三重一致]:
  (i) H′ルート Richardson C₂₇: e28 = (C₂₇ − H′e27)/G′ =
  **+26973582.20**（raw C₂₇ 抽出 −3390658.28/−3399025.53@
  j=1e3/1e4・Richardson −3399955.22）、(ii) Newton Richardson
  (1e3,1e4): **+26973600.86**（e28_j は 1e3/1e4/3e4 でクリーン・
  1e5 ゴミ）、|diff| = **18.66**（事前分布 ~1e2: e30·1e-7 の
  Newton 側 + C₂₇″·1e-7/|G′| の H′ルート側 — K2810 の e27 三重
  |diff| 8.77 と同 stage）。**e28 ≈ +2.6974e7**（±20・
  e28/e27 = −2.125778）。
- **逐次比の drift: ×0.89 則が継続** [観測]:
  −2.099456(e23/e22), −2.105039, −2.110835, −2.116193,
  −2.121161(e27/e26・閉形式で確定), **−2.125778(e28/e27・
  三重推定から)**。差分 −0.0054 → −0.0050 → −0.0050 →
  **−0.0046**（×0.89/step 則の予想 −0.0045 と一致 — order-27 の
  減衰は則の上。order-25 の減衰停止は一過性のまま）。
- **C 列の符号交互と増大**: C₂₅ = −755417.48 → C₂₆ =
  +1600820.33（今回閉形式確定）→ C₂₇ = −3399955.22
  （Richardson・符号交互継続・|C| は ~2.1 倍/次数で増大）。
- **Λ₂₆ の機械確定（downstream・K2813）**: Λ₂₆ =
  **−1065842.896675273270052316253105163784491513483905223964974323652146841101464340424049296803054803572561490522724534440448212772814…**
  [PROVED級導出・prec130 全桁・機械生成]。K2811 の数値予言
  −1065842.81 と diff −0.091 で**予言確定**。数値独立検証
  （dbg_lambda26・d₂₆ = −e27 まで）rel 7.82e-8 PASS。
  |Λ₂₆/Λ₂₅| = 2.2489（K2811 予言どおり）・符号は負
  （s=14 からの交互が継続）。機械経路は 13 個の新導関数
  （EG′..W⁽¹³⁾）のみを消費し e25/e26/e27 を使わない・数値経路は
  e27 のみを使う — 独立 2 壁。EH(c₀) は Λ₂₆ には不要
  （p = 27 > s = 26）。**W⁽¹³⁾ pre-top をその初生存次数で
  消費（#2・V⁽¹²⁾ n=25 に続く）・EA⁽⁷⁾ は 2 文字第 7 導関数の
  機械消費初例**。**rung_25 が機械計算可能に**
  （rung_25(rest_n) = Σ_{s=1..26} Λ_s·e_{n+26−s}）。
- **Λ₂₇ の最初の数値推定** [COMPUTED-weak]: **+2389019.60**
  （j₁=1000/4000 で +2389016.59/+2389019.60・spread rel
  1.26e-6・打ち切り ~Λ₂₉/j²）。機械値は EH′(c₀)（n=28 級）が
  必要 — **e28 キットへの定量予言**。|Λ₂₇/Λ₂₆| ~ 2.2414・
  符号は正（交互継続）。

## 8. エピステミック状態

- [PROVED級導出]: e27 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=26 バイト再現）+ 13 重独立検証。ただし Lean 形式化は
  未実施（慣例開示））。本キットは K2810 独立再実装の
  NMAX=27 パラメータ拡張（一致性は交叉検証群で保証）。
  check.py/build.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 14 個（EH(c₀) は 3 経路一致、EG′(c₀) は
  D-form 定数項、他は D-form 定数項として方程式解の一部）・
  Λ₂₆（K2813・機械生成 + 数値独立検証）
- [COMPUTED]: e28 ≈ +2.6974e7（三重一致・±20）、
  C₂₆ = +1600820.331819（閉形式確定）・C₂₇ = −3399955.222734
  （Richardson）、K2791 関係の n=26 閉環（ペア (1e3,1e4)
  Richardson rel 6.74e-7・打ち切り制限）、逐次比 drift
  （×0.89 則継続・観測）、Λ₂₇ ≈ +2389019.60（数値推定）
- [観測則]: ノイズ窓の次数構造（13 回目の定量確認・初の
  no-move として観測・order 28〜33 は (1e3,1e4) 生存を
  定量予言・次の移動は ~order 34）・C_n 再抽出の移動ペア則
  （raw 列の上からの収束とセットで確立）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv).replace('{DFORM}', dform)
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EG\u2032d\u2081\n' in out, "EG-prime line missing in PROOF"
assert '\n+EH\n' in out, 'EH line missing in PROOF'
assert 'W\u207d\u00b9\u00b3\u207e' in out, 'W(13th) display missing'
assert 'V\u207d\u00b9\u00b3\u207e' in out, 'V(13th) display missing'
assert 'U\u207d\u00b9\u00b2\u207e' in out, 'U(12th) display missing'
assert 'EA\u207d\u2077\u207e' in out, 'EA(7th) display missing'
print('feature checks OK')
