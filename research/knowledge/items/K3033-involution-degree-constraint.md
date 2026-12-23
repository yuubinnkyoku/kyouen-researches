---
id: K3033
title: "**W(E6) 残り既約次元への制約**: 全キャラクタ有理 (実) → FS indicator 1 → Σ_χ d_χ = #involutions = **892** (=1+270+45+36+540), Σ_χ d_χ² = |W| = 51840。既知 7 既約 (1,6,15,15,20,30,81) は Σ=168, Σ²=8348 → **残り 18 既約は Σ=724, Σ²=43492**。この多重集合の探索 (|W| の約数のみ) は時間内に終わらず、次数表の再構成は未完。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(E6) involution count 892 = sum of irreducible degrees; sum d^2 = 51840"
- "remaining 18 irreducible degrees: sum 724, sum of squares 43492"
relations:
- type: extends
  target: K3034
  note: "既知 7 既約 (1,6,15,15,20,30,81) の次数和/平方和を involution 数と |W| の制約に接続"
- type: related
  target: K3012
  note: "W(E6) は rational (全キャラクタ有理 → 実 → FS indicator 1) を利用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/involution_degree_constraint.py
  role: solver
  note: "order-2 クラスの size から involution 数 892 を計算; 既知 7 次数の和 168・平方和 8348 を差し引いて残り 18 の制約 724/43492 を導出"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/involution_degree_constraint.json
  role: data
  note: "n_involutions 892, involution_class_sizes, known degrees, known_sum 168, known_sumsq 8348, remaining_sum 724, remaining_sumsq 43492, checks 8 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/involution_degree_constraint.log
  role: log
  note: "実行ログ: involutions 892, order2 classes, remaining 724/43492, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "INVSUM/* 2 ゲート"
---

## 設定

W(E6) の全既約キャラクタは有理 (K3010/K3012) → 実 → Frobenius–Schur indicator ν_χ=1。
よって

- Σ_χ d_χ = #{g : g²=1} (involution 数),
- Σ_χ d_χ² = |W| = 51840。

## 結果 (involution_degree_constraint.py)

- order 2 のクラス: C2 (size 270), C3 (45), C16 (36), C17 (540)。
  **involution 数 = 1 + 270 + 45 + 36 + 540 = 892**。
- 既知 7 既約 (K3030, K3034): 1, 6, 15, 15, 20, 30, 81 → **Σ = 168, Σ² = 8348**。
- **残り 18 既約** (25 類のうち) の次数は
  **Σ = 892 − 168 = 724, Σ² = 51840 − 8348 = 43492** を満たす。
- checks 8 個 all True。

## 検証

- ゲート `INVSUM/*` 2 個、テスト InvolutionDegreeConstraintTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 残り 18 次数の多重集合の探索 (|W|=51840 の約数のみ, DFS) は時間内に終わらず、
  次数表の再構成は未完。上記は制約のみ。


## 追記 (round 89, K3035): 14 既約同定後の残り制約

- sign twist で 14 既約 (Σ=336, Σ²=16696) → 残り 11 既約は Σ=556, Σ²=35144。


## 追記 (round 90, K3036): 制約を完全に満たす次数表

- 25 既約の次数 [1,1,6,6,10,15×4,20×3,24×2,30×2,60×3,64×2,80,81×2,90] が
  Σd=892, Σd²=51840 を満たす (closure で全 25 既約・正規直交を確認)。
