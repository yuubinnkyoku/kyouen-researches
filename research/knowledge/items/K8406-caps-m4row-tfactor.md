---
id: K8406
title: "CAPS クロス除数問題 NumL_a(a,t,v) の完全積分解: Theorem T-FACTOR (全称・hand proof: 1 ≤ t ≤ a−1 で NumL_a(a,t,v) = ∏_{m=0}^{a−1−t}(tv−m)·Q_{a,t}(v)、deg Q = t−1、Q は t-有界積の明示公式) + Corollary BOARD-ZEROS (第 t 盤面恒等式は正確に v ≤ ⌊(a−1−t)/t⌋ で成立) + Corollary DK-ZEROS (d_k(0) = 0 for v ≤ ⌊(a−1−k)/k⌋) + T2/T3-THRESHOLD (a ≥ 6 で t=2,3 の閾値超え正値・Q₂ 根 a/6−1/(3(a−5))・Q₃ 正定値) — K8404 T1-CLOSED-FORM の全 t への一般化・TT-POSITIVITY 予想 (t ∈ [1,10] センサス 18306 正値・違反 0)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, product-decomposition, closed-form, board-identity, structural-zero, sign-structure, hand-proof, t0-column, low-diag-nonneg-v4, k8404-generalization, positivity-conjecture]
relations:
  - extends K8404
  - refined-by K8423
  - related K8400
  - related K8401
  - related K8403
  - related K8405
artifacts:
  - research/experiments/caps-m4row-tfactor-20270101/README.md
  - research/experiments/caps-m4row-tfactor-20270101/scripts/verify_tfactor.py
  - research/experiments/caps-m4row-tfactor-20270101/output/tfactor_verification.json
  - research/experiments/caps-m4row-tfactor-20270101/MANIFEST.sha256
scope: |
  **K8423 による定義域修正 (2027-01-01)**: 出版 Q 公式の v 多項式
  恒等式としての正確な定義域は a ≥ 4 (失敗集合は厳密に
  {(1,2),(1,3),(2,3)}。W | NumL の整除性は全 a ≥ 2 で成立し、下限
  max(0,min(4−t,a−t)) の修正 A*/B* による Q* 公式は全 a ≥ 2 で成立。
  系 BOARD-ZEROS / DK-ZEROS は a ∈ {2,3} でも直接成立)。詳細は K8423。
  以下は元の記述 (量化「a ≥ 2」はこの修正により「a ≥ 4」と読み替える)。

  K8404 (T1-CLOSED-FORM) を全 t に一般化する。NumL_a(a,t,v) を
  固定 t の v の多項式として見たときの完全積分解を与える。

  **Theorem T-FACTOR (全称・hand proof)**: 全整数 a ≥ 2・1 ≤ t ≤ a−1 で
    NumL_a(a,t,v) = W_{a,t}(v)·Q_{a,t}(v),
    W_{a,t}(v) = ∏_{m=0}^{a−1−t}(tv−m),  deg_v Q_{a,t} = t−1,
    Q_{a,t}(v) = (4A_t + 2(t−1)tB_t)L_t + t(a−t−2v)C_t − 2D_{a,t} − (t−1)tE_{a,t}
  (A_t = ∏_{i=max(0,4−t)}^{3}(tv−i)、B_t = ∏_{i=max(0,4−t)}^{2}(tv−i)、
  L_t = ∏_{s=1}^{t−4}(tv+s) (空積=1)、C_t = ∏_{s=1}^{t−1}(tv+s)、
  D_{a,t} = ∏_{s=0}^{t−1}(t(v+1)−a−s)、E_{a,t} = ∏_{s=0}^{t−2}(t(v+1)−a−s))。
  証明 (hand): 置換 t(v+1)−j = tv−(j−t) のもとで NumL_a の6項
  t1..t6 の各々が因子 (tv−m) (m ∈ [0, a−1−t]) を全て含む
  (t1: [0,3]∪[4−t,a−1−t]、t2: [0,2]∪[4−t,a−1−t]、t3/t4: [1−t,a−1−t]、
  t5: [0,a−1]、t6: [0,a−2]、いずれも [0,a−1−t] を被覆、t ≥ 1)。
  項別割算の商は 4A_tL_t・2(t−1)tB_tL_t・−2tvC_t・(a−t)tC_t・−2D・−(t−1)tE
  のみで、その和が Q。t=1 では Q = 3(a−5) が厳密に再現 (K8404 の
  完全一般化)。t ≥ 5 では t1/t2 の割算に残る負 k 因子 L_t が必須
  (これを落とすと t ∈ [1,4] でのみ成立する弱形になる)。

  **Corollary BOARD-ZEROS (全称・hand)**: 整数 v が 0 ≤ v ≤ ⌊(a−1−t)/t⌋
  を満たすとき tv は [0, a−1−t] の整数なので W = 0、よって
  NumL_a(a,t,v) = 0。第 t 盤面恒等式の成立盤面が完全に決定された
  (t=1: v ≤ a−2 で K8404 と一致)。

  **Corollary DK-ZEROS (全称・hand)**: d_k(0)|(a,v) =
  Σ_{j=0}^{k}(−1)^{k−j}C(k,j)NumL_a(a,j,v) = 0 for 0 ≤ v ≤ ⌊(a−1−k)/k⌋
  (j ≤ k で (a−1−j)/j ≥ (a−1−k)/k、かつ NumL_a(a,0,v) ≡ 0)。
  t=0 列の低対角 d_k(0) の構造的ゼロが全 k で決定された。

  **T2-CLOSED / T2-THRESHOLD (全称・a ≥ 6)**: Q_{a,2}(v) =
  12(a−5)v − 2a² + 10a + 4、唯一の根 v₀ = (a²−5a−2)/(6(a−5)) =
  a/6 − 1/(3(a−5)) < (a−1)/2。よって NumL_a(a,2,v) = 0 ⟺
  0 ≤ v ≤ ⌊(a−3)/2⌋、v ≥ ⌊(a−3)/2⌋+1 で厳密正。

  **T3-CLOSED / T3-THRESHOLD (全称・a ≥ 6)**: Q_{a,3}(v) =
  81(a−5)v² − 9(2a²−15a+25)v + 2(a³−9a²+29a−33)。判別式 =
  −81·g(a)、g(a) = 4a⁴−52a³+267a²−674a+695。g > 0 on [6,12]
  (215, 828, 2151, 4592, 8655, 14940, 24143)、a ≥ 13 では
  4a³(a−13) ≥ 0 かつ 267a²−674a+695 > 0 (その判別式は負・正係数)。
  首項 81(a−5) > 0 と合わせ Q₃ は a ≥ 6 で正定値。よって
  NumL_a(a,3,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−4)/3⌋、超えで厳密正。

  **Conjecture TT-POSITIVITY (未証明)**: 全 t ≥ 1・a ≥ 6 で
  v ≥ ⌊(a−1−t)/t⌋+1 なら NumL_a(a,t,v) > 0。t ∈ {1,2,3} は上記
  の通り証明済み。t ∈ [1,10] × a ∈ [6,40] × v ∈ [0,60] の
  センサスで 18306 正値・違反 0 (kit G3)。t ≥ 4 は Q_{a,t} の
  符号解析が開放課題。

evidence: |
  検証 kit research/experiments/caps-m4row-tfactor-20270101/
  (README.md + scripts/verify_tfactor.py +
  output/tfactor_verification.json + MANIFEST.sha256):
  6 ゲート ALL PASS (~3.1 秒)・決定論的・stdlib のみ・完全数
  (Fraction)・fail-closed。
  G1-QDIV 274 (t ∈ [1,8] × a ∈ [6,40] の各 (a,t) で NumL を
  W で正確多項式除算: 剰余ゼロ + 商が Q 公式と多項式として一致。
  各 (a,t) について完全証明) / G2-ENGINE 10,659 (独立整数経路:
  engine NumL_a == W·Q (完全数)、t ∈ [1,6] × a ∈ [6,40] × v ∈ [0,50]) /
  G3-ZEROS (BOARD-ZEROS + TT-POSITIVITY センサス: t ∈ [1,10] ×
  a ∈ [6,40] × v ∈ [0,60]、bad_zeros=0・bad_nonpos=0・pos=18306) /
  G4-T123 (Q₁・Q₂・Q₃ の閉形式を2変数多項式恒等式として検証:
  差の次数 ≤ (4,4)、11×11 整数格子で完全証明。T2-ROOT: a ∈ [6,40]
  で v₀ が厳密有理根かつ v₀ < (a−1)/2) / G5-T3DISC (判別式恒等式
  (a の4次・6点で完全) + g の [6,12] ピン留め) / G6-DKZ 996
  (DK-ZEROS: k ∈ [1,6] × a ∈ [6,30] × v ≤ ⌊(a−1−k)/k⌋、全ゼロ)。
  捏造テスト 6 種 fail-closed 確認 (Q 公式 t≥5 汚染・engine +1・
  しきい値 +1・閉形式 +1・4次式 +1・diff +1、いずれも検出)。
  独立経路: sympy による記号展開一致 (Q₁/Q₂/Q₃・判別式) と
  per-(a,t) 除算 t ∈ [1,8] × a ∈ [6,40] fails=0 (log 参照)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T-FACTOR は hand proof 付き全称定理 (項別割算・被覆論法)。
  機械検証の位置づけ: (i) G1 は各 (a,t) ∈ [1,8]×[6,40] について
  多項式除算による完全証明、(ii) その外側の (a,t) の全称性は
  hand proof のみで支える、(iii) BOARD-ZEROS・DK-ZEROS は hand
  系 + 有限確認、(iv) T2/T3-THRESHOLD は閉形式の符号読み (hand:
  Q₂ 根位置・Q₃ 正定値) + 機械支持。TT-POSITIVITY (t ≥ 4) は
  予想であり全称定理として主張しない。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
