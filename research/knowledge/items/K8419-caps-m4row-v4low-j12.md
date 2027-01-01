---
id: K8419
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第11スライス全称化: Theorem V4-LOW-J12 (全整数 a ≥ 14, v ≥ 4 で d_{a−11}(0)|(a,v) > 0) — j=12 N-form (N̂₁₂ = (v+1)^a·v¹⁴R₁₂ − v^a·FACT₁₂W₁₂、FACT₁₂ = (a−1)…(a−11)(v−1)(v+1)¹⁶、L₁₂ = 12051526975488000 v¹¹(v+1)¹¹、D₁₂ = 32760·D₁₁ で倍加パターン再崩壌) + R₁₂/G'₁ 直接シフト証明書・シフト点 (14,4) (定数項 83,199,048,892,103,817,953,280,000,000 / 402,004,343,306,127,297,089,334,662,922,240,000,000) + TRUNC m=1。スライスドメイン則 a ≥ j−1+⌈(j−1)/4⌉ (K8415) の第2予言検証で JSHIFT[12]=(14,4) が予言どおり決定 (k=2 行 a=13 は帯 (13−3)//2=5 で構造的ゼロ v∈{4,5}、(13,4) は負係数+定数項0、(13,5) は G'₁ 全非負+定数項0 という退化の精緻化)。R_j の a-root 法則 ∏_{i=4}^{j−1}(a−i) が j∈{5..12} で確定 (j=12 は8連続根 (a−4)..(a−11))。M-DESCENT 4,2,1,1,1,1,1,1,1,1,1,1。K8402+K8403+K8405+K8408+K8410+K8412+K8415+K8416+本項目で k∈{a−11..a} の12スライス全称正"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, low-diag-nonneg-v4, k8416-v4low-extension, structural-zero, closed-form, root-law, slice-domain-law]
relations:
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
artifacts:
  - research/experiments/caps-m4row-v4low-20270101/README.md
  - research/experiments/caps-m4row-v4low-20270101/scripts/verify_v4low.py
  - research/experiments/caps-m4row-v4low-20270101/output/v4low_verification.json
  - research/experiments/caps-m4row-v4low-20270101/MANIFEST.sha256
scope: |
  K8416 (V4-LOW-J11) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第11スライス j=12 (k = a−11) を全称証明する。導出は同一の j 一般化
  EXP-POLY 機械 (K8401): v 固定での a 補間 (次数 24・50 元連立・
  完全 Fractions・42 v 値) + out-of-sample 検証 (a ∈ {50,55,60}) +
  係数毎の v 当てはめ (derive_j12_main.py、per-v solve キャッシュ
  j12_cache.json 付き、a_start = j−1 = 11 の k=0 列)。engine tie は
  222/222。

  **Theorem V4-LOW-J12 (2 変数全称)**: 全整数 a ≥ 14, v ≥ 4:
  d_{a−11}(0)|(a,v) > 0。a = 13 行は主張に含まない: k = 2 で
  T2-EXACT (K8409) の帯 v ≤ (13−3)//2 = 5 により
  d_2(0)|(13,4) = d_2(0)|(13,5) = 0 (v ≥ 6 で正)。**K8415 の
  スライスドメイン則 a ≥ j−1+⌈(j−1)/4⌉ の第2予言検証**: j=12 では
  ⌈11/4⌉ = 3 で a ≥ 14 が予言され、実際に JSHIFT[12] = (14,4) で
  証明書が乗った (法則の予言は 2 連続で的中)。構造は j パターンを
  維持: p₁₂ = 14、FACT₁₂ = ∏_{i=1}^{11}(a−i)·(v−1)(v+1)¹⁶、
  L₁₂ = (D₁₂/2)·v¹¹(v+1)¹¹ (D₁₂ = 24103053950976000 = 32760·D₁₁ —
  D₉ = 2·D₈ → D₁₀ = 132·D₉ → D₁₁ = 2·D₁₀ → D₁₂ = 32760·D₁₁ と
  倍加パターンが再崩壊、きれいな法則なし)。N̂₁₂ =
  L₁₂·2v²(v+1)⁵·d_{a−11}(0)/(a−11)! = (v+1)^a·A₁₂ − v^a·B₁₂、
  A₁₂ = v¹⁴·R₁₂ (330 単項式・a次数 24・v次数 15)、
  B₁₂ = FACT₁₂·W₁₂ (W₁₂ 178 単項式・a次数 13・v次数 12)。

  **構造的発見 — R_j の a-root 法則 (j=12 で確定継続)**: R₁₂ は
  8連続根 (a−4)..(a−11) を持つ (v 恒等で厳密検証)。a-root 法則
  ∏_{i=4}^{j−1}(a−i) は j ∈ {5..12} で pinned。

  **k=2 角の退化の精緻化**: j=11 では (12,4) のみが構造的ゼロ
  (帯 4) で両シフトに負係数+定数項0だった。j=12 では帯上限 5 に
  広がり、(13,4) は両シフト負係数 (R₁₂ に 22 個・G'₁ に 30 個)
  +定数項0、(13,5) は G'₁ 全非負+定数項0 と退化モードが場合分け
  される。いずれも T2-EXACT 構造的ゼロの反映で、証明書は (14,4)
  に置く。

  **証明**: (1) R₁₂ > 0 — (14,4) 基底で直接シフトし全係数非負
  (398 係数・定数項 83,199,048,892,103,817,953,280,000,000)。
  (2) TRUNC 切り上げ m=1 (hand・二項定理。A₁₂ > 0 と m=1 ≤ a
  (a ≥ 14) より有効)。(3) G'₁ > 0 — (14,4) 基底・全係数非負
  (778 係数・定数項
  402,004,343,306,127,297,089,334,662,922,240,000,000)。
  よって N̂₁₂ ≥ v^{a−1}·G'₁ > 0。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2)
  → 1 (j=3..12)。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + K8405 (j=5) + K8408
  (j=6,7) + K8410 (j=8) + K8412 (j=9) + K8415 (j=10) + K8416
  (j=11) + 本項目 (j=12) により、v ≥ 4 の t=0 列は
  k ∈ {a−11, …, a} の12スライスで厳密正 (全称。j=10 は a ≥ 12、
  j=11 は a ≥ 13、j=12 は a ≥ 14、各 k=2 行は T2-EXACT、
  j ≤ 9 は従来どおり)。LOW-DIAG-NONNEG-V4 の残る未解決は
  j ≥ 13 のスライスのみ (k ∈ {0,1,2,3,4,5} は K8404/K8409/
  K8411/K8413/K8414 (T5-EXACT、a=6 の v ∈ {1,2} 負例外込み) で
  完全決定済み)。次の候補: (a) j=13 (次数 26・54 元連立、予想
  R₁₃ 9連続根 (a−4)..(a−12)、スライスドメイン則により
  JSHIFT[13] = (15,4) の見込み: ⌈12/4⌉ = 3 で a ≥ 15、k=2 行
  a=14 の帯上限 (14−3)//2 = 5 で v ∈ {4,5} に構造的ゼロ)、
  (b) 一般 k の Tk-EXACT (0820z 並走が T6-EXACT (K8418) を出版済み
  のため k ≤ 6 は完了、k ≥ 7 が open)、(c) R_j a-root 法則の説明。

evidence: |
  K8403/…/K8416 kit の postscript 7 拡張として出版:
  research/experiments/caps-m4row-v4low-20270101/ の
  verify_v4low.py を j=12 に拡張 (R₁₂/W₁₂ 表 pin・G2 2462
  (11 スライス、j=12 は a ∈ [11,22] の k ≥ 0 列で engine tie)・
  G3/G4 j=12 追加 (G4 恒等式格子 26×30、シフト点 JSHIFT[12]=
  (14,4))・G5 統合 k-rule センサスの deep ループを j ∈ {8..12} に
  拡張 (深部 j=12 行は a ≥ 14 で定理被覆・a=13 行は k=2 T2-EXACT
  ルールで (13,4),(13,5) 構造的ゼロを含めて ground truth)・G6 に
  S(n+11,n) 追加 (分母 735746457600 = D₁₁、閉形式
  n(n+1)…(n+11)(9n¹⁰+165n⁹+990n⁸+1914n⁷−847n⁶−3179n⁵+2904n⁴
  +1100n³−2288n²+768n)/735746457600 を Fractions で導出し
  n ∈ [1,59] で恒等式確認)・G7 不変)。
  7 ゲート ALL PASS (~20.3 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  捏造テスト 10 種 fail-closed 確認 (R₁₂ 係数 +1・W₁₂ 係数 +1・
  JSHIFT₁₂ (14,4)→(13,4)・R_CONST₁₂ +1・G_CONST₁₂ +1・FACT₁₂
  指数 16→15・L₁₂ 定数 +1・JM₁₂ → 2・S(n+11,n) 定数項 768→769・
  JP₁₂ → 13、いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J12 は 2 変数全称定理。エピステミック階層は
  K8403/…/K8416 と同一: (i) N-form は代数恒等式 (機械格子一致)、
  (ii) R₁₂/G'₁ > 0 は完全整数機械検証付き shifted-basis 証明書
  (全係数非負 + 定数項正・シフト点 (14,4))、(iii) TRUNC 切り上げと
  v^{a−m} スケーリングは hand proof、(iv) センサスの k≥3 正値性は
  有限証拠と明示 (k=0..5 は K8404/K8409/K8411/K8413/K8414 の
  全称構造則)。a=13 行の d_2(0)|(13,4) = d_2(0)|(13,5) = 0 は
  T2-EXACT (K8409) の全称帰結であり、本項目の主張域 (a ≥ 14) は
  これと衝突しない。スライスドメイン則の必要方向は DK-ZEROS
  (K8406) から全称的に従い、j=11・j=12 で予言が 2 連続で的中
  (十分方向は各 j の証明書)。R_j の a-root 法則は j ∈ {5..12} の
  pinned 表に対する厳密な有限事実であり、一般 j への全称主張は
  予想として区別する。主張は j = 12 に限定し j ≥ 13 には拡張
  しない。verdicts は不消費。全行 adoption-pending scratch。
  WIN/LOSS 判定は chain owner 専権。
