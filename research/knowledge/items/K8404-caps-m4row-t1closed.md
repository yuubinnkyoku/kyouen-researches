---
id: K8404
title: "CAPS クロス除数問題 t=1 盤面恒等式の完全閉形式: Theorem T1-CLOSED-FORM (全整数 a ≥ 4, v で NumL_a(a,1,v) = 3(a−5)·∏_{i=0}^{a−2}(v−i)、t=0 恒等式と合わせて d_1(0)|(a,v) の厳密閉形式) + Corollary T1-THRESHOLD (a ≥ 6 で d_1(0) = 0 ⟺ 0 ≤ v ≤ a−2、v ≥ a−1 で厳密正) — t=1 恒等式の退化は正確に v = a−1 (K8403 の (8,7) 観察の全称一般化)・構造的ゼロの完全決定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, closed-form, board-identity, structural-zero, sign-structure, hand-proof, t0-column, k1-slice, low-diag-nonneg-v4, k8403-degeneracy-generalization]
relations:
  - extends K8403
  - related K8400
  - related K8401
artifacts:
  - research/experiments/caps-m4row-t1closed-20270101/README.md
  - research/experiments/caps-m4row-t1closed-20270101/scripts/verify_t1closed.py
  - research/experiments/caps-m4row-t1closed-20270101/output/t1closed_verification.json
  - research/experiments/caps-m4row-t1closed-20270101/MANIFEST.sha256
scope: |
  K8403 深部センサスの観察「(8,7) では t=1 盤面恒等式が退化し
  d_1(0)|(8,7) > 0」を一般化し、t=1 盤面恒等式 NumL_a(a,1,v) = 0 の
  成り立つ盤面を完全に決定する。

  **Theorem T1-CLOSED-FORM (2 変数全称・hand proof)**: 全整数 a ≥ 4・
  全整数 v で
    NumL_a(a,1,v) = 3(a−5)·∏_{i=0}^{a−2}(v−i)。
  t=0 盤面恒等式 NumL_a(a,0,v) ≡ 0 (NumL_a の各項は t 因子を持つ) と
  合わせ、t=0 列の k=1 スライスの厳密閉形式:
    d_1(0)|(a,v) = 3(a−5)·v(v−1)···(v−a+2)。
  証明 (hand・6行の代数): t=1 で t2・t6 は (t−1)t = 0 で消える。
  P := ∏_{i=0}^{a−2}(v−i) とおくと、t1 = 4P(v−3) (∵ prod_{j=4}^{a−1}
  (v+1−j) = prod_{i=3}^{a−2}(v−i) で (v−3) が両積に現れる)、
  t3 = −2vP、−t4 = (a−1)P、−2t5 = −2P(v−a+1)。括弧内 =
  4(v−3) − 2v + (a−1) − 2(v−a+1) = 3(a−5)。∎
  境界: a = 4 でも代数的に成立 (係数 −3 で符号反転: v ≥ 3 で負)。
  a ≤ 3 では不成立 (t1 の積の重なり構造が崩れる。反例 witness は
  kit G1 で pin)。

  **Corollary T1-THRESHOLD (全称・a ≥ 6・閉形式の符号読み)**:
  d_1(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ a−2、d_1(0)|(a,v) > 0 ⟺ v ≥ a−1。
  すなわち t=1 盤面恒等式の退化は正確に v = a−1 で起こる
  ((8,7), (9,8), …)。K8403 深部センサスの k=1 構造的ゼロは
  v ≤ a−2 の盤面でちょうど起こる。

  **帰結**: Conjecture LOW-DIAG-NONNEG-V4 (K8400) の k=1 スライスは
  v ≥ 4, a ≥ 8 で d_1(0) ≥ 0 が全称確定 (ゼロか正のみ・負は存在
  しない)。t=0 列の構造的ゼロは k=0 (d_0(0) ≡ 0) と k=1 の本閉形式
  で完全に決定された。

evidence: |
  検証 kit research/experiments/caps-m4row-t1closed-20270101/
  (README.md + scripts/verify_t1closed.py +
  output/t1closed_verification.json + MANIFEST.sha256):
  4 ゲート ALL PASS (~0.3 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  G1-CLOSED 4,332 (a ∈ [4,60] の各 a について両辺は v の多項式
  (engine 側は次数 ≤ a・閉形式側は a−1)・76 点一致 ≥ a+1 で
  その a については完全証明。a ≤ 3 の不成立 witness 5 点も pin) /
  G2-DIFF 4,182 (定義 tie: diff(1,0,a,v) = NumL_a(a,1,v) = 閉形式、
  a ∈ [5,45] × v ∈ [0,50]) / G3-THRESH 4,617 (系の確認: a ∈ [6,60]
  でゼロは正確に v ∈ [0,a−2]・v ∈ [a−1,80] で全て正。a=5 は格子上一致
  0・a=4 は v ∈ {0,1,2} で 0・v ≥ 3 で負 (符号反転の境界文書化)) /
  G4-STRUCT 2,224 (t=0 恒等式 NumL_a(a,0,v) ≡ 0・v ∈ {2,3} 規約点
  (K8401/K8402 と同一規約、a ≥ 5))。
  独立経路: sympy による a ∈ [5,29] の記号展開一致、および
  K8403 kit engine との a ∈ [5,29] × v ∈ [0,45] 完全数照合
  (fails = 0、log 参照)。
  捏造テスト 4 種 fail-closed 確認 (閉形式係数 3(a−5)→3(a−4)・
  積上限 a−1→a−2・しきい値 a−2→a−3・G2 tie diff(1)→diff(2)、
  いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T1-CLOSED-FORM は hand proof 付き全称定理 (NumL_a 定義の
  6 行代数)。機械検証の位置づけ: (i) G1 は各 a ∈ [4,60] について
  多項式恒等式として完全証明 (点数 > 次数)、(ii) a > 60 の全称性は
  hand proof のみで支える (engine センサスではない)、(iii) 系は閉形式
  の符号読み (hand) + 有限確認。d_1(0) の完全決定として
  LOW-DIAG-NONNEG-V4 の k=1 スライスを全称確定。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
