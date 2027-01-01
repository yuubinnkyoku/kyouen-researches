---
id: K8421
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第12スライス全称化: Theorem V4-LOW-J13 (全整数 a ≥ 15, v ≥ 4 で d_{a−12}(0)|(a,v) > 0) — j=13 N-form (N̂₁₃ = (v+1)^a·v¹⁵R₁₃ − v^a·FACT₁₃W₁₃、FACT₁₃ = (a−1)…(a−12)(v−1)(v+1)¹⁷、L₁₃ = 24103053950976000 v¹²(v+1)¹² = D₁₂ で D₁₃ = 2·D₁₂ と倍加パターン再開) + R₁₃/G'₁ 直接シフト証明書・シフト点 (15,4) (定数項 179,530,991,885,129,487,482,880,000,000 / 3,662,628,759,134,094,552,955,002,059,489,280,000,000) + TRUNC m=1。スライスドメイン則 a ≥ j−1+⌈(j−1)/4⌉ (K8415) の第3予言検証で JSHIFT[13]=(15,4) が予言どおり決定 (3連続的中、k=2 行 a=14 は帯 (14−3)//2=5 で構造的ゼロ v∈{4,5}、(14,4) は両シフト負係数+定数項0、(14,5) は G'₁ 12個負係数+定数項0)。R_j の a-root 法則 ∏_{i=4}^{j−1}(a−i) が j∈{5..13} で確定 (j=13 は9連続根 (a−4)..(a−12))。M-DESCENT 4,2,1,1,1,1,1,1,1,1,1,1,1。K8402+K8403+K8405+K8408+K8410+K8412+K8415+K8416+K8419+本項目で k∈{a−12..a} の13スライス全称正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, low-diag-nonneg-v4, k8419-v4low-extension, structural-zero, closed-form, root-law, slice-domain-law]
relations:
  - extends K8419
  - extends K8416
  - extends K8415
  - extends K8412
  - extends K8410
  - related K8400
  - related K8401
  - related K8402
  - related K8404
  - related K8406
  - related K8409
  - related K8411
  - related K8413
  - related K8414
  - related K8418
artifacts:
  - research/experiments/caps-m4row-v4low-20270101/README.md
  - research/experiments/caps-m4row-v4low-20270101/scripts/verify_v4low.py
  - research/experiments/caps-m4row-v4low-20270101/output/v4low_verification.json
  - research/experiments/caps-m4row-v4low-20270101/MANIFEST.sha256
scope: |
  K8419 (V4-LOW-J12) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第12スライス j=13 (k = a−12) を全称証明する。導出は同一の j 一般化
  EXP-POLY 機械 (K8401): v 固定での a 補間 (次数 26・54 元連立・
  完全 Fractions・42 v 値) + out-of-sample 検証 (a ∈ {50,55,60}) +
  係数毎の v 当てはめ (derive_j13_main.py、per-v solve キャッシュ
  j13_cache.json 付き、a_start = j−1 = 12 の k=0 列)。engine tie は
  222/222。

  **Theorem V4-LOW-J13 (2 変数全称)**: 全整数 a ≥ 15, v ≥ 4:
  d_{a−12}(0)|(a,v) > 0。a = 14 行は主張に含まない: k = 2 で
  T2-EXACT (K8409) の帯 v ≤ (14−3)//2 = 5 により
  d_2(0)|(14,4) = d_2(0)|(14,5) = 0 (v ≥ 6 で正)。**K8415 の
  スライスドメイン則 a ≥ j−1+⌈(j−1)/4⌉ の第3予言検証**: j=13
  では ⌈12/4⌉ = 3 で a ≥ 15 が予言され、実際に JSHIFT[13] =
  (15,4) で証明書が乗った (法則の予言は 3 連続で的中)。構造は
  j パターンを維持: p₁₃ = 15、FACT₁₃ = ∏_{i=1}^{12}(a−i)·
  (v−1)(v+1)¹⁷、L₁₃ = (D₁₃/2)·v¹²(v+1)¹² (L₁₃ = D₁₂ すなわち
  D₁₃ = 2·D₁₂ — D₉ = 2·D₈ → D₁₀ = 132·D₉ → D₁₁ = 2·D₁₀ →
  D₁₂ = 32760·D₁₁ → D₁₃ = 2·D₁₂ と倍加パターンが再開、
  交互に break/resume できれいな法則なし)。N̂₁₃ =
  L₁₃·2v²(v+1)⁵·d_{a−12}(0)/(a−12)! = (v+1)^a·A₁₃ − v^a·B₁₃、
  A₁₃ = v¹⁵·R₁₃ (377 単項式・a次数 26・v次数 16)、
  B₁₃ = FACT₁₃·W₁₃ (W₁₃ 206 単項式・a次数 14・v次数 13)。

  **構造的発見 — R_j の a-root 法則 (j=13 で確定継続)**: R₁₃ は
  9連続根 (a−4)..(a−12) を持つ (v 恒等で厳密検証)。a-root 法則
  ∏_{i=4}^{j−1}(a−i) は j ∈ {5..13} で pinned。

  **k=2 角の退化 (j=12 と同形状)**: (14,4) は両シフト負係数
  (R₁₃ に 37 個・G'₁ に 59 個) +定数項0、(14,5) は G'₁ 12個負係数
  +定数項0。いずれも T2-EXACT 構造的ゼロ
  d_2(0)|(14,4) = d_2(0)|(14,5) = 0 の反映で、証明書は (15,4) に置く。

  **証明**: (1) R₁₃ > 0 — (15,4) 基底で直接シフトし全係数非負
  (457 係数・定数項 179,530,991,885,129,487,482,880,000,000)。
  (2) TRUNC 切り上げ m=1 (hand・二項定理。A₁₃ > 0 と m=1 ≤ a
  (a ≥ 15) より有効)。(3) G'₁ > 0 — (15,4) 基底・全係数非負
  (894 係数・定数項
  3,662,628,759,134,094,552,955,002,059,489,280,000,000)。
  よって N̂₁₃ ≥ v^{a−1}·G'₁ > 0。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2)
  → 1 (j=3..13)。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + K8405 (j=5) + K8408
  (j=6,7) + K8410 (j=8) + K8412 (j=9) + K8415 (j=10) + K8416
  (j=11) + K8419 (j=12) + 本項目 (j=13) により、v ≥ 4 の t=0 列は
  k ∈ {a−12, …, a} の13スライスで厳密正 (全称。j=10 は a ≥ 12、
  j=11 は a ≥ 13、j=12 は a ≥ 14、j=13 は a ≥ 15、各 k=2 行は
  T2-EXACT、j ≤ 9 は従来どおり)。LOW-DIAG-NONNEG-V4 の残る未解決は
  j ≥ 14 のスライスのみ (k ∈ {0,1,2,3,4,5,6,7} は K8404/K8409/
  K8411/K8413/K8414/K8418 (T6-EXACT)/K8420 (T7-EXACT、出版前
  チェックで 0820z 並走の出版を確認) で決定済み)。次の候補:
  (a) j=14 (次数 28・58 元連立、予想 R₁₄ 10連続根 (a−4)..(a−13)、
  スライスドメイン則により JSHIFT[14] = (15,4) の見込み: ⌈13/4⌉ = 4
  で a ≥ 15、ただし k=3 行 a=15 の帯上限 (15−4)//3 = 3 < 4 で
  (15,4) は使えるか、k=2 行 a=14 の帯上限 5 で v ∈ {4,5} 構造的
  ゼロ、k=4 行 a=16 の帯上限 (16−5)//4 = 2 < 4)、(b) 一般 k の
  Tk-EXACT (0820z 並走が T7-EXACT (K8420) まで出版済みのため
  k ≤ 7 は完了、k ≥ 8 が open)、(c) R_j a-root 法則の説明。

evidence: |
  K8403/…/K8419 kit の postscript 8 拡張として出版:
  research/experiments/caps-m4row-v4low-20270101/ の
  verify_v4low.py を j=13 に拡張 (R₁₃/W₁₃ 表 pin・G2 2634
  (12 スライス、j=13 は a ∈ [12,22] の k ≥ 0 列で engine tie)・
  G3/G4 j=13 追加 (G4 恒等式格子 28×32、シフト点 JSHIFT[13]=
  (15,4))・G5 統合 k-rule センサスの deep ループを j ∈ {8..13} に
  拡張 (深部 j=13 行は a ≥ 15 で定理被覆・a=14 行は k=2 T2-EXACT
  ルールで (14,4),(14,5) 構造的ゼロを含めて ground truth)・G6 に
  S(n+12,n) 追加 (分母 24103053950976000 = D₁₂、閉形式
  n(n+1)…(n+12)(12285n¹¹+270270n¹⁰+2027025n⁹+5495490n⁸
  +315315n⁷−12882870n⁶+5760755n⁵+14444430n⁴−15875860n³
  +2037672n²+3327584n−1061376)/24103053950976000 を Fractions
  で導出し n ∈ [1,59] で恒等式確認)・G7 不変)。
  7 ゲート ALL PASS (~31.9 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  捏造テスト 10 種 fail-closed 確認 (R₁₃ 係数 +1・W₁₃ 係数 +1・
  JSHIFT₁₃ (15,4)→(14,4)・R_CONST₁₃ +1・G_CONST₁₃ +1・FACT₁₃
  指数 17→16・L₁₃ 定数 +1・JM₁₃ → 2・S(n+12,n) 定数項
  −1061376→−1061375・JP₁₃ → 14、いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J13 は 2 変数全称定理。エピステミック階層は
  K8403/…/K8419 と同一: (i) N-form は代数恒等式 (機械格子一致)、
  (ii) R₁₃/G'₁ > 0 は完全整数機械検証付き shifted-basis 証明書
  (全係数非負 + 定数項正・シフト点 (15,4))、(iii) TRUNC 切り上げと
  v^{a−m} スケーリングは hand proof、(iv) センサスの k≥3 正値性は
  有限証拠と明示 (k=0..7 は K8404/K8409/K8411/K8413/K8414/K8418/K8420 の
  全称構造則)。a=14 行の d_2(0)|(14,4) = d_2(0)|(14,5) = 0 は
  T2-EXACT (K8409) の全称帰結であり、本項目の主張域 (a ≥ 15) は
  これと衝突しない。スライスドメイン則の必要方向は DK-ZEROS
  (K8406) から全称的に従い、j=11・j=12・j=13 で予言が 3 連続で
  的中 (十分方向は各 j の証明書)。R_j の a-root 法則は
  j ∈ {5..13} の pinned 表に対する厳密な有限事実であり、一般 j
  への全称主張は予想として区別する。主張は j = 13 に限定し
  j ≥ 14 には拡張しない。verdicts は不消費。全行 adoption-pending
  scratch。WIN/LOSS 判定は chain owner 専権。
