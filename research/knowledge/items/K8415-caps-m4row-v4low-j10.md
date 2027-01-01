---
id: K8415
title: "CAPS クロス除数問題 t=0 列 v≥4 側の第9スライス全称化: Theorem V4-LOW-J10 (全整数 a ≥ 12, v ≥ 4 で d_{a−9}(0)|(a,v) > 0) — j=10 N-form (N̂₁₀ = (v+1)^a·v¹²R₁₀ − v^a·FACT₁₀W₁₀、FACT₁₀ = (a−9)…(a−1)(v−1)(v+1)¹⁴、L₁₀ = 183936614400v⁹(v+1)⁹) + R₁₀/G'₁ 直接シフト証明書・シフト点 (12,4) (定数項 178,230,959,481,028,608,000,000 / 46,459,493,051,591,437,737,525,248,000,000) + TRUNC m=1。自然境界 (11,4) で両シフト全非負かつ定数項 0 という新現象 (T2-EXACT 構造的ゼロ d_2(0)|(11,4)=0 と N-form で整合) — 初めてスライスの k=2 角が v≥4 側に達し、スライス j の v≥4 側最大全称域が a ≥ j−1+⌈(j−1)/4⌉ で律されることを特定。R_j の a-root 法則 ∏_{i=4}^{j−1}(a−i) が j∈{5..10} で確定 (j=10 は6連続根)。M-DESCENT 4,2,1,1,1,1,1,1,1,1。K8402+K8403+K8405+K8408+K8410+K8412+本項目で k∈{a−9..a} の10スライス全称正 (j=10 は a=11 行を T2-EXACT に委ねる)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, low-diag-nonneg-v4, k8412-v4low-extension, structural-zero, closed-form, root-law, slice-domain-law]
relations:
  - extends K8412
  - extends K8410
  - extends K8408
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
  K8412 (V4-LOW-J9) に続き、Conjecture LOW-DIAG-NONNEG-V4 (K8400) の
  第9スライス j=10 (k = a−9) を全称証明する。導出は同一の j 一般化
  EXP-POLY 機械 (K8401): v 固定での a 補間 (次数 20・42 元連立・
  完全 Fractions・42 v 値) + out-of-sample 検証 (a ∈ {50,55,60}) +
  係数毎の v 当てはめ (derive_j10_main.py、per-v solve キャッシュ
  j10_cache.json 付き。derive_tables の a_start=8 ハードコードを
  j−1=9 (k=0 列) に修正)。engine tie は pin 前 222/222。

  **Theorem V4-LOW-J10 (2 変数全称)**: 全整数 a ≥ 12, v ≥ 4:
  d_{a−9}(0)|(a,v) > 0。**a = 11 行は主張に含まれない**: この行は
  k = 2 で、T2-EXACT (K8409) の帯 v ≤ (11−3)//2 = 4 により
  d_2(0)|(11,4) = 0 (v ≥ 5 で正)。これは初めてスライスの k=2 角が
  v ≥ 4 側に到達したケース (j ≤ 9 では k=2 行 a=j+1 の帯上限
  (j−2)//2 ≤ 3)。一般則: スライス j の行 k の帯上限は (j−2)//k
  (DK-ZEROS) なので、v ≥ 4 側での厳密正値性は k ≥ ⌈(j−1)/4⌉ を
  必要とし、スライス j の v ≥ 4 側最大全称域は
  a ≥ j−1+⌈(j−1)/4⌉ から始まる (j=10 では a ≥ 12)。
  構造は j パターンを維持: p₁₀ = 12、FACT₁₀ =
  ∏_{i=1}^{9}(a−i)·(v−1)(v+1)¹⁴、L₁₀ = (D₁₀/2)·v⁹(v+1)⁹
  (D₁₀ = 367873228800)。N̂₁₀ = L₁₀·2v²(v+1)⁵·d_{a−9}(0)/(a−9)! =
  (v+1)^a·A₁₀ − v^a·B₁₀、A₁₀ = v¹²·R₁₀ (245 単項式・a次数 20・
  v次数 13)、B₁₀ = FACT₁₀·W₁₀ (W₁₀ 128 単項式・a次数 11・v次数 10)。

  **構造的発見 — R_j の a-root 法則 (j=10 で確定継続)**: R₁₀ は
  6連続根 (a−4)(a−5)(a−6)(a−7)(a−8)(a−9) を持つ (v 恒等で厳密
  検証)。a-root 法則 ∏_{i=4}^{j−1}(a−i) は j ∈ {5..10} で pinned。

  **新現象 — 自然境界での証明書退化**: (11,4) (k = a−9 ≥ 2 ⟺
  a ≥ 11) では R₁₀ 直接シフト・G'₁ シフトとも全係数非負だが
  定数項が 0 (R₁₀(11,4) = G'₁(11,4) = 0)。これは T2-EXACT 構造的
  ゼロ d_2(0)|(11,4) = 0 の N-form での反映であり、証明書が
  境界角で退化する初のケース。証明書は (12,4) に置く (k ≥ 3 行)。
  さらに (11,5)/(11,6) の G'₁ シフトも全非負・定数項正で、
  a=11 行の v ≥ 5 が T2-EXACT と整合する。

  **証明**: (1) R₁₀ > 0 — (12,4) 基底で直接シフトし全係数非負
  (292 係数・定数項 178,230,959,481,028,608,000,000)。(2) TRUNC
  切り上げ m=1 (hand・二項定理。A₁₀ > 0 と m=1 ≤ a (a ≥ 12) より
  有効)。(3) G'₁ > 0 — (12,4) 基底・全係数非負 (570 係数・定数項
  46,459,493,051,591,437,737,525,248,000,000)。よって
  N̂₁₀ ≥ v^{a−1}·G'₁ > 0。

  **観測 M-DESCENT (更新・有限探索事実)**: m = 4 (j=1) → 2 (j=2)
  → 1 (j=3..10)。D_j のパターン: D₈ = 2·D₇ は継続せず
  D₁₀ = 367873228800 (= 132·D₉)。

  **接続**: K8402 (j=1) + K8403 (j=2,3,4) + K8405 (j=5) + K8408
  (j=6,7) + K8410 (j=8) + K8412 (j=9) + 本項目 (j=10) により、
  v ≥ 4 の t=0 列は k ∈ {a−9, …, a} の10スライスで厳密正
  (全称。j=10 は a ≥ 12、a=11 行は T2-EXACT、j ≤ 7 は a = 8 行も、
  j=8 は a = 9 行も、j=9 は a = 10 行も従来どおり)。
  LOW-DIAG-NONNEG-V4 の残る未解決は j ≥ 11 のスライスのみ
  (k ∈ {0,1,2,3,4,5} は K8404/K8409/K8411/K8413/K8414 (T5-EXACT、
  a=6 の v ∈ {1,2} 負例外込み) で完全決定済み)。
  次の候補: (a) j=11 (次数 22・46 元連立、予想 R₁₁ は7連続根
  (a−4)..(a−10)、ただし k=2 行 a=12 の帯上限 (12−3)//2 = 4 で
  v=4 に構造的ゼロ → JSHIFT[11] は (13,4) になる見込み)、
  (b) 一般 k の Tk-EXACT (帯外追加ゼロなし; DK-ZEROS の帯ゼロは
  一般 k 既証明、k ≤ 5 は T2/T3/T4/T5-EXACT で完了、k ≥ 6 が
  open)、
  (c) R_j a-root 法則 ∏_{i=4}^{j−1}(a−i) の説明。

evidence: |
  K8403/…/K8412 kit の postscript 5 拡張として出版:
  research/experiments/caps-m4row-v4low-20270101/ の
  verify_v4low.py を j=10 に拡張 (R₁₀/W₁₀ 表 pin・G2 2073
  (9 スライス、j=10 は a ∈ [9,22] の k ≥ 0 列で engine tie)・
  G3/G4 j=10 追加 (G4 恒等式格子 22×27、シフト点は JSHIFT で
  per-j、JSHIFT[10]=(12,4))・G5 統合 k-rule センサス (2,739 +
  深部 903・コード不変、深部 j=10 行は a ≥ 12 で定理被覆・
  a=11 行は k=2 T2-EXACT ルールで (11,4) 構造的ゼロを含めて
  ground truth、深部に k=2 帯ゼロ 2 件出現)・G6 に S(n+9,n) 追加
  (分母 2786918400 = D₉)・G7 不変)。
  7 ゲート ALL PASS (~8.0 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  捏造テスト 10 種 fail-closed 確認 (R₁₀ 係数 +1・W₁₀ 係数 +1・
  JSHIFT₁₀ (12,4)→(11,4)・R_CONST₁₀ +1・G_CONST₁₀ +1・FACT₁₀
  指数 14→13・L₁₀ 定数 +1・JM₁₀ → 2・S(n+9,n) 定数項 −144→−145・
  JP₁₀ → 11、いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J10 は 2 変数全称定理。エピステミック階層は
  K8403/…/K8412 と同一: (i) N-form は代数恒等式 (機械格子一致)、
  (ii) R₁₀/G'₁ > 0 は完全整数機械検証付き shifted-basis 証明書
  (全係数非負 + 定数項正・シフト点 (12,4))、(iii) TRUNC 切り上げと
  v^{a−m} スケーリングは hand proof、(iv) センサスの k≥3 正値性は
  有限証拠と明示 (k=0..4 は K8404/K8409/K8411/K8413 の全称構造則)。
  a=11 行の d_2(0)|(11,4) = 0 は T2-EXACT (K8409) の全称帰結で
  あり、本項目の主張域 (a ≥ 12) はこれと衝突しない。スライス
  ドメイン則 (v ≥ 4 側で a ≥ j−1+⌈(j−1)/4⌉ が必要) の必要方向は
  DK-ZEROS (K8406) から全称的に従う。R_j の a-root 法則は
  j ∈ {5..10} の pinned 表に対する厳密な有限事実であり、一般 j
  への全称主張は予想として区別する。主張は j = 10 に限定し
  j ≥ 11 には拡張しない。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
