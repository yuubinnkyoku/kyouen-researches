---
id: K8411
title: "CAPS クロス除数問題 d₃(0) の完全ゼロ集合: Theorem T3-EXACT (全整数 a ≥ 6, v ≥ 0 で d₃(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−4)/3⌋、帯外厳密正) — K8406 DK-ZEROS の k=3 逆方向 (帯外に追加ゼロなし) を全称証明。4レジーム hand proof: 帯内は6項分解消滅 (DK-ZEROS k=3)、中間1は T3-THRESHOLD (Q₃ 正定値)、中間2+尾部は新 PAIR-32 ペアリング不等式 (3v−m ≥ (3/2)(2v−m)) で d₃ ≥ W₂·E_a(v)/(2^{a−3}(2v−a+3))、E_a 二次式が [v_lo,∞) で厳密増加 (E' 下界 = 9·3^{a−3}(a−5)(7a−13) − 12·2^{a−3}(2a²−13a+17) > 0・g(a) 単調減少と (3/2)^{a−3} ≥ 27/8 > 44/87)・パリティ閉形式 (Pe = 53a³−459a²+1186a−984 / Po = 53a³−333a²+403a−219) で E_a(v_lo) > 0。K8409 開放課題 (b) を解決。t=0 列は k ∈ {0,1,2,3} の4スライスが完全決定 (k=4 は有限観測のみ)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, pairing-inequality, quadratic-monotonicity, parity-closed-form, k8406-converse, closed-form, general-k-census]
relations:
  - extends K8406
  - extends K8409
  - related K8404
  - related K8407
  - related K8408
  - related K8400
artifacts:
  - research/experiments/caps-m4row-t3exact-20270101/README.md
  - research/experiments/caps-m4row-t3exact-20270101/scripts/verify_t3exact.py
  - research/experiments/caps-m4row-t3exact-20270101/output/t3exact_verification.json
  - research/experiments/caps-m4row-t3exact-20270101/MANIFEST.sha256
scope: |
  t=0 列の k=3 スライス d₃(0)|(a,v) のゼロ集合を完全に決定する。
  K8406 (T-FACTOR) の Corollary DK-ZEROS は全 k で
  d_k(0) = 0 for v ≤ ⌊(a−1−k)/k⌋ (帯内ゼロ) を与えるが、逆向き
  (帯外に追加のゼロがない) は与えない。K8409 が k=2 で逆向きを
  含む完全決定 (T2-EXACT) を全称証明済み。本項目は k=3 で
  同じく逆向きを含む完全決定を全称証明し、K8409 の開放課題 (b)
  を解決する。

  **Theorem T3-EXACT (全称・hand proof)**: 全整数 a ≥ 6, v ≥ 0:
  d₃(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−4)/3⌋。帯外では厳密に正。

  証明 (4 レジーム、d₃ = NumL(3) − 3NumL(2) + 3NumL(1)、
  NumL(0) ≡ 0、band := ⌊(a−4)/3⌋、v_lo := ⌊(a−1)/2⌋ = ⌊(a−3)/2⌋+1):
  (i) 帯内 v ≤ band: v ≤ a−2 より T1 (K8404) で NumL(1)=0、
  v ≤ (a−3)/2 より T2-EXACT 帯 (K8409) で NumL(2)=0、
  BOARD-ZEROS (K8406) で NumL(3)=0 (6項は各々消滅: v=0 は tv 因子、
  v ≥ 1 は j=3v+3 ∈ [4,a−1] と i=3v ∈ [0,a−4])。d₃ = 0。
  (ii) 中間1 band < v ≤ ⌊(a−3)/2⌋: NumL(1)=NumL(2)=0 なので
  d₃ = NumL(3) = W₃·Q₃(v) > 0 (T3-THRESHOLD, K8406: W₃ の全因子正
  (3v ≥ a−3 > a−4)・Q₃ 正定値 (disc = −81·g₄(a) < 0・lead 81(a−5) > 0))。
  (iii) v ≥ v_lo (中間2 ⌊(a−3)/2⌋ < v ≤ a−2 と尾部 v ≥ a−1 を統合):
  NumL(1) ≥ 0 (T1) より d₃ ≥ W₃Q₃ − 3W₂Q₂。**PAIR-32**:
  3v−m ≥ (3/2)(2v−m) (2(3v−m) − 3(2v−m) = m ≥ 0) より
  W₃ ≥ (3/2)^{a−3}·W₂/(2v−a+3)。v ≥ v_lo で W₂ > 0 (最小因子
  2v−(a−3) ≥ 1)・2v−a+3 ≥ 1・Q₃ > 0 なので
      d₃ ≥ W₂·E_a(v) / (2^{a−3}(2v−a+3)),
      E_a(v) := 3^{a−3}Q₃(v) − 3·2^{a−3}Q₂(v)(2v−a+3)。
  E_a は v の二次式で [v_lo, ∞) で厳密増加:
  E'(v) ≥ A(a−2)+B = 9·3^{a−3}(a−5)(7a−13) − 12·2^{a−3}(2a²−13a+17) > 0
  ((3/2)^{a−3} ≥ 27/8 > 44/87 ≥ (4/3)g(a)、g(a) =
  (2a²−13a+17)/((a−5)(7a−13)) は a ≥ 6 で厳密減少 (g' 分子
  −5a²+22a−29 < 0 ∀a)・g(6) = 11/29)。よって E_a(v) ≥ E_a(v_lo)。
  v_lo でのパリティ閉形式 (偶数: v_lo=(a−2)/2・2v_lo−a+3=1・
  Q₂(v_lo)=4(a−4)²・Q₃(v_lo)=Pe(a)/4、奇数: v_lo=(a−1)/2・
  2v_lo−a+3=2・Q₂(v_lo)=2(2a²−13a+17)・Q₃(v_lo)=Po(a)/4):
      偶数: E_a(v_lo) = (3^{a−3}Pe(a) − 48·2^{a−3}(a−4)²)/4、
      奇数: E_a(v_lo) = (3^{a−3}Po(a) − 48·2^{a−3}(2a²−13a+17))/4、
      Pe(a) = 53a³−459a²+1186a−984、Po(a) = 53a³−333a²+403a−219、
  両者とも正 (a=6,8 / a=7 は直接計算、偶数 a ≥ 10 は Pe ≥ 71a²
  (53a³−530a²+1186a−984 ≥ 0・a ≥ 10 で増加) と (27/8)·71a² >
  48(a−4)²、奇数 a ≥ 9 は Po ≥ 144a² (53a−333 ≥ 144) と
  (27/8)·144a² = 486a² > 96a² ≥ 48(2a²−13a+17))。ゆえに d₃ > 0。

  **一般 k 有限観測 (G7・定理ではない)**: k ∈ [1,12] ×
  a ∈ [max(6,k+1),45] × v ∈ [0,110] の完全センサスで
  k-EXACT パターン (d_k(0) = 0 ⟺ v ≤ ⌊(a−1−k)/k⌋・帯外正) は
  k ≤ 4 では全域で成立 (違反ゼロ)。k ≥ 5 の違反は
  a = k+1 のみ (v ∈ {1,2} で負・k ∈ [5,12])、k ∈ [9,12] は
  加えて a = k+2 (v = 1 のみ負・v = 2 は正)。**帯外ゼロは
  k ∈ [1,12] 全域で皆無** (DK-ZEROS の逆方向はゼロに関する
  限り全 k で有限支持)。違反はすべて a−k ≤ 2 の近対角領域で
  v ∈ {1,2} の負値 (STAIR-T0 (K8401) の v=2 階段と v=1 の
  新規階段候補)。Conjecture K-EXACT-FIXED: 各固定 k に対し
  A(k) が存在し a ≥ A(k) で k-EXACT パターンが成立
  (A(1..4) ≤ 6・A(5..8) = k+2・A(9..12) = k+3 が有限予想)。
  Conjecture K-ZERO-EXACT: 全 k ≥ 1・a ≥ max(6,k+1) で
  d_k(0) のゼロ集合は正確に帯 (追加ゼロなし)。

  **接続**: t=0 列は k ∈ {0,1,2,3} の4スライスが全称完全決定
  (k=0: 盤面恒等式・k=1: T1-CLOSED-FORM・k=2: T2-EXACT・
  k=3: 本項目)。k=4 は G7 有限観測のみ。LOW-DIAG-NONNEG-V4
  (K8400) の k=3 スライスは v ≥ 4 側で厳密正 (a ≥ 2v+4 でも
  ゼロなし: T3-EXACT 帯は v ≤ (a−4)/3 ≤ 3 < 4)。K8408 の
  統合 k-rule センサスの k ≥ 3 無条件正値性のうち k=3 が
  全称に昇格。
evidence: |
  専用 kit research/experiments/caps-m4row-t3exact-20270101/
  (README.md + scripts/verify_t3exact.py +
  output/t3exact_verification.json + MANIFEST.sha256):
  8 ゲート ALL PASS (~4.9 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数 (Fraction)・fail-closed。
  G1-REG 3,063 (NumL(0) ≡ 0・T1 閉形式・T2/T3 積形式を各
  a ∈ [6,40] で v 多項式恒等式として完全証明 (a+1 点 vs
  次数 ≤ a)・Q₃ 正定値 (判別式恒等式 6 点完全・quartic ピン
  [6,12]・a ≥ 13 は 4a³(a−13) ≥ 0 と 267a²−674a+695 > 0)・
  Q₂ 根位置 a ∈ [6,200]) / G2-BAND 245+1,470 (帯内で 6 項が
  各々消滅する機構を機械検証・W₃ = 0) / G3-MID1 131 /
  G4-OUT 2,135+832+2,835 (PAIR-32 因子恒等式 2(3v−m)−3(2v−m)=m
  の逐次検証・積ペアリング・W₂ > 0・NumL(1) ≥ 0・
  d₃ ≥ W₂E/(2^{a−3}(2v−a+3)) の完全数検証・E 係数恒等式
  (A,B,C 公式ピン+2点一致)・E' 下界・g-ratio・(3/2)^{a−3} ≥
  27/8 > 44/87 チェーン・E(v_lo) パリティ閉形式の厳密一致
  (a ∈ [6,200])・Pe/Po 下界ピン・E 数値単調性 tie) /
  G5-CENSUS 1,377 (ゼロ集合が帯と厳密一致、帯外全点正、
  a ∈ [6,30] ∪ {50,100} × v ∈ [0,50]) / G5X-EXT 8,305
  (拡張センサス a ∈ [6,60] × v ∈ [0,150]) / G6-DKX 861
  (DK-ZEROS k ∈ {1,2,3,4} 交差タイ) / G7-KMAP 50,172
  (一般 k 有限観測の違反マップをピン)。
  捏造テスト 8 種 fail-closed 確認 (帯境界 +1・Q₃ 係数 +1・
  engine t 選択的 +1・engine 定数 +1 (k=3 交代和で相殺され
  G1 積形式が検出)・diff +1・Pe +1・Po +1・quartic +1、
  いずれも exit 1)。導出時の独立数値検験: センサス
  a ∈ [6,80] × v ∈ [0,300] 22,575 点で帯内ゼロ・帯外正の
  違反 0、E 閉形式・ペアリング積・E' 下界・E 単調性の
  違反 0 (a ∈ [6,200])。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T3-EXACT は hand proof 付き全称定理。エピステミック
  階層: (i) レジーム (i)/(ii) は K8404 (T1)・K8406
  (T-FACTOR/T3-THRESHOLD/BOARD-ZEROS/DK-ZEROS)・K8409
  (T2-EXACT) の既証明全称定理の上に構成、(ii) レジーム (iii) の
  PAIR-32 ペアリング・E_a の単調性 (E' 下界と g-ratio)・
  パリティ閉形式・Pe/Po 下界は hand proof (機械は因子的
  恒等式・係数恒等式・閉形式の厳密一致・有限ピンで支持)、
  (iii) G5/G5X/G7 センサスは有限支持 (全称性は hand proof が
  担う)。G7 の一般 k マップは有限観測であり定理として
  主張しない。verdicts は不消費。全行 adoption-pending
  scratch。WIN/LOSS 判定は chain owner 専権。
