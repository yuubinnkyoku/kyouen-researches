---
id: K8091
title: CAPS below-Φ(3) 全クラスティアの決定 — 定理M2 (max{M, Φ(3)−ρ₃})・補題I (B₁(0)−Φ(3) 閉形式)・補題I2 (d=1侵入マップ: t≥7 or (t=6,w≥4)、全称手証明)・勝者判定式 ρ₃<δ (K8086 クロス除数問題の m=2 行完了)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8067
  note: below-Φ(3) の d≥2 側ティア M = max{L, B(2,2)} (定理BT) をそのまま使用し、残る d=1 側を供給して全クラスティアを組立。NT3 (s | G₂ 排除) は同項目の NT と同じ有限検証スタイル。ラダー族 actual (a, t−1, t^{w−2}) が K8061「エントリ (a, q−2)」(actual) と K8062/K8073「rung (j,1)」(欠損座標) の同一族であることを全列挙で確定
- type: extends
  target: K8090
  note: d=1 チェーン等差性 B₁(x) = Φ(1)−(t−1−x)s と j-form (B₁(x) > Φ(d) ⟺ (t−1−x)s < Φ(1)−Φ(d)) を m=2 に適用。n₃ ≥ n₂・G₂ > G(1) を F8 で回帰。m=1 (below-Φ(2)、常に侵入・B₁側無条件勝利) と m=2 (侵入マップあり・勝者は ρ₃<δ のパッチワーク) の対比を定量化
- type: extends
  target: K8061
  note: 定理B (Φ(3) 直下 d=2 最大 = M) のラダー表記 (a, q−2) が actual 行であることを全列挙で再確認 (F6 の d2_bad=0 は M = max{L, B(2,2)} が d≥2 列挙最大と一致することの回帰)
- type: related
  target: K8086
  note: 同項目が主張しない「below-Φ(m+1) ティアの d ≤ m−1 側 (クロス除数問題)」の m=2 行を完了。残る m ≥ 3 の d ≤ m−2 側が次の開問題
- type: related
  target: K8058
  note: CF1 (B(2,2) ≤ Φ(3)−4) を δ ≥ 4 の全称下界として使用 (F7 で 666レース回帰)
- type: related
  target: K8069
  note: engine 規約 (raw_S/B/Φ) をそのまま使用
artifacts:
- path: research/experiments/caps-m2-tier-20261229/README.md
  role: proof
  note: 補題G2 (G₂ = 4C(N−2,t−1)+2tC(N−2,t−2)+(t−1)C(N−2,t−3)−4)・補題I (B₁(0)−Φ(3) = (5−t)C(N−2,t−1)+2C(N−2,t−2)−t−3、侵入 ⟺ B₁(0)<Φ(3) ⟺ n₃≤t−1)・補題I2 (侵入マップ全称手証明)・NT3・定理M2 組立・勝者判定式と勝者マップ観察・スコープ明記
- path: research/experiments/caps-m2-tier-20261229/scripts/verify_m2_tier.py
  role: verifier
  note: F1-F9 fail-closed 機械検証 (d=1チェーン880点・G2/補題I 851点・侵入マップ851点+不等式チェーン・NT3 781レース・全列挙45レース・勝者掃引666レース・K8090整合・非侵入回帰)
- path: research/experiments/caps-m2-tier-20261229/output/m2_tier_verification.json
  role: evidence
  note: 全ゲート報告 (all_pass: true)
- path: research/experiments/caps-m2-tier-20261229/MANIFEST.sha256
  role: manifest
scope: 行プロファイル軸 (行内位置不使用)。補題G2・I・I2 と定理M2 の組立は全 q≥4・w≥3 の全称定理 (手証明 + engine対照)。NT3 (s | G₂ 排除、ρ₃ ∈ [1,s−1]) とラダー側 δ≥9 は有限検証 (q≤40, w≤25)。勝者マップ (ρ₃<δ の (q,w) 分類) は観察grade・閉形式なし。w=2、q≤3、d=0、m≥3 クロス除数、11×11 判定 (verdicts 不消費)、ゲーム勝敗には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 手証明 (README完全記述) + 機械検証 F1-F9 ALL PASS (~0.24秒): F1 d=1チェーン+等差性 880点、F2 補題G2 851点、F3 補題I 851点、F4 侵入マップ 851点 + 手証明不等式チェーン (t≤5 増加性・t=6 因数分解 C(n,4)(14−n)/5−9・t≥7 f(2t−2)<0 と非増加 t=7..24)、F5 NT3 781レース 0 tie、F6 全列挙 N≤42 45レース (全クラスティア == max{M, Φ(3)−ρ₃}・d≥2 == M・d=1 == B₁(x₀))、F7 勝者掃引 666レース (B₁ 415 / M 251 / 非侵入 55、CF1 0 bad、最小接戦 (8,3) 274 vs 267)、F8 K8090 整合 851点、F9 非侵入回帰 851点。
---

q ≥ 4 (t = q−1)、w ≥ 3、N = t(w−1)。K8067 (d≥2側) と K8090 (m=1) の続き。
**below-Φ(3) の全クラス (d ≥ 1) ティアを決定し、K8086 クロス除数問題の
m=2 行を完了する**。

**補題G2 (全称)**: G₂ := Φ(1)−Φ(3) = 4C(N−2,t−1) + 2t·C(N−2,t−2)
+ (t−1)C(N−2,t−3) − 4 (Pascal 2回)。

**補題I (全称)**: B₁(0) − Φ(3) = (5−t)C(N−2,t−1) + 2C(N−2,t−2) − t−3。
d=1 侵入 (Φ(3) 未満の d=1 値の存在) ⟺ B₁(0) < Φ(3) ⟺ n₃ ≤ t−1、
n₃ := #{j ∈ [0,t−1] : j·s < G₂}、s = C(N,t−1)+1。

**補題I2 (侵入マップ、全称・手証明)**:
```
侵入 ⟺ (t ≥ 7) or (t = 6 and w ≥ 4)
```
t ≤ 5 は常に非侵入 (f(n) > 0 かつ n 増加)、t=6 は f(n) = C(n,4)(14−n)/5−9
(n = 6w−8) で w=3 (n=10) のみ正、t ≥ 7 は f が n ≥ 2t−2 で非増加かつ
f(2t−2) ≤ −t−3 < 0 ((t−5)(t+1)/(t−1) ≥ 2 ⟺ t²−6t−3 ≥ 0)。
**t ≤ 5 と (6,3) では below-Φ(3) ティアは d≥2 内で閉じる (K8067 M のまま)**。

**NT3 (有限検証)**: 侵入 781レース (q≤40, w≤25) で ρ₃ := n₃·s − G₂ ∈ [1, s−1]
(タイ s | G₂ は 0 件)。

**定理M2 (組立全称 + NT3 条件部)**:
```
max{B(C) : 全クラス, B(C) < Φ(3)} = max{M, Φ(3) − ρ₃}
M = max{L, B(2,2)}   (K8067 BT、d≥2側)
B₁(x₀) = Φ(1) − n₃·s = Φ(3) − ρ₃   (x₀ = t−1−n₃、d=1側最大)
```
ティアの Φ(3) からの距離 = min(δ, ρ₃)、δ = Φ(3)−M ≥ 4 (CF1 全称、
ラダー側 ≥ 9 は K8067 NT 有限)。

**勝者判定式 (観察)**: d=1 勝ち ⟺ ρ₃ < δ (両辺 (q,w) の陽関数)。
掃引 666レース: B₁ 415 / M 251 / 非侵入 55。パッチワークで閉形式なし
(開問題)。最小 ρ₃ = 274 at (8,3) (δ=267、M が 7 差で勝つ最小接戦)。
ρ₃ ≤ 3 なら無条件 d=1 勝利だが掃引範囲で不出现。

**記法の確定 (副産物)**: K8061「エントリ (a, q−2)」= actual 行、
K8062/K8073「rung (j,1)」= 欠損座標、同一ラダー族 actual (a, t−1, t^{w−2})。
K8067 の (1,1)/(2,2)/(1,1,2) は欠損座標ラベル。F6 全列挙で
M = max{L, B(2,2)} (B(2,2) = actual (t−2,t−2,t^{w−2})) が d≥2 列挙最大と
一致 (45レース、K8067 BT 回帰)。

主張しないこと: NT3 と δ≥9 の全称化、勝者マップの閉形式、
m ≥ 3 のクロス除数 (d ≤ m−2 側)、w=2、q≤3、11×11 判定 (verdicts 不消費)、
ゲーム勝敗。

[証明・検証](../../experiments/caps-m2-tier-20261229/README.md)
