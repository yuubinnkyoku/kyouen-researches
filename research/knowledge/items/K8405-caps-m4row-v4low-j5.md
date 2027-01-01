---
id: K8405
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第4スライス全称化: Theorem V4-LOW-J5 (全整数 a ≥ 8, v ≥ 4 で d_{a−4}(0)|(a,v) > 0) — σ機械の e_{a−4} (p₅/s₅) 拡張・j=5 N-form (N̂₅ = (v+1)^a·v⁷R₅ − v^a·FACT₅W₅、FACT₅ = (a−4)(a−3)(a−2)(a−1)(v−1)(v+1)⁹、L₅ = 5760v⁴(v+1)⁴) + R₅>0 証明書 (定数項 3,431,614,464,000) + TRUNC m=1 + G'₁>0 証明書 (定数項 328,926,256,538,112,000)。M-DESCENT 4→2→1→1→1 確定・深部センサス j∈{6..9} 延長。K8402+K8403+本項目で k∈{a−4..a} の5スライス全称正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, near-diagonal-stirling, low-diag-nonneg-v4, k8403-v4low-extension, sigma-machinery-extension, closed-form]
relations:
  - extends K8403
  - extends K8402
  - related K8400
  - related K8404
artifacts:
  - research/experiments/caps-m4row-v4low-20270101/README.md
  - research/experiments/caps-m4row-v4low-20270101/scripts/verify_v4low.py
  - research/experiments/caps-m4row-v4low-20270101/output/v4low_verification.json
  - research/experiments/caps-m4row-v4low-20270101/MANIFEST.sha256
scope: |
  K8403 (V4-LOW-J234) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第4スライス j=5 (k = a−4) を全称証明する。K8403 の時点で j=5 は
  「e_{a−4} が必要で σ機械の現行範囲 (sig_1..sig_4) を超える」と
  未解決だった。σ機械を p₅/s₅ (5次根べき和) に拡張し (t1: 276/v⁵ =
  0⁵+1⁵+2⁵+3⁵、t2: 1+33/v⁵、t3: T₅/(v+1)⁵、t4: a⁵+T₅/(v+1)⁵、
  t5: V₅/v⁵、t6: 1+U₅/v⁵、s₅ は Newton 恒等式
  (s₄p₁−s₃p₂+s₂p₃−s₁p₄+p₅)/5)、近対角 Stirling
  S(n+5,n) = n²(n+1)²(n+2)(n+3)(n+4)(n+5)(3n²+7n−2)/11520 を用いて
  j=5 N-form を導出した (E[0..5] 上位係数の直接展開照合 fails=0、
  engine tie 56/56)。

  **Theorem V4-LOW-J5 (2 変数全称)**: 全整数 a ≥ 8, v ≥ 4:
  d_{a−4}(0)|(a,v) > 0。構造は K8402/K8403 と同一で、j パターン
  (p_j = j+2、FACT_j = ∏_{i=1}^{j−1}(a−i)·(v−1)(v+1)^{j+4}) が維持:
  N̂₅ = L₅·2v²(v+1)⁵·d_{a−4}(0)/(a−4)! = (v+1)^a·A₅ − v^a·B₅、
  A₅ = v⁷·R₅ (R₅ は 85 単項式・(a−4) 因子付き — j ≤ 4 の R_j は
  対応する (a−j+1) 因子を持たない新特徴)、B₅ = FACT₅·W₅
  (W₅ は 38 単項式)、L₅ = 5760v⁴(v+1)⁴。
  証明: (1) R₅ > 0 ((8,4) 基底・全 97 係数非負・定数項
  3,431,614,464,000)。(2) TRUNC 切り上げ m=1 (hand)。
  (3) G'₁ > 0 ((8,4) 基底・全 190 係数非負・定数項
  328,926,256,538,112,000)。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2) →
  1 (j=3) → 1 (j=4) → 1 (j=5)。j=5 も m=1 で成功し、m=1 の平坦化が
  もう1スライス維持 (m ≤ 0 での成否は次の情報価値が高い未解決)。

  **有限証拠 (G5・定理外)**: (a) j=5: a ∈ [6,30] × v ∈ [4,15]
  (a ∈ {6,7} 境界含む) + 大粒点 (100,4),(100,30),(60,50) まで全て正。
  (b) 深部センサス j ∈ {6..9}, a ∈ [8,40] × v ∈ [4,10]: 全て非負。
  ゼロは構造的ゼロのみ: k=0 (d₀(0) ≡ 0、j=9 a=8 の 7 盤面) と k=1
  (d₁(0) = 0、K8404 T1-CLOSED-FORM により正確に v ≤ a−2:
  j=8 a=8 v ∈ {4,5,6} の 3 盤面 + j=9 a=9 v ∈ {4..7} の 4 盤面)。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + 本項目 (j=5) により、
  v ≥ 4, a ≥ 8 の t=0 列は k ∈ {a−4, …, a} の 5 スライスで厳密正
  (全称)。LOW-DIAG-NONNEG-V4 の残る未解決は j ≥ 6 のスライスのみ
  (k ∈ {0,1} は K8404 で完全決定済み)。

evidence: |
  K8403 kit の postscript 拡張として出版: research/experiments/
  caps-m4row-v4low-20270101/ の verify_v4low.py を j=5 に拡張
  (R₅/W₅ 表 pin・G2 928・G3・G4・G5 センサス拡張・G6 に S(n+5,n)
  追加・G1 に K8404 T1-CLOSED-FORM 回帰 779 チェック追加)。
  6 ゲート ALL PASS (~0.9 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  導出の独立確認: E[0..5] (e_{a−4} までの上位係数) は NumL_a の
  t 展開との直接照合 (a ∈ {8,9,10,12,15} × v ∈ {4,5,7,12}) で
  fails=0、N-form は engine tie 56/56 (a ∈ {8..45} × v ∈ {4..40}
  の疎格子、完全 Fractions)。
  捏造テスト 7 種 fail-closed 確認 (R₅ 係数 7741440→7741439・
  W₅ 係数 480→481・R_CONST₅ +1・G_CONST₅ +1・FACT₅ 定数項 24→25・
  JM₅ 1→2・T1 回帰 3(a−5)→3(a−4)、いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J5 は 2 変数全称定理。エピステミック階層は
  K8403 と同一: (i) N-form は代数恒等式 (機械格子一致)、
  (ii) R₅/G'₁ > 0 は完全整数機械検証付き shifted-basis 証明書
  (全係数非負 + 定数項正)、(iii) TRUNC 切り上げと v^{a−m}
  スケーリングは hand proof、(iv) 境界・深部は有限証拠と明示。
  主張は j=5 に限定し j ≥ 6 には拡張しない。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
