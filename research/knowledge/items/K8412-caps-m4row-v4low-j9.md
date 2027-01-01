---
id: K8412
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第8スライス全称化: Theorem V4-LOW-J9 (全整数 a ≥ 10, v ≥ 4 で d_{a−8}(0)|(a,v) > 0) — j=9 N-form (N̂₉ = (v+1)^a·v¹¹R₉ − v^a·FACT₉W₉、FACT₉ = (a−8)…(a−1)(v−1)(v+1)¹³、L₉ = 1393459200v⁸(v+1)⁸) + R₉/G'₁ 直接シフト証明書・シフト点 (10,4) (定数項 252,829,237,248,000,000 / 14,846,197,535,487,295,488,000,000) + TRUNC m=1。R_j の a-root 法則 ∏_{i=4}^{j−1}(a−i) が j∈{5..9} で確定 (j=9 で5連続根、K8410 の「4連続根」表現の厳密化)。M-DESCENT 4,2,1,1,1,1,1,1,1。K8402+K8403+K8405+K8408+K8410+本項目で k∈{a−8..a} の9スライス全称正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, low-diag-nonneg-v4, k8403-v4low-extension, structural-zero, closed-form, root-law]
relations:
  - extends K8403
  - extends K8405
  - extends K8408
  - extends K8410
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
  K8410 (V4-LOW-J8) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第8スライス j=9 (k = a−8) を全称証明する。導出は同一の j 一般化
  EXP-POLY 機械 (K8401): v 固定での a 補間 (次数 18・38 元連立・
  完全 Fractions・42 v 値) + out-of-sample 検証 (a ∈ {50,55,60}) +
  係数毎の v 当てはめ (derive_j9_main.py、per-v solve キャッシュ
  j9_cache.json 付きでタイムアウト再開可能)。engine tie は pin 前
  222/222。

  **Theorem V4-LOW-J9 (2 変数全称)**: 全整数 a ≥ 10, v ≥ 4:
  d_{a−8}(0)|(a,v) > 0。j=9 のスライスは k = a−8 ≥ 2 ⟺ a ≥ 10 でのみ
  非自明であり、これが証明書のシフト点と一致する (下記)。構造は
  j パターンを維持: p_j = j+2 (p₉ = 11)、FACT_j =
  ∏_{i=1}^{j−1}(a−i)·(v−1)(v+1)^{j+4}、L_j = (D_j/2)·v^{j−1}(v+1)^{j−1}
  (D₉ = 2786918400 = 2·D₈)。N̂₉ = L₉·2v²(v+1)⁵·d_{a−8}(0)/(a−8)! =
  (v+1)^a·A₉ − v^a·B₉、A₉ = v¹¹·R₉ (207 単項式・a次数 18・v次数 12)、
  B₉ = FACT₉·W₉ (W₉ 106 単項式・a次数 10・v次数 9)。

  **構造的発見 — R_j の a-root 法則の確定**: R₉ は5連続根
  (a−4)(a−5)(a−6)(a−7)(a−8) を持つ。pinned 表上での厳密検証
  (v 多項式として恒等的) により、a-root は R₅ で {4}、R₆ で
  {4,5}、R₇ で {4,5,6}、R₈ で {4,5,6,7}、R₉ で {4,5,6,7,8} と
  ちょうど ∏_{i=4}^{j−1}(a−i) であり (R₂/R₃/R₄ は根なし)、
  K8410 の「4連続根 ∏_{i=j−4}^{j−1}」表現は j=8 でのみこの法則と
  一致することが判明した (j=9 で法則が確定し表現を厳密化)。

  **証明**: (1) R₉ > 0 — (10,4) 基底で直接シフトし全係数非負
  (245 係数・定数項 252,829,237,248,000,000)。j=8 と違い直接
  シフトがそのまま効く。(2) TRUNC 切り上げ m=1 (hand・二項定理)。
  (3) G'₁ > 0 — (10,4) 基底・全係数非負 (478 係数・定数項
  14,846,197,535,487,295,488,000,000)。m=1 ≤ a (a ≥ 10) より
  N̂₉ ≥ v^{a−1}·G'₁ > 0。

  **シフト点の必然性**: (9,4) では R₉ 直接シフトに 25 個・G'₁ に
  43 個の負係数があり、両シフト定数項も 0 (T1-CLOSED-FORM (K8404)
  と整合: a=9 ではスライスは k=1 で v ≤ 7 のとき 0、よって (9,4) で
  正の証明書は存在し得ない)。(10,4) — 自然定義域境界
  k = a−8 ≥ 2 ⟺ a ≥ 10 にちょうど一致 — では両証明書とも全非負・
  定数項正。よって JSHIFT[9] = (10,4) (a = 10 ではスライスは k = 2 で
  T2-EXACT (K8409) の帯 v ≤ 3 は v ≥ 4 と交わらず整合)。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2) →
  1 (j=3..9)。m=1 の平坦化がさらに1スライス維持。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + K8405 (j=5) + K8408
  (j=6,7) + K8410 (j=8) + 本項目 (j=9) により、v ≥ 4 の t=0 列は
  k ∈ {a−8, …, a} の9スライスで厳密正 (全称・a ≥ 10。j ≤ 7 は
  a = 8 行も、j=8 は a = 9 行も従来どおり)。LOW-DIAG-NONNEG-V4 の
  残る未解決は j ≥ 10 のスライスのみ (k ∈ {0,1,2} は K8404/K8409
  で完全決定済み)。次の候補は (a) j=10 (次数 20・42 元連立)、
  (b) T3-EXACT (k=3 の帯外) は出版時点で K8411 (0735z 並走実行・
  d_3(0) の完全零点集合) として出版済み、(c) R_j の a-root 法則
  ∏_{i=4}^{j−1}(a−i) の説明 (j ≥ 10 での予想検証を含む)。

evidence: |
  K8403/K8405/K8408/K8410 kit の postscript 4 拡張として出版:
  research/experiments/caps-m4row-v4low-20270101/ の
  verify_v4low.py を j=9 に拡張 (R₉/W₉ 表 pin・G2 1856 (8 スライス)・
  G3/G4 j=9 追加 (G4 恒等式格子 20×24、シフト点は JSHIFT で per-j)・
  G5 統合 k-rule センサス (2,739 + 深部 903・コード不変、深部 j=9 行は
  a ≥ 10 で定理被覆・a ∈ {8,9} は k=0/1 構造則の ground truth)・
  G6 に S(n+8,n) 追加 (160 checks)・G7 不変)。
  7 ゲート ALL PASS (~5.2 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  捏造テスト 10 種 fail-closed 確認 (R₉ 係数 +1・W₉ 係数 +1・
  JSHIFT₉ (10,4)→(9,4)・R_CONST₉ +1・G_CONST₉ +1・FACT₉ 指数
  13→12・L₉ 定数 +1・JM₉ → 2・S(n+8,n) 定数項 −144→−145・
  JP₉ → 10、いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J9 は 2 変数全称定理。エピステミック階層は
  K8403/K8405/K8408/K8410 と同一: (i) N-form は代数恒等式
  (機械格子一致)、(ii) R₉/G'₁ > 0 は完全整数機械検証付き
  shifted-basis 証明書 (全係数非負 + 定数項正・シフト点 (10,4))、
  (iii) TRUNC 切り上げと v^{a−m} スケーリングは hand proof、
  (iv) センサスの k≥3 正値性は有限証拠と明示 (k=0/1/2 は
  K8404/K8409 の全称構造則)。R_j の a-root 法則
  ∏_{i=4}^{j−1}(a−i) は j ∈ {5..9} の pinned 表に対する厳密な
  有限事実であり、一般 j への全称主張は予想として区別する。
  主張は j = 9 に限定し j ≥ 10 には拡張しない。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
