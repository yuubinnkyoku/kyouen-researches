---
id: K8424
title: "CAPS クロス除数問題 d₈(0) の完全ゼロ集合: Theorem T8-EXACT (全整数 a ≥ 9, v ≥ 0 で d₈(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−9)/8⌋、a ≥ 10 で帯外厳密正; a=9 例外は完全特徴化: v=0 のみゼロ・v ∈ {1,2} で負 (−518999040, −446100480)・v ≥ 3 で正) — K8406 DK-ZEROS の k=8 逆方向を全称証明し、t=0 列を k ≤ 8 全域で完全確定。**閾値の法則確定**: 帯外証明書基底は a ≥ 16 = a₀(8) = ⌊ln 8/ln(8/7)⌋+1 (K8422 THRESH-FLIP の最初の予言的消費、2k−2 でも 2k−1 でもない最初の k)。機構: K8419 BRACKET-DECOMP の第2消費者として B8 = 28d₆+112d₅+210d₄+224d₃+140d₂+48d₁、PAIR-87 (7(8v−m) − 8(7v−m) = m ≥ 0) と新補題 G8-POS (s = 7v−a+7 置換で 7⁷G8 = 8^{a−8}R₈ − 8·7^{a−8}R₇、E16_i = 16777216P_i − 46118408S_i が a=16 中心の全正 Taylor 証明書で全称正、定数 46118408/16777216 = 8(7/8)⁸ は a=16 で厳密)。T-FACTOR t=8 は a ≥ 8 で成立 (K8423 Qstar と published が t=8 で常に一致することを確認)。a=k+1 例外行は4例連続 (k=5,6,7,8 とも v ∈ {1,2} で負・v ≥ 3 で正)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain]
relations:
  - extends K8406
  - extends K8409
  - extends K8411
  - extends K8413
  - extends K8414
  - extends K8418
  - extends K8420
  - depends-on K8404
  - depends-on K8406
  - depends-on K8407
  - depends-on K8409
  - depends-on K8411
  - depends-on K8413
  - depends-on K8414
  - depends-on K8418
  - depends-on K8419
  - depends-on K8422
  - extends K8422
  - related K8417
  - related K8423
scope: |
  t=0 列の k=8 スライス d₈(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8420 (k=7) に続き k=8 を全称解決し、t=0 列を
  k ≤ 8 全域で完全確定する。k=8 は (1) 証明書基底が K8422
  THRESH-FLIP の厳密法則 a₀(k) = ⌊ln k/ln(k/(k−1))⌋+1 で
  予言される最初の k (a₀(8) = 16 は 2k−2 = 14 でも 2k−1 = 15
  でもない)、(2) K8419 ブラケット係数公式 c_j = (k−1−j)C(k,j)
  の k=8 インスタンス B8 が d₆ を初めて含む (T6-EXACT の
  a=7 例外が再結合の定義域に効く)、という2点で構造的に
  新しい。a=k+1 例外行 (v ∈ {1,2} 負・v ≥ 3 正) は k=5,6,7,8 で
  4例連続となった (k ≤ 7 は証明済み、k=8 も本項目で証明)。
content: |
  **Theorem T8-EXACT (全称・hand proof)**:
  (1) 全整数 a ≥ 9, v ≥ 0: d₈(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−9)/8⌋。
  a ≥ 10 では帯外で厳密正。
  (2) a = 9: d₈(0)|(9,0) = 0、d₈(0)|(9,1) = −518999040 < 0、
  d₈(0)|(9,2) = −446100480 < 0、v ≥ 3 で厳密正。
  特に全平面 (a ≥ 9) でゼロ集合は帯と厳密一致し、帯外の
  非正値は (9,1), (9,2) の2点のみ。

  証明 (5 レジーム、d₈ = NumL(8) − 8NumL(7) + 28NumL(6) −
  56NumL(5) + 70NumL(4) − 56NumL(3) + 28NumL(2) − 8NumL(1)、
  band₈ := ⌊(a−9)/8⌋、band₇ := ⌊(a−8)/7⌋、band₆ := ⌊(a−7)/6⌋、
  band₅ := ⌊(a−6)/5⌋):
  (i) 帯内 v ≤ band₈ (a ≥ 9): DK-ZEROS k=8 (K8406)。NumL(8) の
  6項は各々消滅、NumL(t ≤ 7) も band₈ ≤ band_t より消滅
  (BOARD-ZEROS、K8406)。d₈ = 0。
  (ii) 中間 band₈ < v ≤ band₇: NumL(1..7) = 0
  より d₈ = NumL(8) > 0 (TT-POSITIVITY-T18 t=8、K8407、a ≥ 10)。
  (備考: (ii) の非空性は証明に使用しない — (ii)/(iii) は {v > band₈} を常に
  分割する。実際 (ii) は非空 ⟺ band₇(a) > band₈(a) であり、a ≥ 57 では
  常に非空、それ未満では散発的。2027-01-01 修正、log addendum 参照。)
  (iii) 帯外 v ≥ band₇+1 (a ≥ 16): **ブラケット分解 (K8419
  係数公式の第2消費)**: d₈ = [NumL(8) − 8NumL(7)] + B8、
  B8 = 28NumL(6)−56NumL(5)+70NumL(4)−56NumL(3)+28NumL(2)−8NumL(1)
     = 28d₆ + 112d₅ + 210d₄ + 224d₃ + 140d₂ + 48d₁
  (一般公式 c_j = (k−1−j)C(k,j) の k=8 インスタンス、K8419)。
  T6/T5/T4/T3/T2/T1-EXACT (K8418/K8414/K8413/K8411/K8409/K8404)
  より各 d_j ≥ 0 (a ≥ 8 全平面; d₆ は K8418 の a=7 例外・d₅ は
  K8414 の a=6 例外のため再結合は a ≥ 8 に限るが定理の使用は
  a ≥ 16 で十分) かつ v ≤ band_j で d_j = 0。よって
  band₇ < v ≤ band₆ では B8 = 0、v ≥ band₆+1 では
  B8 ≥ 28d₆ > 0。主比較は新ペアリング PAIR-87:
  7(8v−m) − 8(7v−m) = m ≥ 0 より積不等式
  W₈·7^{a−8}·(7v−a+8) ≥ 8^{a−8}·W₇、Q₈ > 0 (TT-POSITIVITY
  t=8 + W₈ > 0 + T-FACTOR t=8、a ≥ 8 で成立) で
  NumL(8) − 8NumL(7) ≥ W₇·G8_a(v)/(7^{a−8}(7v−a+8))、
  G8_a(v) := 8^{a−8}Q₈(v) − 8·7^{a−8}(7v−a+8)Q₇(v)。

  **Lemma G8-POS (新規・a ≥ 16 全称)**: s = 7v−a+7 ≥ 0・
  u = a−7+s = 7v で 7⁷G8 = 8^{a−8}R₈(a,s) − 8·7^{a−8}R₇(a,s)、
  R₈ = 7⁷Q₈(a,u/7)・R₇ = 7⁷(s+1)Q₇(a,u/7) は s の七次、
  s-係数 P_i(a)/S_i(a) (a の ≤8/≤7 次整数多項式、閉形式特定済み)。
  a ≥ 16 で 8(7/8)^{a−8} ≤ 46118408/16777216 (a=16 で厳密等号)
  かつ S_i(a) > 0 より各 s-係数
  c_i = 8^{a−8}P_i − 8·7^{a−8}S_i ≥ 8^{a−8}E16_i(a)/8⁸、
  E16_i = 16777216P_i − 46118408S_i。S_i・E16_i とも a=16 中心の
  全正 Taylor 証明書 ⟹ 実数 a ≥ 16 で全称正 ⟹ 全 c_i > 0 ⟹
  7⁷G8 > 0 for s ≥ 0 ⟹ 帯外で NumL(8) − 8NumL(7) > 0。
  **閾値法則の確定 (本項目の最重要の新事実)**: 定数
  46118408/16777216 = 8(7/8)⁸ が厳密等号になる基底は a=16 =
  a₀(8) = ⌊ln 8/ln(8/7)⌋+1 (K8422 THRESH-FLIP) であり、
  2k−2 = 14 でも 2k−1 = 15 でもない。これは THRESH-FLIP の
  法則が証明書基底として予言的に初めて機能した k であり、
  K8420 の「2k−1 則」も k=8 で崩壊することが確定した
  (閾値は一般に超線形ドリフト a₀(k) ~ k ln k に従う)。
  M87 = NumL(8) − 8NumL(7) は a ∈ {9..15} で負値を持つため、
  陽閉鎖が本質 (a=15 は旧 2k−1 パターンが適用されたなら基底に
  なるところ)。K8417 Q-LEAD の全称 lead 3t^t(a−5) は
  q₇(a) = 50331648(a−5) = 3·8⁸(a−5) として現れる。

  (iv) a = 10, 11, 12, 13, 14, 15 (G8-POS レジーム外: M87 < 0、
  陽多項式閉鎖が本質): per-a 完全恒等式 + v=1 中心の全係数正
  shift (6スライスすべて、kit G6-SMALL 参照、例えば
  d₈(0)|(10,v) = −27256320v+38304000v²+535046400v³+650764800v⁴−
  922118400v⁵−1694246400v⁶−759225600v⁷+2462503680v⁸+453600000v⁹、
  p(w+1) 全係数正) ⟹ v ≥ 1 で正。
  (v) a = 9 (例外行・4例連続の確定):
  d₈(0)|(9,v) = 4999680v+8547840v²−61931520v³−230146560v⁴−
  273772800v⁵−93058560v⁶+108944640v⁷+17418240v⁸ (per-a 完全
  恒等式)、p(w+3) = 197954426880+587664967680w+711524056320w²+
  468170599680w³+184814461440w⁴+44978088960w⁵+6584175360w⁶+
  526982400w⁷+17418240w⁸ 全係数正 ⟹ v ≥ 3 で正。
  d₈(9,1) = −518999040、d₈(9,2) = −446100480 は陽値。

  **T-FACTOR t=8 の定義域 (K8423 整合)**: t=8 では K8423 の修正
  下限 max(0,min(4−t,a−t)) = 0 が常に成立するため Q* = Q_pub。
  恒等式 NumL(8) = W₈Q₈ は a ≥ 8 で完全成立 (K8423 UNIV の
  スコープ t ≤ a−1 の境界 a=8 = t を含む機械完全検証済み)、
  a ∈ {2..7} では全 v で不成立 (有限観測、K8423 スコープ外)。

  センサス (有限観測・出版済み log addendum 1be2d526): ゼロ集合は
  a ∈ [9,40] × v ∈ [0,79] で band₈ と厳密一致 (本 kit の
  G5/G5X で a ∈ [9,60] × v ∈ [0,150] に拡張)。

  検証: experiment kit caps-m4row-t8exact-20270101 (8 ゲート
  ALL PASS、69,639 チェック ~3.8 秒、決定論的 md5
  573e75a3a92b30cb68c06a3be13aedc0、tamper 9/9 fail-closed)。
  有限実験 (センサス) と全称証明は上記の通り明確に区別される。
