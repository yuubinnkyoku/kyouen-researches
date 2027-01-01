---
id: K8407
title: "CAPS クロス除数問題 NumL_a(a,t,v) の完全符号決定 (t ≤ 8): Theorem TT-POSITIVITY-T18 (全称: t ∈ [1,8], a ≥ max(6,t+1) で v ≥ ⌊(a−1−t)/t⌋+1 なら NumL_a(a,t,v) > 0) — K8406 TT-POSITIVITY 予想の t ∈ [1,8] 全証明 (閾値置換 s := tv−(a−t) と per-(t,i) Taylor 基底証明書・例外 (t+1,t) 4件の s_min 閉包)・BOARD-ZEROS と合わせ NumL_a(a,t,v) の整数 v ≥ 0 全域の符号が t ≤ 8 で完全決定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, sign-structure, positivity, taylor-certificate, threshold-substitution, hand-proof, t0-column, low-diag-nonneg-v4, k8406-conjecture-resolution]
relations:
  - proves-conjecture-of K8406
  - depends-on K8406
  - related K8404
  - related K8400
artifacts:
  - research/experiments/caps-m4row-ttpositivity-20270101/README.md
  - research/experiments/caps-m4row-ttpositivity-20270101/scripts/verify_ttpositivity.py
  - research/experiments/caps-m4row-ttpositivity-20270101/output/ttpositivity_verification.json
  - research/experiments/caps-m4row-ttpositivity-20270101/MANIFEST.sha256
scope: |
  K8406 が予想として残した TT-POSITIVITY (一般 t) を t ∈ [1,8] で全証明し、
  NumL_a(a,t,v) の符号を整数 v ≥ 0 全域で完全決定する。

  **Theorem TT-POSITIVITY-T18 (全称)**: 全整数 t ∈ [1,8]・a ≥ max(6, t+1) で
    v ≥ ⌊(a−1−t)/t⌋+1 ⟹ NumL_a(a,t,v) > 0。
  K8406 BOARD-ZEROS (v ≤ ⌊(a−1−t)/t⌋ で = 0) と合わせ、t ≤ 8 では
    NumL_a(a,t,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−1−t)/t⌋、超えで厳密正
  が全称成立 (整数 v ≥ 0 全域の完全符号決定)。

  証明構造 (hand + 機械完全証明書):
  (H1) K8406 T-FACTOR: NumL = W·Q、W = ∏_{m=0}^{a−1−t}(tv−m)、deg_v Q = t−1。
  (H2) 閾値置換 s := tv−(a−t)。整数 v で v ≥ ⌊(a−1−t)/t⌋+1 ⟺ s ≥ 0、
    そのとき W > 0 (各因子 tv−m ≥ (a−t)−(a−1−t) = 1)。よって
    NumL > 0 ⟺ P_t(a,s) := t^{t−1}·Q_{a,t}((a−t+s)/t) > 0。
    P_t は s の t−1 次多項式で、s^i の係数 c_{t,i}(a) は a の ≤ t 次
    整数多項式 (pin 済み・G1 で2変数恒等式として完全検証: 格子 (t+2)×(t+1)
    が pin 次数 (t, t−1) を超え完全)。
  (M2) 各 (t,i) に整数基底 b ∈ [6,14] の Taylor 証明書が存在:
    c_{t,i}(b+x) の全係数 ≥ 0 かつ定数項 > 0 ⟹ 全 a ≥ b で c_{t,i}(a) > 0
    (全称)。よって s ≥ 0・a ≥ A_t := max_i b_{t,i} で P_t(a,s) > 0。
    判明した基底: t ≤ 4 は全て 6 (自明因数分解と整合)・t=5: A=7・
    t=6: A=8・t=7: A=9・t=8: A=10。
  (M3) max(6,t+1) ≤ a < A_t を満たす組は (a,t) = (t+1,t), t ∈ [5,8] の
    4件のみ。各々で P_t(t+1, s) が s_min = t−1 (最小の許容 s) で
    Taylor 証明書を持ち、例外が全て閉じる: (6,5)@4・(7,6)@5・(8,7)@6・
    (9,8)@7 (全 Taylor 係数が正)。
  (M4) 独立整数 engine で完全符号決定の有限再確認 (G4)・W > 0 の再確認 (G5)。

  **方法論的注記**: 閾値置換で Q の s-係数が因数分解されやすくなる
  (t ≤ 4 では 768(a−3)(2a−11) 等の自明正因数分解)、一般 t では
  Taylor 基底証明書が機械探索で見つかる。同一手法は t ≥ 9 にも適用可能
  (per-t 証明)。t に一様な証明には c_{t,i} の構造的上界が必要 (開放)。

evidence: |
  検証 kit research/experiments/caps-m4row-ttpositivity-20270101/
  (README.md + scripts/verify_ttpositivity.py +
  output/ttpositivity_verification.json + MANIFEST.sha256):
  5 ゲート + 6 捏造テスト ALL PASS (~0.8 秒)・決定論的・stdlib のみ・
  完全数 (Fraction)・fail-closed。
  G1-SUBST 328 (pin 済み s-係数 c_{t,i}(a) と T-FACTOR Q 公式の2変数
  恒等式を格子で完全検証: 格子 (t+2)×(t+1) > pin 次数 (deg_a ≤ t,
  deg_s = t−1)・t ∈ [1,8] 各々で完全証明) /
  G2-CERTS (各 (t,i) の Taylor 基底証明書を [6,14] で決定論的探索・
  全件発見・t ≤ 4 は全て 6 と assert) /
  G3-EXCEPT (例外 (6,5),(7,6),(8,7),(9,8) を s_min = 4,5,6,7 で閉包・
  全 Taylor 係数正) /
  G4-ENGINE 19,736 正値・違反 0 (完全符号決定を独立 engine で
  t ∈ [1,8] × a ∈ [max(6,t+1),45] × v ∈ [0,70] で再確認) /
  G5-WPOS 9,734 (W > 0 の engine 再確認)。
  捏造テスト6種 fail-closed 確認 (pin 汚染・engine +1・しきい値 +1・
  pin 符号反転 (証明書不存在)・s_min 汚染・W 因子追加、いずれも検出)。
  独立経路: sympy による s-係数導出・因数分解・Taylor 係数の事前照合
  (log 参照)。check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem TT-POSITIVITY-T18 は全称定理。証明の位置づけ:
  (i) 構造 (H1/H2) は hand proof (H1 は K8406 出版済み)、
  (ii) s-係数の恒等式 (G1) は t ∈ [1,8] 各々で2変数多項式として完全、
  (iii) Taylor 証明書 (G2/G3) は各々全称 (a ≥ 基底の全範囲)・
  機械が完全数で係数を検証、(iv) G4/G5 は独立 engine による有限支持
  (証明の本体ではない)。t ≥ 9 への拡張は予想として残す
  (手法は per-t でそのまま適用可能)。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
