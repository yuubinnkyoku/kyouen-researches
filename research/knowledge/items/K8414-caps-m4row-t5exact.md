---
id: K8414
title: "CAPS クロス除数問題 d₅(0) の完全ゼロ集合: Theorem T5-EXACT (全整数 a ≥ 7, v ≥ 0 で d₅(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−6)/5⌋、帯外厳密正; a=6 例外は完全特徴化: v=0 のみゼロ・v ∈ {1,2} で負 (−26880, −129360)・v ≥ 3 で正) — K8406 DK-ZEROS の k=5 逆方向 (帯外に追加ゼロなし) を全称証明。5レジーム hand proof: 帯内は6項分解消滅 (DK-ZEROS k=5)、中間は K8407 TT-POSITIVITY-T18 t=5、帯外は新ペアリング不等式 PAIR-54 (4(5v−m) − 5(4v−m) = m ≥ 0) と新補題 G-POS (s = 4v−a+4 置換で 256G = 5^{a−5}R₅ − 5·4^{a−5}R₄、s-係数の支配 E8_i = 125P_i − 320S_i が a=8 中心の全正 Taylor 証明書で全称正、定数 320/125 = 5(4/5)³ は a=8 で厳密)、ブラケットは K8411 E_a 正値性の3項再利用、a=7 と a=6 は陽な1変数多項式の shift 全正係数形式で直接閉鎖。K8411 G7-KMAP 有限観測の k=5 スライス (a=k+1 違反 v ∈ {1,2}) を全称定理に昇格し違反集合を完全特徴化"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure]
relations:
  - extends K8406
  - extends K8409
  - extends K8411
  - extends K8413
  - depends-on K8404
  - depends-on K8406
  - depends-on K8407
  - related K8410
  - related K8412
artifacts:
  - research/experiments/caps-m4row-t5exact-20270101/README.md
  - research/experiments/caps-m4row-t5exact-20270101/scripts/verify_t5exact.py
  - research/experiments/caps-m4row-t5exact-20270101/output/t5exact_verification.json
  - research/experiments/caps-m4row-t5exact-20270101/MANIFEST.sha256
scope: |
  t=0 列の k=5 スライス d₅(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8406 DK-ZEROS は全 k で帯内ゼロを与えるが
  逆向き (帯外追加ゼロなし) は与えない。K8409 (k=2)・K8411
  (k=3)・K8413 (k=4) に続き k=5 を全称解決する。k=5 は
  K-EXACT-FIXED パターンで初めて a=k+1 違反 (K8411 G7-KMAP
  有限観測: a=6, v ∈ {1,2} で負) を持つスライスであり、
  本項目は (1) a ≥ 7 では完全にクリーン、(2) a=6 の違反は
  v ∈ {1,2} の2点のみで v ≥ 3 は正、を全称証明する。
  これにより t=0 列は k ≤ 5 全域で完全確定。
content: |
  **Theorem T5-EXACT (全称・hand proof)**:
  (1) 全整数 a ≥ 7, v ≥ 0: d₅(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−6)/5⌋、
  帯外厳密正。
  (2) a = 6: d₅(0)|(6,0) = 0、d₅(0)|(6,1) = −26880 < 0、
  d₅(0)|(6,2) = −129360 < 0、v ≥ 3 で厳密正。
  特に全平面 (a ≥ 6) でゼロ集合は帯と厳密一致し、帯外の
  非正値は (6,1), (6,2) の2点のみ。

  証明 (5 レジーム、d₅ = NumL(5) − 5NumL(4) + 10NumL(3)
  − 10NumL(2) + 5NumL(1)、band := ⌊(a−6)/5⌋、
  v₂ := ⌊(a−5)/4⌋+1、v_lo := ⌊(a−1)/2⌋):
  (i) 帯内 v ≤ band (a ≥ 6): DK-ZEROS k=5 (K8406)。NumL(5) の
  6項は各々消滅 (v=0 は tv 因子、v ≥ 1 は j = 5v+5 ∈ [4,a−1]
  (t1/t2)・[1,a−1] (t3/t4)、i = 5v ∈ [0,a−1] (t5)・[0,a−2)
  (t6)、5v ≤ a−6 を使用)。NumL(t ≤ 4) も消滅。
  (ii) 中間 band < v < v₂: NumL(1..4) = 0 (T1・BOARD-ZEROS
  t=2,3,4) より d₅ = NumL(5) > 0 (TT-POSITIVITY-T18 t=5,
  K8407、a ≥ 7 を要求)。
  (iii) 帯外 v ≥ v₂ (a ≥ 8): d₅ = [NumL(5) − 5NumL(4)] +
  BRACKET、BRACKET = 10NumL(3) − 10NumL(2) + 5NumL(1) ≥ 0 は
  3 sub-range (v ≤ ⌊(a−4)/3⌋ で 0、⌊(a−4)/3⌋ < v ≤ ⌊(a−3)/2⌋ で
  10NumL(3) > 0、v ≥ v_lo で K8411 E_a chain
  NumL(3)−NumL(2) ≥ W₂E_a/(2^{a−3}(2v−a+3)) > 0 + NumL(1) ≥ 0)。
  主比較は新ペアリング PAIR-54: 4(5v−m) − 5(4v−m) = m ≥ 0 と
  因子正値性より W₅ ≥ (5/4)^{a−5}W₄/(4v−a+5)、Q₅ > 0
  (TT-POSITIVITY + W₅ > 0 + T-FACTOR) で
  NumL(5) − 5NumL(4) ≥ W₄·G_a(v)/(4^{a−5}(4v−a+5))、
  G_a(v) := 5^{a−5}Q₅(v) − 5·4^{a−5}Q₄(v)(4v−a+5)。

  **Lemma G-POS (新規・a ≥ 8 全称)**: s = 4v−a+4 ≥ 0・
  u = a−4+s = 4v で 256G = 5^{a−5}R₅(a,s) − 5·4^{a−5}R₄(a,s)、
  R₅ = 256Q₅(a,u/4)・R₄ = 256Q₄(a,u/4)(s+1) は s の四次、
  s-係数 P_i(a)/S_i(a) (a の ≤5 次整数多項式、閉形式特定済み)。
  a ≥ 8 で 5(4/5)^{a−5} ≤ 64/25 かつ S_i(a) > 0 より各 s-係数
  c_i = 5^{a−5}P_i − 5·4^{a−5}S_i ≥ 5^{a−5}E8_i(a)/125、
  E8_i = 125P_i − 320S_i。S_i・E8_i とも a=8 中心の全正 Taylor
  証明書 (例: S₄ = 9216+3072(a−8)、E8₄ = 566505+188835(a−8))
  ⟹ 実数 a ≥ 8 で全称正 ⟹ 全 c_i > 0 ⟹ 256G > 0 for s ≥ 0。
  **重要な構造的観察**: 定数 320/125 = 2.56 は 5(4/5)³ (a=8 の
  値) に厳密一致。K8413 流の粗い支配 (16/5 = 3.2) は
  E₄ = 5P₄−16S₄ < 0 (a ≤ 10) で失敗し、a=7 スライスは本物の
  失敗 (c₄(7) < 0、G < 0 for v ≥ 18) — a=7 の別経路閉鎖が本質。
  (iv) a = 7: 陽な1変数多項式 (per-a 完全恒等式)
  d₅(0)|(7,v) = −17280v+39960v²+153360v³−220680v⁴+108000v⁵+100800v⁶、
  p(w+1) = 164160+784800w+1767960w²+2366640w³+1831320w⁴+712800w⁵+
  100800w⁶ の全係数正 ⟹ v ≥ 1 で正。
  (v) a = 6: d₅(0)|(6,v) = 4680v+360v²−35520v³−1800v⁴+5400v⁵、
  p(w+3) = 224640+1040400w+1041480w²+428880w³+79200w⁴+5400w⁵
  全係数正 ⟹ v ≥ 3 で正、v ∈ {1,2} は陽な負値。

  **帰結 (K-EXACT-FIXED)**: K8411 G7-KMAP の k=5 スライス
  (違反は a=6 の v ∈ {1,2} のみ・帯外ゼロ皆無) が全称定理に
  昇格し、違反2点が全平面で唯一の帯外非正値と確定。
  t=0 列は k ≤ 5 で完全確定 (K8409・K8411・K8413・K8414)。

  **開放課題**: k=6 EXACT (G-POS の一般化: a=k+1 (=7) は
  陽な多項式閉鎖が必要と予想、証明書定数は 6(5/6)^{a−6} の
  a=k+2 値で E_i = 6^{?}P_i − cS_i 型の基底探索)、一般 k。
evidence: |
  専用 kit research/experiments/caps-m4row-t5exact-20270101/
  (README.md + scripts/verify_t5exact.py +
  output/t5exact_verification.json + MANIFEST.sha256):
  8 ゲート ALL PASS (~1.3 秒・51,252 チェック)・決定論的
  (byte-identical 再実行 md5 4b9b4fd77bebbc6507ccf54093b083fb)・
  stdlib のみ・完全数 (Fraction)・fail-closed。
  G1-REG 5,592 (T-FACTOR t ∈ {2,3,4,5} を per-a 完全証明、
  t=5 形式は本項目が新規に確立・Q₂〜Q₅ 閉形式を Q_poly と
  双変数完全格子で照合) / G2-BAND 3,960 (NumL(5) 6項消滅機構) /
  G3-MID1 623 / G4-OUT 25,272 (PAIR-54 因子恒等式・積不等式・
  256G の s-分解 per-a 完全・P_i/S_i 双変数完全格子・E8_i 恒等式・
  S_i/E8_i の a=8 中心 Taylor 証明書を完全格子で再現し全係数正
  を assert・125·4^{a−5} ≤ 64·5^{a−5} (a ∈ [8,300])・c_i > 0 直接
  support・mid2 chain・ブラケット3 sub-range・K8411 E_a chain と
  E_a 正値性証明書ブロック (A > 0・E' bound・係数恒等式・
  E_a(v_lo) 偶奇閉形式・Pe/Po 下界ピン・単調性タイ)) /
  G5-CENSUS 1,377 (a ∈ [7,30] × v ∈ [0,50] + {50,100}・a=6 例外値) /
  G5X-EXT 8,302 (a ∈ [7,60] × v ∈ [0,150]) /
  G6-SMALL 81 (a=6,7 陽多項式: per-a 完全恒等式・shift 全正形式・
  taylor_shift 再現・T-FACTOR 合成照合) /
  G7-DKX 6,045 (DK-ZEROS k ∈ {1..6} 交差タイ + EXACT 逆方向
  k ∈ {2,3,4,5} 相互整合)。
  捏造テスト 8 種 fail-closed 確認 (帯境界 +1・Q₅ lead +1・
  P₄ lead +1・Taylor E8₀ 定数 +1・Taylor S₀ 定数 +1・engine
  t=5 選択的 +1・D5₇ v-係数 +1・E8₀ 定数 +1、いずれも検出・
  exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T5-EXACT は hand proof 付き全称定理。エピステミック
  階層: (i) レジーム (i)/(ii) は K8404・K8406・K8407 の既証明
  全称定理の上に構成、(ii) レジーム (iii) の PAIR-54・G-POS・
  E_a 再利用は hand proof (機械は因子的恒等式・s-分解・P/S/E8
  閉形式・Taylor 証明書・積不等式・有限ピンを完全数で支持)、
  (iii) レジーム (iv)/(v) の a=6,7 は固定 a の1変数多項式の
  per-a 完全恒等式 + shift 全正係数形式 (機械検証済み、
  w ≥ 0 で自明に正)、(iv) G5/G5X ゼロ集合厳密一致は有限
  センサス (全称性は hand proof が担う)。G-POS の全称段階は
  「a=8 中心全正 Taylor 係数 ⟹ 実数 a ≥ 8 で正」のみ
  (機械検証済み)。verdicts は不消費。全行 adoption-pending
  scratch。WIN/LOSS 判定は chain owner 専権。
