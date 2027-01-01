---
id: K8416
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第10スライス全称化: Theorem V4-LOW-J11 (全整数 a ≥ 13, v ≥ 4 で d_{a−10}(0)|(a,v) > 0) — j=11 N-form (N̂₁₁ = (v+1)^a·v¹³R₁₁ − v^a·FACT₁₁W₁₁、FACT₁₁ = (a−10)…(a−1)(v−1)(v+1)¹⁵、L₁₁ = 367873228800v¹⁰(v+1)¹⁰、D₁₁ = 2·D₁₀ で倍加パターン復活) + R₁₁/G'₁ 直接シフト証明書・シフト点 (13,4) (定数項 1,169,606,255,214,329,856,000,000 / 1,323,590,982,225,251,803,676,540,928,000,000) + TRUNC m=1。スライスドメイン則 a ≥ j−1+⌈(j−1)/4⌉ (K8415) の j=11 での予言どおり (k=2 行 a=12 は T2-EXACT 構造的ゼロ d_2(0)|(12,4)=0、今回は (12,4) で両シフトに負係数という第2の退化モード)。R_j の a-root 法則 ∏_{i=4}^{j−1}(a−i) が j∈{5..11} で確定 (j=11 は7連続根)。M-DESCENT 4,2,1,1,1,1,1,1,1,1,1。K8402+K8403+K8405+K8408+K8410+K8412+K8415+本項目で k∈{a−10..a} の11スライス全称正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, low-diag-nonneg-v4, k8415-v4low-extension, structural-zero, closed-form, root-law, slice-domain-law]
relations:
  - extends K8415
  - extends K8412
  - extends K8410
  - extends K8403
  - related K8400
  - related K8401
  - related K8402
  - related K8404
  - related K8406
  - related K8409
  - related K8411
  - related K8413
  - related K8414
artifacts:
  - research/experiments/caps-m4row-v4low-20270101/README.md
  - research/experiments/caps-m4row-v4low-20270101/scripts/verify_v4low.py
  - research/experiments/caps-m4row-v4low-20270101/output/v4low_verification.json
  - research/experiments/caps-m4row-v4low-20270101/MANIFEST.sha256
scope: |
  K8415 (V4-LOW-J10) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第10スライス j=11 (k = a−10) を全称証明する。導出は同一の j 一般化
  EXP-POLY 機械 (K8401): v 固定での a 補間 (次数 22・46 元連立・
  完全 Fractions・42 v 値) + out-of-sample 検証 (a ∈ {50,55,60}) +
  係数毎の v 当てはめ (derive_j11_main.py、per-v solve キャッシュ
  j11_cache.json 付き、a_start = j−1 = 10 の k=0 列)。engine tie は
  pin 前 222/222。

  **Theorem V4-LOW-J11 (2 変数全称)**: 全整数 a ≥ 13, v ≥ 4:
  d_{a−10}(0)|(a,v) > 0。a = 12 行は主張に含まない: k = 2 で
  T2-EXACT (K8409) の帯 v ≤ (12−3)//2 = 4 により
  d_2(0)|(12,4) = 0 (v ≥ 5 で正)。**K8415 で確立したスライス
  ドメイン則 a ≥ j−1+⌈(j−1)/4⌉ の最初の予言検証**: j=11 では
  ⌈10/4⌉ = 3 で a ≥ 13 が予言され、実際に JSHIFT[11] = (13,4) で
  証明書が乗った (k=3 行 a=13 の帯上限 (13−4)//3 = 3 < 4)。
  構造は j パターンを維持: p₁₁ = 13、FACT₁₁ =
  ∏_{i=1}^{10}(a−i)·(v−1)(v+1)¹⁵、L₁₁ = (D₁₁/2)·v¹⁰(v+1)¹⁰
  (D₁₁ = 735746457600 = 2·D₁₀ — D₉ = 2·D₈ から D₁₀ = 132·D₉ で
  一度崩れた倍加パターンが復活)。N̂₁₁ = L₁₁·2v²(v+1)⁵·
  d_{a−10}(0)/(a−10)! = (v+1)^a·A₁₁ − v^a·B₁₁、A₁₁ = v¹³·R₁₁
  (286 単項式・a次数 22・v次数 14)、B₁₁ = FACT₁₁·W₁₁ (W₁₁ 152
  単項式・a次数 12・v次数 11)。

  **構造的発見 — R_j の a-root 法則 (j=11 で確定継続)**: R₁₁ は
  7連続根 (a−4)..(a−10) を持つ (v 恒等で厳密検証)。a-root 法則
  ∏_{i=4}^{j−1}(a−i) は j ∈ {5..11} で pinned。

  **k=2 角の第2の退化モード**: j=10 では自然境界角 (11,4) で両
  シフトとも全係数非負かつ定数項 0 だったが、j=11 の k=2 角
  (12,4) では両シフトに負係数が現れる (R₁₁ に 9 個・G'₁ に 12 個)
  かつ定数項 0。いずれも T2-EXACT 構造的ゼロ d_2(0)|(12,4) = 0
  の反映で、証明書は (13,4) に置く。

  **証明**: (1) R₁₁ > 0 — (13,4) 基底で直接シフトし全係数非負
  (343 係数・定数項 1,169,606,255,214,329,856,000,000)。
  (2) TRUNC 切り上げ m=1 (hand・二項定理。A₁₁ > 0 と m=1 ≤ a
  (a ≥ 13) より有効)。(3) G'₁ > 0 — (13,4) 基底・全係数非負
  (670 係数・定数項 1,323,590,982,225,251,803,676,540,928,000,000)。
  よって N̂₁₁ ≥ v^{a−1}·G'₁ > 0。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2)
  → 1 (j=3..11)。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + K8405 (j=5) + K8408
  (j=6,7) + K8410 (j=8) + K8412 (j=9) + K8415 (j=10) + 本項目
  (j=11) により、v ≥ 4 の t=0 列は k ∈ {a−10, …, a} の11スライスで
  厳密正 (全称。j=10 は a ≥ 12、j=11 は a ≥ 13、各 k=2 行は
  T2-EXACT、j ≤ 9 は従来どおり)。LOW-DIAG-NONNEG-V4 の残る未解決は
  j ≥ 12 のスライスのみ (k ∈ {0,1,2,3,4,5} は K8404/K8409/K8411/
  K8413/K8414 (T5-EXACT、a=6 の v ∈ {1,2} 負例外込み) で完全決定済み)。
  次の候補: (a) j=12 (次数 24・50 元連立、予想 R₁₂ は8連続根
  (a−4)..(a−11)、スライスドメイン則により JSHIFT[12] = (14,4)
  の見込み: ⌈11/4⌉ = 3 で a ≥ 14、k=2 行 a=13 の帯上限
  (13−3)//2 = 5 ≥ 4 で v ∈ {4,5} に構造的ゼロ)、(b) 一般 k の
  Tk-EXACT (帯外追加ゼロなし; k ≥ 6 が open)、(c) R_j a-root 法則
  ∏_{i=4}^{j−1}(a−i) の説明。

evidence: |
  K8403/…/K8415 kit の postscript 6 拡張として出版:
  research/experiments/caps-m4row-v4low-20270101/ の
  verify_v4low.py を j=11 に拡張 (R₁₁/W₁₁ 表 pin・G2 2322
  (10 スライス、j=11 は a ∈ [10,22] の k ≥ 0 列で engine tie)・
  G3/G4 j=11 追加 (G4 恒等式格子 24×28、シフト点 JSHIFT[11]=
  (13,4))・G5 統合 k-rule センサス (コード不変、深部 j=11 行は
  a ≥ 13 で定理被覆・a=12 行は k=2 T2-EXACT ルールで (12,4)
  構造的ゼロを含めて ground truth)・G6 に S(n+10,n) 追加 (分母
  367873228800 = D₁₀)・G7 不変)。
  7 ゲート ALL PASS (~13.6 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  捏造テスト 10 種 fail-closed 確認 (R₁₁ 係数 +1・W₁₁ 係数 +1・
  JSHIFT₁₁ (13,4)→(12,4)・R_CONST₁₁ +1・G_CONST₁₁ +1・FACT₁₁
  指数 15→14・L₁₁ 定数 +1・JM₁₁ → 2・S(n+10,n) 定数項 768→769・
  JP₁₁ → 12、いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J11 は 2 変数全称定理。エピステミック階層は
  K8403/…/K8415 と同一: (i) N-form は代数恒等式 (機械格子一致)、
  (ii) R₁₁/G'₁ > 0 は完全整数機械検証付き shifted-basis 証明書
  (全係数非負 + 定数項正・シフト点 (13,4))、(iii) TRUNC 切り上げと
  v^{a−m} スケーリングは hand proof、(iv) センサスの k≥3 正値性は
  有限証拠と明示 (k=0..5 は K8404/K8409/K8411/K8413/K8414 の
  全称構造則)。a=12 行の d_2(0)|(12,4) = 0 は T2-EXACT (K8409)
  の全称帰結であり、本項目の主張域 (a ≥ 13) はこれと衝突しない。
  スライスドメイン則の必要方向は DK-ZEROS (K8406) から全称的に
  従い、j=11 はその最初の予言検証となった (十分方向は本証明書)。
  R_j の a-root 法則は j ∈ {5..11} の pinned 表に対する厳密な
  有限事実であり、一般 j への全称主張は予想として区別する。
  主張は j = 11 に限定し j ≥ 12 には拡張しない。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
