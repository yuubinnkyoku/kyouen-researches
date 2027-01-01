---
id: K8403
title: "CAPS クロス除数問題 t=0 列 v≥4 側の下方向 3 スライス全称化: Theorem V4-LOW-J234 (全整数 a ≥ 8, v ≥ 4, j ∈ {2,3,4} で d_{a+1−j}(0)|(a,v) > 0、すなわち k = a−1, a−2, a−3 で厳密正) — j スライス N-form (N̂_j = (v+1)^a·v^{p_j}·R_j − v^a·FACT_j·W_j) + R_j>0 証明書 + TRUNC 切り上げ (m = 2, 1, 1) + G'_m>0 証明書。K8400 Conjecture LOW-DIAG-NONNEG-V4 の最初の 3 スライス全称確定と m の j 単調減少 (4→2→1→1) の観測"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, near-diagonal-stirling, low-diag-nonneg-v4, k8402-v4-da-pos-extension, closed-form]
relations:
  - extends K8402
  - related K8400
  - related K8401
artifacts:
  - research/experiments/caps-m4row-v4low-20270101/README.md
  - research/experiments/caps-m4row-v4low-20270101/scripts/verify_v4low.py
  - research/experiments/caps-m4row-v4low-20270101/output/v4low_verification.json
  - research/experiments/caps-m4row-v4low-20270101/MANIFEST.sha256
scope: |
  K8402 DA-SIGN-COMPLETE で t=0 列の帯上端 k=a (j=1) の符号は 2 変数全称
  確定した (v ≥ 4, a ≥ 8 で正)。残る K8400 Conjecture LOW-DIAG-NONNEG-V4
  (v ≥ 4, a ≥ 8 で全 k ≤ a について d_k(0) ≥ 0) のうち、下方向の
  j = 2, 3, 4 スライス (k = a−1, a−2, a−3) を全称証明する。

  **j スライス N-form (代数恒等式)**: N_j := 2v²(v+1)⁵·d_{a+1−j}(0)/(a+1−j)! =
  (v+1)^a·P_j + v^a·Q_j。正のクリアリング因子 L_j で
  N̂_j = L_j·N_j = (v+1)^a·A_j − v^a·B_j、A_j = v^{p_j}·R_j (p = 4,5,6)、
  B_j = FACT_j·W_j、FACT_2 = (a−1)(v+1)⁶、FACT_3 = (a−2)(a−1)(v−1)(v+1)⁷、
  FACT_4 = (a−3)(a−2)(a−1)(v−1)(v+1)⁸、L = 12v(v+1) / 24v²(v+1)² /
  2880v³(v+1)³。R_j, W_j は pin 済み整数 2 変数多項式 (R₂ 24・W₂ 11・
  R₃ 42・W₃ 16・R₄ 62・W₄ 26 単項式)。導出は K8401 の上位係数機械
  (derive_top: σ 機械) + 近対角 Stirling 多項式
  S(n+2,n) = n(n+1)(n+2)(3n+1)/24、S(n+3,n) = n²(n+1)²(n+2)(n+3)/48、
  S(n+4,n) = n(n+1)(n+2)(n+3)(n+4)(15n³+30n²+5n−2)/5760
  (G6 で厳密漸化式と照合)。

  **Theorem V4-LOW-J234 (2 変数全称)**: 全整数 a ≥ 8, v ≥ 4, j ∈ {2,3,4}:
  d_{a+1−j}(0)|(a,v) > 0。証明: (1) R_j > 0 ((8,4) 基底 Taylor 証明書・
  全係数非負・定数項 3,296,832 / 229,090,752 / 365,832,460,800) → A_j > 0。
  (2) TRUNC 切り上げ (二項定理・切り捨て項正・hand proof) で
  N̂_j = v^a[(1+1/v)^a·A_j − B_j] ≥ v^{a−m}·G'_m。
  (3) G'_m > 0 ((8,4) 基底証明書・全係数非負・定数項 37,818,326,784
  (j=2, 2v²G'₂) / 497,612,160,576 / 6,308,757,113,241,600)。
  m = 2 (j=2)・m = 1 (j=3,4)。C(a,2) = a(a−1)/2 が有理なので j=2 は
  2v²·G'₂ を整数多項式として pin。

  **観測 (M-DESCENT・有限探索事実)**: 切り上げ次数 m は深さとともに
  単調減少: m = 4 (j=1, K8402) → m = 2 (j=2) → m = 1 (j=3) → m = 1 (j=4)。
  深いスライスほど (v+1)^a 項が支配的になる構造と整合。
  m ≤ 1 での失敗・成功の境界は探索事実として記録 (必要性は主張しない)。

  **有限証拠 (G5・定理外)**: (a) j ∈ {2,3,4}: a ∈ [6,30] × v ∈ [4,15]
  (a ∈ {6,7} 境界を含む) + 大粒点 (100,4),(100,30),(60,50) まで全て正。
  (b) 深部センサス j ∈ {5..8}, a ∈ [8,40] × v ∈ [4,10]: 全て非負。
  ゼロは構造的 k=1 ゼロ (d_1(0) = 0、盤面恒等式由来) のみ
  (j=8, a=8, v ∈ {4,5,6})。(8,7) では t=1 盤面恒等式が退化し
  d_1(0)|(8,7) > 0。これは LOW-DIAG-NONNEG-V4 の残りスライスの有限証拠で
  あり定理ではない。

  **接続**: K8402 (j=1) と合わせると v ≥ 4, a ≥ 8 の t=0 列は
  k ∈ {a−3, a−2, a−1, a} の 4 スライスで厳密正 (全称)。LOW-DIAG-NONNEG-V4
  の残る未解決は j ≥ 5 のスライス (j=5 は e_{a−4} が必要で σ 機械の
  現行範囲 (sig_1..sig_4) を超える) と k ∈ {0,1} の構造的ゼロの正確な
  盤面依存 (退化盤面では d_1(0) > 0 になりうる)。

evidence: |
  検証 kit research/experiments/caps-m4row-v4low-20270101/
  (README.md + scripts/verify_v4low.py + output/v4low_verification.json +
  MANIFEST.sha256): 6 ゲート ALL PASS (~0.8 秒)・決定論的
  (byte-identical 再実行 md5 一致確認)・stdlib のみ・完全数・fail-closed。
  G1-REG 320 (engine 回帰: LEAD-T0 恒等式・d_k≡0 (k≥a+2)・盤面恒等式
  (NumL_a(a,1,v)=0 は v∈{2,3} のみ・K8401/K8402 と同一規約)) /
  G2-NFORM 696 (3 スライスの N̂_j 恒等式を格子 [8,22]×[4,18] +
  大粒点 (100,4),(80,12),(60,20) 等で Fraction 完全一致) /
  G3-RCERT (R₂, R₃, R₄ の (8,4) 基底全係数非負・定数項 pin) /
  G4-GCERT (pin テーブルから整数多項式算術で G'_m を再構成・TRUNC 直接
  式との 12×16 格子恒等確認・(8,4) 基底全係数非負・定数項 pin) /
  G5-CENSUS 918 + 深部 924 (j∈{2,3,4} は a∈[6,30]×v∈[4,15]+大粒点で
  全正・j∈{5..8} は a∈[8,40]×v∈[4,10] で全非負・構造的ゼロは k=1 の
  3 点のみと pin) / G6-STIR 80 (近対角 Stirling 4 公式を厳密漸化式と
  n ∈ [1,20] で照合)。
  捏造テスト 5 種すべて fail-closed 確認: R₂ 係数 96→95 で G2 FAIL・
  G'_₂ 定数項 +1 で G4 FAIL・W₄ 係数 960→961 で G2 FAIL・R₂ 定数項 +1 で
  G3 FAIL・FACT_4 定数項 −6→−7 で G2 FAIL (いずれも exit 1)。
  開示: 初期版で G'_₂ の pin 定数項を証明書探索時の H₂ (v^m 無しの簿記)
  と混同し G4 が FAIL — 構成値 (2v²H₂) に修正。深部センサスの k=1 で
  d_1(0) = 0 を > 0 と誤要求し G5 が FAIL — 構造的ゼロとして正確化
  ((8,7) の退化盤面では d_1(0) > 0 になることをも発見)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem V4-LOW-J234 は 2 変数全称定理。部品のエピステミック階層:
  (i) N-form は代数恒等式 (機械格子一致)、(ii) R_j > 0・G'_m > 0 は
  完全整数機械検証付き shifted-basis 証明書 (全係数非負 + 定数項正 →
  対象領域で正、は hand-checkable な含意)、(iii) TRUNC 切り上げと
  v^{a−m} スケーリングの代入は hand proof、(iv) 有限境界・深部は
  engine センサス (定理外の有限証拠と明示)。
  主張は j ∈ {2,3,4} に限定し、j ≥ 5・k ∈ {0,1} の構造には拡張しない。
  verdicts は不消費。全行 adoption-pending scratch。
  WIN/LOSS 判定は chain owner 専権。
