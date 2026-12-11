---
id: K2141
title: 4×m・q=8 の IE 第2レベル相対補正 ε₂(m) はカタログ条件下で有限 m の完全閉形式を持つ
kind: proposition
status: proved
topics: [geometry, rectangles, variants, asymptotics]
aliases: []
date: 2026-12-11
relations:
- type: extends
  target: K2053
  note: 漸近定数と第2項 c_k を有限 m の閉形式に精密化し、T3 表示式の ε/ε_model 相対性を特定（c_k の値は不変）
- type: depends_on
  target: K0317
  note: 8点円カタログ。regime 2（74 ≤ m ≤ 2773）で L/A/B 3型が完全であることを前提
- type: depends_on
  target: K1689
  note: IE 形式化（深さ別分解 rel_terms・δ₁ の行独立性）と analysis.jsonl 実測 181 行を前提
- type: verifies
  target: K1689
  note: rel_terms[2] と ≥1点共有ペア数 P を閉形式から独立再構成し 181 行すべてで一致
artifacts:
- path: research/experiments/four-row-q8-eps2-finite-m-20261211/README.md
  role: experiment-doc
  note: 主張 E1..E4、導出骨格、検証 V1..V5、範囲と限界
- path: research/experiments/four-row-q8-eps2-finite-m-20261211/scripts/eps2_closed_form.js
  role: verifier
  note: 181 行検証（P・δ₂/C(m,7)⁴ の閉形式再構成、最大相対偏差 4.4e-16）
- path: research/experiments/four-row-q8-eps2-finite-m-20261211/scripts/eps2_asymptotic.js
  role: verifier
  note: BigInt 有理級数による Laurent 係数の厳密導出と m=10⁶..10⁸ 交差検証
- path: research/experiments/four-row-q8-eps2-finite-m-20261211/scripts/eps2_boundary_check.js
  role: verifier
  note: m=1500/2772/2773 カタログ直接全ペア列挙（約7,620万ペア）で計数と3点以上共有ゼロを確認
- path: research/experiments/four-row-q8-eps2-finite-m-20261211/output/eps2_verification_summary.json
  role: data
  note: 検証 V1..V5 の結果・Laurent 係数・境界値。181行の全検証データはスクリプトで再生成
---

# 4×m・q=8 の IE 第2レベル相対補正 ε₂(m) はカタログ条件下で有限 m の完全閉形式を持つ

K2053 は ε(m) の漸近定数と第2項 c_k を決定したが、有限 m の値は F 表（m ≤ 500）
に依存していた。本項目は IE 第2レベル（ペア項）で決まる部分
ε₂(m) = −δ₂/δ₁ を、1共有対計数の正部付き閉形式（新規）により
regime 2 全域（74 ≤ m ≤ 2773、正部により m = 73 を含む）で
有限 m の完全閉形式として決定する。2共有対計数 c₁₄ = K(m) は K2053 T1 と同一。

## 命題

記法: [x]₊ = max(0,x)、N = 3m−149（m ≥ 73）、u-vector は 2 円が行 r で
覆う相異なる点数（2共有対 Σu=14、1共有対 Σu=15、分離対 Σu=16）。

**E1（1共有対計数）**。
c₁₅(m) = 24[m−73]₊+4[m−74]₊+4[m−75]₊+2[m−108]₊+2[m−124]₊+2[m−136]₊+2[m−146]₊。
2共有対 c₁₄ = [m−4]₊+[m−6]₊+2[m−79]₊+2[m−92]₊+2[m−127]₊+2[m−130]₊（K2053 T1）、
分離対 c₁₆ = C(N,2)−c₁₄−c₁₅。

**E2（ε₂ 閉形式）**。
ε₂(m) = −[c₁₄R₁₄+c₁₅R₁₅+c₁₆R₁₆]/N、
R₁₄ = 10⁴/((m−2)⁴(m−3)²)、R₁₅ = 4·10⁴/((m−2)⁴(m−3)³)、
R₁₆ = 1.6·10⁵/((m−2)⁴(m−3)⁴)。
各 R は per-pair IE 因子（u-vector 依存、行独立性から
Π_r C(m−u_r,7−u_r)/C(m,7)）と δ₁ = N·C(m−2,5)⁴ の比の厳密簡約。
完全 ε との関係: ε = ε₂ + O(m⁻⁸)。
境界値: ε₂(2773) = −7.329239679162×10⁻¹⁷（ε₂·m⁶ = −33,324.078）。

**E3（ε₂·m⁶ の厳密 Laurent 係数）**。
ε₂·m⁶ = −(10⁵/3)(1 + (4/15)/m − (126727/45)/m² − (21473432/135)/m³ + O(m⁻⁴))
（線形領域 m ≥ 147）。1/m 係数 4/15 は ε₃ = O(m⁻⁸) のため
完全 ε·m⁶ の 1/m 係数とも一致する。m⁻²・m⁻³ 係数は ε₂ のみの係数。

**E4（K2053 T3 の表示式明確化）**。
T3 の「ε = −C_k·m⁻⁶(1+c_k/m+O(m⁻²))」における c_k は ε/ε_model の相対係数
（ε_model = −K(m)B(m)/N(m)）であり、ε·m⁶ の 1/m 係数ではない。
真の 1/m 係数（k=2）は a = 4/15 で、c₂ = 116/5 = a + 344/15
（344/15 は ε_model·m⁶ 内部の 1/m 係数 −344/15 の符号反転）。
K2053 の公表軌道 ε·m⁶(500) = −32,928.6 は 4/15 側と整合し、
T3 を文字通り読んだ予測 −34,880 と矛盾する。c_k の値と V6/V7 検証は不変。

## 対象範囲

K0317 カタログ条件下の regime 2（74 ≤ m ≤ 2773、正部により m = 73 を含む）。
m ≥ 2774（regime 3、第4族）は型対分析をやり直す必要があり対象外。
m ≤ 72 は N = m−3 に置き換えれば同じ正部式が適用できる。

## 現在の根拠

- 導出: 型対ごとの共有条件 |ΔS| ∈ {|w_r−w'_r|, w_r+w'_r} の値集合分析
  （LL/AB は2行同時命中で2共有、AL/BL/AA/BB は行ごと互いに素で最大1共有、
  三重交差なしで3点以上共有ゼロ）と区間交差の格点計数。
  per-pair 因子は行独立性から厳密、δ₁ = N·[42/(m(m−1))]⁴ は恒等式。
- V1: K1689 実測 181 行（m=73..500）で P = c₁₄+c₁₅ が 181/181 一致、
  δ₂/C(m,7)⁴ vs rel_terms[2] の最大相対偏差 4.44×10⁻¹⁶。
- V2: m=1500/2772/2773 でカタログ直接全ペア列挙（約7,620万ペア）し
  c₁₄/c₁₅/c₁₆ 完全一致、3点以上共有ゼロ。
- V3: Laurent 係数を BigInt 有理級数で厳密導出し、m=10⁶..10⁸ の
  直接評価との差が O(m⁻⁴)（m⁴·diff → −7.84×10⁶）であることを確認。
- V4: c₁₅(500) = 16,624 = 6,826+6,826+1,486+1,486 が K2053 V3 の
  m=500 直接列挙分解と一致。
- V5: c₂ = a + 344/15 = 116/5 を厳密確認（−433/5 + 149/3 + 14 = −344/15）。

## 限界

- K0317 分類の完全性（regime 2 で3型のみ）に条件付き。
- ε₂ は第2レベルのみ。E3 の b・e3 は完全 ε·m⁶ の係数ではない
  （第3レベルが m⁻² 項に寄与）。
- regime 3..6 への拡張（c₁₅ の型対分析のやり直し）は未着手。

## 慣例開示

verdicts 不消費。check.py/build.py 未実行（repo checkout なし）。
11×11 空盤は UNKNOWN のまま。
