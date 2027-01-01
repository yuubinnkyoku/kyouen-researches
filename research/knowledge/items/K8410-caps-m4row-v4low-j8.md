---
id: K8410
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第7スライス全称化: Theorem V4-LOW-J8 (全整数 a ≥ 9, v ≥ 4 で d_{a−7}(0)|(a,v) > 0) — j=8 N-form (N̂₈ = (v+1)^a·v¹⁰R₈ − v^a·FACT₈W₈、FACT₈ = (a−7)…(a−1)(v−1)(v+1)¹²、L₈ = 696729600v⁷(v+1)⁷) + R₈/G'₁ 直接シフト証明書・シフト点 (9,4) (定数項 110,612,791,296,000,000 / 1,452,949,481,197,928,448,000,000) + TRUNC m=1。(8,4) 均一シフトパターンの j=8 での初崩れと自然境界 (9,4) への移動。M-DESCENT 4,2,1,1,1,1,1,1。K8402+K8403+K8405+K8408+本項目で k∈{a−7..a} の8スライス全称正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, low-diag-nonneg-v4, k8403-v4low-extension, structural-zero, closed-form]
relations:
  - extends K8403
  - extends K8405
  - extends K8408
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
  K8408 (V4-LOW-J67) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第7スライス j=8 (k = a−7) を全称証明する。導出は EXP-POLY 機械
  (K8401) の j 非依用一般化 (derive_j8_main.py): v 固定での a 補間
  (次数 16・34 元連立・完全 Fractions) + out-of-sample 検証
  (a ∈ {50,55,60}) + 係数毎の v 当てはめ。機械の検証として、pinned
  済みの R₇/W₇ 表を同一の j 一般化機械で再構成し完全一致
  (140/68 単項式・L = 2903040) を確認した後、R₈/W₈ を pin した。
  engine tie は pin 前 222/222。

  **Theorem V4-LOW-J8 (2 変数全称)**: 全整数 a ≥ 9, v ≥ 4:
  d_{a−7}(0)|(a,v) > 0。j=8 のスライスは k = a−7 ≥ 2 のときに限り
  非自明 (a ≥ 9) であり、これが証明書のシフト点と一致する (下記)。
  構造は j パターンを維持: p_j = j+2 (p₈ = 10)、FACT_j =
  ∏_{i=1}^{j−1}(a−i)·(v−1)(v+1)^{j+4}、L_j = (D_j/2)·v^{j−1}(v+1)^{j−1}
  (D₈ = 1393459200)。N̂₈ = L₈·2v²(v+1)⁵·d_{a−7}(0)/(a−7)! =
  (v+1)^a·A₈ − v^a·B₈、A₈ = v¹⁰·R₈ (172 単項式・a次数 16・v次数 11・
  (a−4)(a−5)(a−6)(a−7) 因子付き — R_j が ∏_{i=j−4}^{j−1}(a−i) を持つ
  パターン (R₅/R₆/R₇ と同じ4連続根) の継続)、B₈ = FACT₈·W₈
  (W₈ 86 単項式・a次数 9・v次数 8)。

  **証明**: (1) R₈ > 0 — (9,4) 基底で直接シフトし全係数非負
  (202 係数・定数項 110,612,791,296,000,000)。(2) TRUNC 切り上げ
  m=1 (hand・二項定理)。(3) G'₁ > 0 — (9,4) 基底・全係数非負
  (394 係数・定数項 1,452,949,481,197,928,448,000,000)。
  m=1 ≤ a (a ≥ 9) より N̂₈ ≥ v^{a−1}·G'₁ > 0。

  **新構造的発見 — (8,4) 均一シフトパターンの初崩れ**: j ∈ {2..7}
  では全スライスで R_j・G'₁ の直接 (8,4) シフトが全非負だったが、
  j=8 では R₈ に 16 個・G'₁ に 24 個の負係数が現れる (cert_search_j8.py:
  m ∈ {1,2,3} × 10 シフト点の探索)。一方 (9,4) — スライスの自然定義域
  境界 k = a−7 ≥ 2 ⟺ a ≥ 9 にちょうど一致 — では両証明書とも全非負・
  定数項正。よって JSHIFT[8] = (9,4) とし、主張の定義域も a ≥ 9 と
  する (a = 9 ではスライスは k = 2 で、T2-EXACT (K8409) の帯 v ≤ 3 は
  v ≥ 4 と交わらず整合)。シフト点の必然性は tamper (9,4)→(8,4) が
  G3 の負係数検出で fail することでも確認。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2) →
  1 (j=3) → 1 (j=4) → 1 (j=5) → 1 (j=6) → 1 (j=7) → 1 (j=8)。
  m=1 の平坦化がさらに1スライス維持。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + K8405 (j=5) + K8408
  (j=6,7) + 本項目 (j=8) により、v ≥ 4 の t=0 列は k ∈ {a−7, …, a}
  の8スライスで厳密正 (全称・a ≥ 9。j ≤ 7 は a = 8 行も従来どおり)。
  LOW-DIAG-NONNEG-V4 の残る未解決は j ≥ 9 のスライスのみ
  (k ∈ {0,1,2} は K8404/K8409 で完全決定済み)。次の候補は
  (a) j=9 (次数 18・38 元連立)、(b) T3-EXACT (k=3 の帯外)。

evidence: |
  K8403/K8405/K8408 kit の postscript 3 拡張として出版:
  research/experiments/caps-m4row-v4low-20270101/ の
  verify_v4low.py を j=8 に拡張 (R₈/W₈ 表 pin・G2 1624 (7 スライス)・
  G3/G4 j=8 追加 (G4 恒等式格子 18×22、シフト点は JSHIFT で per-j)・
  G5 統合 k-rule センサス (2,739 + 深部 903・不変、深部 j=8 行は
  a ≥ 9 で定理被覆・a = 8 は ground truth)・G6/G7 不変)。
  7 ゲート ALL PASS (~3.2 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  捏造テスト 8 種 fail-closed 確認 (R₈ 係数 +1・W₈ 係数 +1・
  R_CONST₈ +1・G_CONST₈ +1・FACT₈ 係数 6769→6768・L₈ 指数 (7,7)→
  (7,6)・R₈ 単項式除去・JSHIFT₈ (9,4)→(8,4)、いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J8 は 2 変数全称定理。エピステミック階層は
  K8403/K8405/K8408 と同一: (i) N-form は代数恒等式 (機械格子一致)、
  (ii) R₈/G'₁ > 0 は完全整数機械検証付き shifted-basis 証明書
  (全係数非負 + 定数項正・シフト点 (9,4))、(iii) TRUNC 切り上げと
  v^{a−m} スケーリングは hand proof、(iv) センサスの k≥3 正値性は
  有限証拠と明示 (k=0/1/2 は K8404/K8409 の全称構造則)。
  主張は j = 8 に限定し j ≥ 9 には拡張しない。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
