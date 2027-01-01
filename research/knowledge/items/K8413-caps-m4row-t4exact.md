---
id: K8413
title: "CAPS クロス除数問題 d₄(0) の完全ゼロ集合: Theorem T4-EXACT (全整数 a ≥ 6, v ≥ 0 で d₄(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−5)/4⌋、帯外厳密正) — K8406 DK-ZEROS の k=4 逆方向 (帯外に追加ゼロなし) を全称証明。3レジーム hand proof: 帯内は6項分解消滅 (DK-ZEROS k=4)、中間は K8407 TT-POSITIVITY-T18 t=4、帯外は新ペアリング不等式 PAIR-43 (3(4v−m) − 4(3v−m) = m ≥ 0) と新補題 F-POS (s = 3v−a+3 置換で 27F = 4^{a−4}R₄ − 4·3^{a−4}R₃、s-係数の支配 E_i = 4P_i − 9S_i が a=6 中心の全正 Taylor 証明書で全称正)、尾部は K8409 B法の B₄ 証明書。K8411 G7-KMAP 有限観測の k ≤ 4 スライスを全称定理に昇格"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed]
relations:
  - extends K8406
  - extends K8409
  - extends K8411
  - depends-on K8404
  - depends-on K8406
  - depends-on K8407
  - related K8400
  - related K8410
artifacts:
  - research/experiments/caps-m4row-t4exact-20270101/README.md
  - research/experiments/caps-m4row-t4exact-20270101/scripts/verify_t4exact.py
  - research/experiments/caps-m4row-t4exact-20270101/output/t4exact_verification.json
  - research/experiments/caps-m4row-t4exact-20270101/MANIFEST.sha256
scope: |
  t=0 列の k=4 スライス d₄(0)|(a,v) のゼロ集合を完全に決定する。
  K8406 (T-FACTOR) の Corollary DK-ZEROS は全 k で
  d_k(0) = 0 for v ≤ ⌊(a−1−k)/k⌋ (帯内ゼロ) を与えるが、逆向き
  (帯外に追加のゼロがない) は与えない。K8409 が k=2 を、K8411 が
  k=3 を全称解決済み。本項目は k=4 を全称解決し、t=0 列の
  k ≤ 4 全域の完全ゼロ集合を確定する。

  **Theorem T4-EXACT (全称・hand proof)**: 全整数 a ≥ 6, v ≥ 0:
  d₄(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−5)/4⌋。帯外では厳密に正。

  証明 (3 レジーム、d₄ = NumL(4) − 4NumL(3) + 6NumL(2) − 4NumL(1)、
  NumL(0) ≡ 0、band := ⌊(a−5)/4⌋、v₁ := ⌊(a−4)/3⌋+1):
  (i) 帯内 v ≤ band: DK-ZEROS k=4 (K8406)。NumL(4) の6項は各々
  消滅 (v=0 は tv 因子、v ≥ 1 は j = 4v+4 ∈ [4,a−1] (t1/t2)・
  j = 4v+4 ∈ [1,a−1] (t3/t4)・i = 4v ∈ [0,a−1] (t5)・[0,a−2] (t6))。
  (ii) 中間 band < v < v₁: NumL(1)=0 (T1, K8404)、NumL(2)=0
  (BOARD-ZEROS t=2, K8406)、NumL(3)=0 (BOARD-ZEROS t=3) より
  d₄ = NumL(4) > 0 (TT-POSITIVITY-T18 t=4, K8407 全称)。
  (iii) 帯外 v ≥ v₁: d₄ = [NumL(4) − 4NumL(3)] + [6NumL(2) − 4NumL(1)]。
  尾部ブラケットは3 sub-range で ≥ 0 (v ≤ ⌊(a−3)/2⌋ で 0、
  ⌊(a−3)/2⌋ < v ≤ a−2 で 6NumL(2) ≥ 0、v ≥ a−1 で K8409 B法:
  ペアリング 2v−m ≥ 2(v−m) と Q₂ > 0 より
  6NumL(2)−4NumL(1) ≥ 6∏_{m=0}^{a−3}(v−m)·B₄(v)、
  B₄(v) := 2^{a−2}Q₂(v) − 2(a−5)(v−a+2) は一次で傾き
  (a−5)(12·2^{a−2}−2) > 0、B₄(a−1) ≥ 50a+10 > 0)。
  主比較は新ペアリング PAIR-43: 3(4v−m) − 4(3v−m) = m ≥ 0 と
  因子正値性 (v ≥ v₁ で 3v−m ≥ 3v₁−a+5 ≥ 2) より
  W₄ ≥ (4/3)^{a−4}W₃/(3v−a+4)、T-FACTOR (K8406) で
  NumL(4) − 4NumL(3) ≥ W₃·F_a(v)/(3^{a−4}(3v−a+4))、
  F_a(v) := 4^{a−4}Q₄(v) − 4·3^{a−4}Q₃(v)(3v−a+4)。

  **Lemma F-POS (新規・全称)**: F_a(v) > 0 for 全 a ≥ 6・実数
  v ≥ (a−3)/3。置換 s = 3v−a+3 ≥ 0・u = a−3+s で
  27F = 4^{a−4}R₄(a,s) − 4·3^{a−4}R₃(a,s)、R₄/R₃ は s の三次で
  s-係数 P_i(a)/S_i(a) (a の ≤4 次整数多項式、閉形式特定済み)。
  a ≥ 6 で (3/4)^{a−4} ≤ 9/16 かつ S_i(a) > 0 (a=6 中心全正
  Taylor 証明書) より 27F の各 s-係数は
  c_i ≥ 4^{a−4}[P_i − (9/4)S_i] = 4^{a−4}E_i/4、E_i = 4P_i − 9S_i
  (E₃ = 885(a−5)、E₂/E₁/E₀ も a=6 中心全正 Taylor 証明書)。
  全 Taylor 係数正 ⟹ S_i・E_i > 0 for 実数 a ≥ 6 ⟹ 全 c_i > 0
  ⟹ 27F > 0 for s ≥ 0。F-POS は K8407 の閾値置換+Taylor 証明書
  手法の2レーン比較への拡張であり、s⁰ から s³ まで係数ごとに
  支配する点が本質的 (K8411 の E_a 単調性ルートと異なる)。

  **帰結 (K-EXACT-FIXED)**: K8411 G7-KMAP 有限観測
  (k ∈ [1,12] × a ∈ [max(6,k+1),45] × v ∈ [0,110]) の「k ≤ 4 は
 全域クリーン」スライスが全称定理に昇格。t=0 列は k ≤ 4 で
  完全ゼロ集合確定。k ≥ 5 スライスは有限観測のまま (a = k+1
  (k ≥ 5)・a = k+2 (k ≥ 9) の違反、帯外ゼロ皆無)。

  **開放課題**: k=5 EXACT (F-POS の一般化: (3/4)^{a−4} ≤ 9/16 を
  (4/5)^{a−5} ≤ 境界に替え、E_i = 5P_i − c·S_i 型証明書の全正
  Taylor 基底探索)、一般 k の EXACT。
evidence: |
  専用 kit research/experiments/caps-m4row-t4exact-20270101/
  (README.md + scripts/verify_t4exact.py +
  output/t4exact_verification.json + MANIFEST.sha256):
  7 ゲート ALL PASS (~1.1 秒・43,992 チェック)・決定論的
  (byte-identical 再実行 md5 a68eb6114f4a17120c23b61a8a71ac3d)・
  stdlib のみ・完全数 (Fraction)・fail-closed。
  G1-REG 4,707 (NumL(0) ≡ 0・T1 閉形式・T-FACTOR 積形式
  NumL(t) = W_tQ_t (t ∈ {2,3,4}) を per-a 多項式恒等式として
  完全証明 (a+1 点 vs 次数 ≤ a、a ∈ [6,40])・Q₂/Q₃/Q₄ 閉形式を
  K8406 Q_poly 積公式と双変数格子で完全照合 (次数超過格子)) /
  G2-BAND 4,609 (帯内で NumL(4) の6項が各々消滅する機構を機械
  検証) / G3-MID1 894 / G4-OUT 19,339 (PAIR-43 因子恒等式
  3(4v−m)−4(3v−m) = m・積不等式 (厳密 Fraction)・27F の s-分解を
  per-a 完全 (次数 ≤ 3、4 点、a ∈ [6,60])・R₄/R₃ の s-係数閉形式
  P_i/S_i を双変数格子で完全照合・E_i = 4P_i−9S_i の Taylor
  証明書を完全格子で再現し全係数正を assert・(3/4)^{a−4} ≤ 9/16
  (a ∈ [6,300])・mid2 chain NumL(4)−4NumL(3) ≥ W₃F/(…) > 0 を
  a ∈ [6,40] × v ∈ [v₁,v₁+40] で厳密検証・尾部ペアリング・B₄
  chain・B₄ 傾き/B₄(a−1)/5a²−31a+32 ≥ 26/2^{a−2} ≥ a ピン
  (a ∈ [6,100])・ブラケット3 sub-range 構造) /
  G5-CENSUS 1,377 (a ∈ [6,30] × v ∈ [0,50] + {50,100}) /
  G5X-EXT 8,305 (a ∈ [6,60] × v ∈ [0,150]) /
  G6-DKX 4,761 (DK-ZEROS k ∈ {1..5} 交差タイ + EXACT 逆方向
  k ∈ {2,3,4} の相互整合)。
  捏造テスト 8 種 fail-closed 確認 (帯境界 +1・Q₄ lead +1・
  P₃ lead +1・Taylor E₀ 定数 +1・engine t=4 選択的 +1・engine
  t1 定数 4→5・PAIR-43 gap m→m+1・B₄ 傾き −2→−3、いずれも
  検出・exit 1)。
  独立経路: 実関数としての F の正値性を臨界点解析 (二次式の
  根、Decimal 60 桁) で a ∈ [6,150] に予備確認 (違反 0、
  worst min 7728 at a=6)。check.py/build.py は PC 到達不可のため
  未実行。
verdict: |
  Theorem T4-EXACT は hand proof 付き全称定理。エピステミック
  階層: (i) レジーム (i)/(ii) は K8404 (T1)・K8406 (T-FACTOR/
  BOARD-ZEROS/DK-ZEROS)・K8407 (TT-POSITIVITY-T18) の既証明
  全称定理の上に構成、(ii) レジーム (iii) の PAIR-43・F-POS・
  B₄ は hand proof (機械は因子的恒等式・s-分解・P/S/E 閉形式・
  Taylor 証明書・積不等式・有限ピンを完全数で支持、双変数格子は
  次数超過で完全)、(iii) G5/G5X ゼロ集合厳密一致は有限センサス
  (全称性は hand proof が担う)。F-POS の全称段階は「a=6 中心
  全正 Taylor 係数 ⟹ 実数 a ≥ 6 で正」のみ (機械検証済み)。
  verdicts は不消費。全行 adoption-pending scratch。
  WIN/LOSS 判定は chain owner 専権。
