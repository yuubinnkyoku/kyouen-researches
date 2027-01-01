---
id: K8408
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第5・6スライス全称化: Theorem V4-LOW-J67 (全整数 a ≥ 8, v ≥ 4 で d_{a−5}(0), d_{a−6}(0)|(a,v) > 0) — j=6/7 N-form (N̂₆ = (v+1)^a·v⁸R₆ − v^a·FACT₆W₆、FACT₆ = (a−5)(a−4)(a−3)(a−2)(a−1)(v−1)(v+1)¹⁰、L₆ = 1451520v⁵(v+1)⁵、N̂₇ = (v+1)^a·v⁹R₇ − v^a·FACT₇W₇、FACT₇ = (a−6)…(a−1)(v−1)(v+1)¹¹、L₇ = 2903040v⁶(v+1)⁶) + R₆/R₇ 因子込み直接シフト証明書 (定数項 1,026,962,012,160,000 / 197,522,841,600,000) + TRUNC m=1 + G'₁>0 証明書 (定数項 508,150,925,147,013,120,000 / 529,907,373,460,684,800,000)。M-DESCENT 4,2,1,1,1,1,1・統合 k-rule センサス (k=0/1/2 構造則)・深部 j∈{8..11}。K8402+K8403+K8405+本項目で k∈{a−6..a} の7スライス全称正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, near-diagonal-stirling, low-diag-nonneg-v4, k8403-v4low-extension, structural-zero, closed-form]
relations:
  - extends K8403
  - extends K8405
  - related K8400
  - related K8401
  - related K8402
  - related K8404
  - related K8406
  - related K8409
artifacts:
  - research/experiments/caps-m4row-v4low-20270101/README.md
  - research/experiments/caps-m4row-v4low-20270101/scripts/verify_v4low.py
  - research/experiments/caps-m4row-v4low-20270101/output/v4low_verification.json
  - research/experiments/caps-m4row-v4low-20270101/MANIFEST.sha256
scope: |
  K8405 (V4-LOW-J5) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第5・第6スライス j=6 (k = a−5)・j=7 (k = a−6) を全称証明する。
  導出は EXP-POLY 機械 (K8401): v 固定での a 補間 (j=6: 次数 12・
  26 元連立、j=7: 次数 14・30 元連立、完全 Fractions) + out-of-sample
  検証 (j=6: a ∈ [34,45] × v ∈ [4,45]) + 係数毎の v 当てはめ。
  機械の検証として、pinned 済みの R₅/W₅ 表を同一機械で再構成し
  完全一致 (85/38 単項式) を確認した後、R₆/W₆/R₇/W₇ を pin した。
  engine tie は pin 前 222/222 (j=6)・220/220 (j=7)。

  **Theorem V4-LOW-J67 (2 変数全称)**: 全整数 a ≥ 8, v ≥ 4:
  d_{a−5}(0)|(a,v) > 0 かつ d_{a−6}(0)|(a,v) > 0。構造は j パターン
  を維持: p_j = j+2 (p₆ = 8, p₇ = 9)、FACT_j = ∏_{i=1}^{j−1}(a−i)·
  (v−1)(v+1)^{j+4}、L_j = (D_j/2)·v^{j−1}(v+1)^{j−1}
  (D₆ = 2903040, D₇ = 5806080)。
  N̂ⱼ = Lⱼ·2v²(v+1)⁵·d_{a+1−j}(0)/(a+1−j)! = (v+1)^a·Aⱼ − v^a·Bⱼ、
  A₆ = v⁸·R₆ (111 単項式・a次数 12・v次数 9・(a−5)(a−4) 因子付き)、
  B₆ = FACT₆·W₆ (W₆ 52 単項式)、A₇ = v⁹·R₇ (140 単項式・a次数 14・
  v次数 10・(a−6)(a−5)(a−4) 因子付き)、B₇ = FACT₇·W₇ (W₇ 68 単項式)。
  証明: (1) Rⱼ > 0 — 因子を割り出さず (8,4) 基底で直接シフトし
  全係数非負 (R₅ の (a−4) 因子込み直接シフトと同一構造、割り算
  不要): R₆ 128 係数・定数項 1,026,962,012,160,000、R₇ 163 係数・
  定数項 197,522,841,600,000。(2) TRUNC 切り上げ m=1 (hand)。
  (3) G'₁ > 0 — (8,4) 基底・全係数非負: j=6 は 250 係数・定数項
  508,150,925,147,013,120,000、j=7 は 318 係数・定数項
  529,907,373,460,684,800,000。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2) →
  1 (j=3) → 1 (j=4) → 1 (j=5) → 1 (j=6) → 1 (j=7)。m=1 の平坦化が
  さらに2スライス維持。

  **統合 k-rule センサス (G5・構造則込み)**: センサスを t=0 列の
  構造則で統合した: k=0 → d=0 (盤面恒等式・全称)、k=1 → T1 閉形式
  と厳密一致 (K8404・全称)、k=2 → v ≤ ⌊(a−3)/2⌋ なら d=0・それ
  以外 d>0 (T2-EXACT、K8409・全称 a≥6)、k≥3 → d>0 (有限証拠)。
  j ∈ {2..7} では j ≤ 5 の規則は従来の無条件 d>0 と厳密に一致
  (回帰安定)。深部センサスは j ∈ {8..11}, a ∈ [max(8,j−1),40] ×
  v ∈ [4,10] に延長: k=2 のゼロは T2-EXACT 帯の (11,4),(12,4)
  のみ、k=1 のゼロは T1 の v ≤ a−2 と厳密一致。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + K8405 (j=5) + 本項目
  (j=6,7) により、v ≥ 4, a ≥ 8 の t=0 列は k ∈ {a−6, …, a} の
  7 スライスで厳密正 (全称)。LOW-DIAG-NONNEG-V4 の残る未解決は
  j ≥ 8 のスライスのみ (k ∈ {0,1,2} は K8404/K8409 で完全決定済み)。

  **近対角 Stirling (導出入力・G6)**: S(n+6,n) = n(n+1)…(n+6)
  (63n⁵+315n⁴+315n³−91n²−42n+16)/2903040、S(n+7,n) =
  n²(n+1)²(n+2)…(n+7)(9n⁴+54n³+51n²−58n+16)/5806080 (厳密
  漸化式と n ∈ [1,20] で一致)。

evidence: |
  K8403/K8405 kit の postscript 2 拡張として出版:
  research/experiments/caps-m4row-v4low-20270101/ の
  verify_v4low.py を j=6,7 に拡張 (R₆/W₆/R₇/W₇ 表 pin・
  G2 1392 (6 スライス)・G3/G4 j=6,7 追加 (G4 の恒等式格子は
  次数対応に拡張: j=6 14×18, j=7 16×20)・G5 統合 k-rule
  センサス (2,739 + 深部 903)・G6 に S(n+6,n)/S(n+7,n) 追加
  (140)・新 G7-T2CENSUS (1,275 + 帯内 6 項分解 1,236))。
  7 ゲート ALL PASS (~2.2 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  捏造テスト 10 種 fail-closed 確認 (R₆ 係数 +1・W₆ 係数 +1・
  R₇ 係数 +1・R_CONST₆ +1・G_CONST₇ +1・FACT₆ 定数項 −120→−119・
  G5 k=2 帯境界 +1・G7 帯境界 −1・S(n+6,n) 63→64・JM₇ 1→2、
  いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J67 は 2 変数全称定理。エピステミック階層は
  K8403/K8405 と同一: (i) N-form は代数恒等式 (機械格子一致)、
  (ii) Rⱼ/G'₁ > 0 は完全整数機械検証付き shifted-basis 証明書
  (全係数非負 + 定数項正)、(iii) TRUNC 切り上げと v^{a−m}
  スケーリングは hand proof、(iv) センサスの k≥3 正値性は
  有限証拠と明示 (k=0/1/2 は K8404/K8409 の全称構造則)。
  主張は j ∈ {6,7} に限定し j ≥ 8 には拡張しない。verdicts は
  不消費。全行 adoption-pending scratch。WIN/LOSS 判定は
  chain owner 専権。
