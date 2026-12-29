---
id: K8092
title: CAPS d=1 チェーンの一般アンダーカット構造 — 補題I_d (B₁(0)−Φ(d) 閉形式・全d)・定理U (I_d 厳密増加・単一境界 d*(t,w) ≥ 2 全称)・d* ≥ 3 マップ = K8091 補題I2・d* テーブル (有限・(t,w)単調)・n_d 整合 (K8086 クロス除数問題の存在側を全 m で閉形式決定)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8090
  note: d=1 チェーン等差性 B₁(x) = Φ(1)−(t−1−x)s と j-form を全 d に拡張。補題I_d の d=1 は I_1 = −(t−1)s (K8090整合)、n_d 整合ゲート (U7) は K8090 j-form が定理U の単一境界と同一物を記述することの機械確認
- type: extends
  target: K8091
  note: 補題I_d の d=3 は K8091 補題I ((5−t)C(N−2,t−1)+2C(N−2,t−2)−t−3) に帰着 (Pascal縦和)。d* ≥ 3 マップが K8091 補題I2 (t≥7 or (t=6,w≥4)) と全グリッド一致 (U5回帰)。定理U は K8091 の「侵入マップが d について区間」観察を全称化・単一境界化したもの
- type: related
  target: K8086
  note: クロス除数問題の存在側を全 m で解決: below-Φ(m+1) への d=1 侵入 ⟺ I_{m+1} < 0 ⟺ m+1 ≤ d*(t,w) (明示的不等式)。勝者判定 (d=1 がティアを取るか) は各 m の残課題
- type: related
  target: K8069
  note: engine 規約 (raw_S/B/Φ/N=t(w−1)/t=q−1) をそのまま使用
artifacts:
- path: research/experiments/caps-d1-undercut-20261229/README.md
  role: proof
  note: 補題I_d 導出 (Pascal縦和 C(N,t)−C(N−d+1,t) = Σ_{k=1}^{d−1}C(N−k,t−1))・定理U 証明 (ステップ恒等式 2C(N−d,t−1)+(t−1)C(N−d,t−2)−2、(t−1)² 下界、I_2 = (3−t)C(N−1,t−1)−t−1 < 0 の場合分け)・ネスト構造 (アンダーカットレベル集合 = 区間 {2..d*})・d* テーブル・d* ≥ 4 領域 (w=4→t=11, w≥8→t=8 飽和)・n_d 整合・スコープ明記
- path: research/experiments/caps-d1-undercut-20261229/scripts/verify_d1_undercut.py
  role: verifier
  note: U1-U7 fail-closed 機械検証 (補題I_d 恒等式1575点・定理U ステップ1365点+d* ≥ 2 全称943点・d* 境界整合1575点・d* ≥ 3 マップ851点・d* テーブル465点+単調性・n_d 整合1365点)
- path: research/experiments/caps-d1-undercut-20261229/output/d1_undercut_verification.json
  role: evidence
  note: 全ゲート報告 (all_pass: true) + d* 完全テーブル (t=3..30, w=3..15)
- path: research/experiments/caps-d1-undercut-20261229/MANIFEST.sha256
  role: manifest
scope: 行プロファイル軸 (行内位置不使用)。補題I_d・定理U (ステップ恒等式・(t−1)²下界・厳密増加・d* ≥ 2・ネスト構造) は全 q≥4・w≥3 の全称定理 (手証明 + engine対照)。d* テーブル・d* ≥ 4 領域・(t,w) 単調性・n_d 整合は有限観察 (t≤30, w≤15 / q≤44, w≤25)。勝者判定・m ≥ 3 のティア値・d* の全称漸近・11×11 判定 (verdicts 不消費)・ゲーム勝敗には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 手証明 (README完全記述) + 機械検証 U1-U7 ALL PASS (~0.09秒): U1 補題I_d 恒等式 1575点 0 bad (q=4..24, w=3..12, 全d)、U2 定理U ステップ恒等式+正値+(t−1)²下界 1365点 0 bad、U3 d* ≥ 2 全称 (I_2 閉形式対照含む) 943点 0 bad (q=4..44, w=3..25)、U4 d* 境界整合 (d ≤ d* ⟺ B₁(0) < Φ(d)) 1575点 0 bad、U5 d* ≥ 3 マップ = K8091 補題I2 851点 0 bad (q=4..40, w=3..25)、U6 d* テーブル 465点 mono_bad=0 (t=3..30, w=3..15, t・w両単調)、U7 n_d 整合 (侵入 ⟺ n_d ≤ t−1 ⟺ d ≤ d*) 1365点 0 bad。
---

# K8092: d=1 チェーンの一般アンダーカット構造

K8090 (d=1, below-Φ(2)) と K8091 (m=2, below-Φ(3)) で個別に扱った
「d=1 チェーンはどこまでのスパインレベルを下回るか」を、すべての d に対して
閉形式で決定した。K8086 クロス除数問題の存在側が全 m で完結する。

## 補題 I_d (全称)

t ≥ 3, w ≥ 3, d ∈ [1, w] (N−d+1 ≥ t) に対して

    I_d := B₁(0) − Φ(d) = 2·Σ_{k=1}^{d−1} C(N−k, t−1) − (t−1)·C(N−d+1, t−1) − 2d − t + 3

- d=1: I_1 = −(t−1)·s (K8090 整合)。
- d=3: Pascal 縦和で K8091 補題I に帰着。

## 定理 U (全称)

    I_{d+1} − I_d = 2C(N−d, t−1) + (t−1)C(N−d, t−2) − 2 ≥ (t−1)² ≥ 4 > 0

(N−d ≥ t−1 より)。よって I_d は d について厳密増加であり、単一アンダーカット境界

    d*(t,w) := max{d ≤ w : B₁(0) < Φ(d)}

が存在。d=1 チェーンがアンダーカットするレベル集合は区間 {2, ..., d*}
(ネスト構造)。I_2 = (3−t)C(N−1,t−1) − t − 1 < 0 (t=3: −4、t ≥ 4: 自明に負)
より **d* ≥ 2 は全称**。

## 帰着と整合

- d* ≥ 3 マップ = K8091 補題I2 (t ≥ 7 or (t=6, w ≥ 4)): 851 点で完全一致。
- n_d 整合: 侵入 ⟺ n_d ≤ t−1 ⟺ d ≤ d* (K8090 j-form と同一物、1365 点)。
- d* テーブル (有限): t=3..30, w=3..15 で t・w 両単調。w=3 は d*=3 で飽和、
  d* ≥ 4 の最初の t は w=4→11, w=5→10, w=6,7→9, w≥8→8。観測最大 d*=11。

## K8086 クロス除数問題への接続

below-Φ(m+1) への d=1 侵入 ⟺ I_{m+1} < 0 ⟺ m+1 ≤ d*(t,w)。
存在側は全 m で明示的不等式に帰着。勝者判定 (d=1 がティアを取るか) は
各 m の残課題 (m=2 の ρ₃ < δ パッチワークが m ≥ 3 でどう一般化するか、
が次の開問題)。
