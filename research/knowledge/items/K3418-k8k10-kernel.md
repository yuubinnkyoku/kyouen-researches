---
id: K3418
title: "EQ-GAP2-GEN（全称・初等証明: q0=2h 原始類の x-gap は h の倍数・K3328 EQ-GAP2 の一般化）+ EQ-MOD2Q0/EQ-8/EQ-10（M ≡ w0x² mod 2q0 と剰余分類）+ KERNEL-SPACE（kernel D≤5 形状空間の無条件完全列挙: q0=4:17形・6:9形・8:4形・10:1形・≥12:0形）+ ALL-SPLIT-K8K10（q0∈{8,10} kernel D≤5 ⟹ c=1・q0=6 ⟹ c∈{1,3,9}）+ GAP-FAM（M=(t²+h²)(b²+h²) 族の A-gap 2h² 構成・既知2族の一般化で witness 5つ全て族内分解）+ E-CENSUS-1E9（M≤10⁹ 完全census・kernel D≤5 実現形は8クラスのみ・q0=4 kernel D∈{6..10} 真空維持）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
- scaling
aliases:
- EQ-GAP2-GEN (proved, universal, elementary): for q0 = 2h and any primitive class (gcd(kx, q0) = 1), every pairwise x-gap of two points in the class is a multiple of h (any k >= 2, not just k = 3). Proof: A_i = q0*x_i - w0x satisfies A_i^2 = M - q0^2*y_i^2, so A_i^2 - A_j^2 = 4h^2*(y_j^2 - y_i^2) is 0 mod 4h^2; A_i - A_j = 2h*w with w = x_i - x_j; A_i + A_j = 2kx + 2h*m (both A are kx mod q0); so 4h*w*(kx + hm) = (A_i - A_j)(A_i + A_j) = 0 mod 4h^2, giving w*kx = 0 mod h, and gcd(kx, h) = 1 gives h | w. Corollary: Dx = X - (x_p - x_q) is a difference of two x-gaps, so Dx = 0 mod h; kernel side has Dx >= h. q0 = 4 case is K3328 EQ-GAP2; the generalization is new. Machine cross-check: census 1e9, 4,634,320 k=3 classes, xgapFail = 0.
- EQ-MOD2Q0 (proved, universal): every point of a class (any q0, primitivity not needed) satisfies M = (q0*x - w0x)^2 + (q0*y)^2 = w0x^2 (mod 2q0), since q0^2*x^2, 2*q0*x*w0x, q0^2*y^2 are all 0 mod 2q0. EQ-8 (q0 = 8, primitive): M mod 16 in {1, 9}; M = 1 mod 16 iff w0x in {1, 7}, M = 9 iff w0x in {3, 5}. EQ-10 (q0 = 10, primitive): M mod 20 in {1, 9}; M = 1 iff w0x in {1, 9}, M = 9 iff w0x in {3, 7}. Machine cross-check: modFail = 0 over the 1e9 census.
- KERNEL-SPACE (unconditional exhaustive arithmetic): with D = 2*max(Dy, Dx+z) - z <= 5, Dx, Dy >= 0, (Dx, Dy) != (0, 0) (L-CONC), |z| <= 5 (L-AUTO), Dx = 0 mod h (EQ-GAP2-GEN, now unconditional), the complete kernel-side D <= 5 shape spaces are: q0 = 4: 17 shapes (Dx in {2, 4}), q0 = 6: 9 shapes (Dx = 3), q0 = 8: 4 shapes (z, Dx, Dy) in {(-5,4,0), (-4,4,0), (-3,4,0), (-3,4,1)}, q0 = 10: 1 shape (-5, 5, 0), q0 >= 12: 0 shapes. Endpoint side D <= 5: 23 shapes, q0-independent. K3328's 13-form D <= 3 core cross-check ALL PASS. Corollary EQ-LEQ5-GEN: kernel D <= 5 forces Dx >= h and Dx <= D <= 5, so q0 <= 10; no kernel D <= 5 exists at q0 >= 12.
- ALL-SPLIT-K8K10 (proved, universal): q0 in {8, 10}, kernel side (Dx > 0), D <= 5 ⟹ the inert square part of M is c = 1 (all-split). q0 = 6: c in {1, 3, 9}. Proof: h in {3, 4, 5} forces Dx = h; p = q would give Dx = X >= 2h > 5, so p != q; writing the consecutive x-gaps g1, g2 (both >= h, x-coordinates distinct in a class), x_p - x_q = X - h in {±X, ±g1, ±g2} excludes ±X (X = h/2 < 2h or h = 0) and -g_i (X = h - g_i <= 0), so x_p - x_q = g1 or g2 and the other gap equals h: a pair with x-gap h, i.e. A-gap q0*h = 2h^2, exists. D-SCALING (K3412, applicable since gcd(c, q0) = 1) gives A = c*A', so c | 2h^2; c odd gives c | h^2; q0 = 8: h^2 = 16 ⟹ c = 1; q0 = 10: h^2 = 25 and 5 = 1 mod 4 is split ⟹ c = 1; q0 = 6: h^2 = 9, 3 inert ⟹ c in {1, 3, 9}. The q0 = 4 Dx = 4 shapes escape this argument (gap 2h = 4 possible); q0 = 4 low-D c = 1 is K3412 INERT-LOW by a different route.
- GAP-FAM (proved, universal constructive family lemma): for q0 = 2h and integers t = b (mod 2), M = (t^2 + h^2)(b^2 + h^2) carries two lattice points on |z|^2 = M: z1 = alpha*conj(beta) = (h^2 + tb) + h(b - t)i and z2 = alpha*beta = (tb - h^2) + h(b + t)i, where alpha = t + hi, beta = b + hi. Both have norm M, y-coordinates (b-t)/2 and (b+t)/2 are integers, and the A-gap (real-part difference) is exactly 2h^2. Generalizes K3330 PQ2-FAMILY (h = 2) and K3339 dx3-family (h = 3). All five known low-D kernel witnesses decompose inside the family: 6929 = (3^2+4)(23^2+4) @h2 shape (-11,2,0) D=11 (K3395 FAM-KILL-D11 sharp), 12325 = (4^2+9)(22^2+9) @h3 (-4,3,0) D=4, 166225 = (17^2+16)(23^2+16) @h4 (-4,4,0) D=4, 9968425 = (43^2+16)(73^2+16) @h4 (-5,4,0) D=5, 331409 = (12^2+25)(44^2+25) @h5 (-5,5,0) D=5. Witness grounding: gapPair A-coords match the family points for all 10 mirror classes, normCheck true, allOk true.
- E-CENSUS-1E9 (finite exhaustive computation): focused census of all M <= 10^9 at q0 in {4, 6, 8, 10} (50x extension of the K3341 2e7 census; two-pass segmented, deterministic). k3 class counts: q0=4: 2,107,686, q0=6: 1,049,154, q0=8: 1,191,724, q0=10: 285,756. Kernel D <= 5 realizers are EXACTLY {M=12325@6 (-4,3,0), M=166225@8 (-4,4,0), M=9968425@8 (-5,4,0), M=331409@10 (-5,5,0)} x 2 mirror classes (8 classes), all with family fit and mechanism match; endpoint D <= 5 exactly {M=425@4 (2,0,3)} x 2. The realizer set is unchanged from 2e7 to 1e9. q0 = 4 kernel D in {6..10} vacuum maintained at 1e9 (independent exhaustive-M verification of the K3411 KERNEL-D11-SCAN finite side, consistent with K3412 INERT-LOW/CRED-ALLSPLIT). idfail = xgapFail = modFail = 0 over all 4,634,320 classes. kernel D <= 15 roster: 62 classes, stable 2e8 -> 1e9 (zero new), all Dy = 0, Dx = 0 mod h; q0=4 D in {11, 13} at M in {6929, 2873}, matching the D <= 15 part of the K3415 KERNEL-LOWD-SCAN2 roster {11,13,17,19,21,22,25}.
relations:
- type: depends_on
  target: K3328
  note: EQ-CONF/EQ-GAP2/EQ-LEQ5 枠組みと analyze() の移植元。EQ-GAP2-GEN は EQ-GAP2 の q0=2h 一般化。13 形交差検証 ALL PASS
- type: depends_on
  target: K3398
  note: INERT-FREE-PAIR（A-gap が c で割れる構造）が ALL-SPLIT-K8K10 の機構。D-SCALING による c | A-gap と同型
- type: depends_on
  target: K3412
  note: D-SCALING（A = c·A′・q0 と c 互いに素で適用）を ALL-SPLIT-K8K10 で使用。q0=4 の低 D c=1 は INERT-LOW が既出（本項目は q0∈{6,8,10} を別経路で決定）
- type: depends_on
  target: K3341
  note: published 2e7 census（per-Q0 k3 と 10 違反クラス）が回帰アンカー。2e7 で完全一致を確認
- type: related
  target: K3330
  note: PQ2-FAMILY = GAP-FAM の h=2 特例
- type: related
  target: K3339
  note: dx3-family = GAP-FAM の h=3 特例
- type: related
  target: K3395
  note: FAM-KILL-D11 sharp witness M=6929 が GAP-FAM h=2 (t,b)=(3,23) の族内点
- type: related
  target: K3411
  note: KERNEL-D11-SCAN の kernel D∈{6..10} 真空を exhaustive-M census（M≤10⁹）で独立検証。M=6929/2873 の D=11/13 が両側で一致
- type: related
  target: K3415
  note: FAM-Q13-I（q0=4・q=13 族）の witness M=6929 を GAP-FAM は別分解（13·533）で説明。KERNEL-LOWD-SCAN2 の D≤26 名簿の D≤15 部分と census 名簿完全一致
artifacts:
- path: research/experiments/k8k10-0850z-20261226/README.md
  role: experiment-report
  note: 6 成果の全文書（証明全文・形状空間表・census 表・エピステミック区分・慣例開示）
- path: research/experiments/k8k10-0850z-20261226/scripts/k8k10.js
  role: verification
  note: 検証器（shape/witness/census 3モード・決定的・Node.js stdlib のみ・census は 2パス分節方式）
- path: research/experiments/k8k10-0850z-20261226/outputs/k8k10-shape.json
  role: data
  note: 形状空間完全列挙（q0∈{4,6,8,10,12}・K3328 13形交差検証つき）
- path: research/experiments/k8k10-0850z-20261226/outputs/k8k10-witness.json
  role: data
  note: 5 witness の族内 grounding（allOk=true・鏡映類込み10クラス）
- path: research/experiments/k8k10-0850z-20261226/outputs/k8k10-census.json
  role: data
  note: 1e9 census（per-Q0 集計・kernel D≤5 実現形・kernel D≤15 名簿・全 law 検査 0 違反）
- path: research/experiments/k8k10-0850z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
scope: EQ-GAP2-GEN・EQ-MOD2Q0/EQ-8/EQ-10・KERNEL-SPACE・EQ-LEQ5-GEN・ALL-SPLIT-K8K10・GAP-FAM は手証明（全称・初等）+ 機械交差検証（1e9 census で xgapFail/modFail/idfail = 0・witness grounding）。KERNEL-SPACE は EQ-GAP2-GEN の無条件化により前提なしの完全算術列挙。E-CENSUS-1E9 は有限計算（M ≤ 10⁹）で全称主張しない（kernel D≤5 実現形の「8クラスのみ」は M ≤ 10⁹ の有限言明。ALL-SPLIT-K8K10 + GAP-FAM により候補は族インスタンスに制限されるが族内 D≤5 完全分類は未解決）。kernel D≤15 名簿の安定性・Dy=0 集中は有限観測。決定性は別 cwd 再実行で byte-identical（elapsedSec 除外）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明 6 本（EQ-GAP2-GEN・EQ-MOD2Q0・EQ-8/EQ-10・ALL-SPLIT-K8K10・GAP-FAM・EQ-LEQ5-GEN）+ 1e9 census での大規模交差検験（4,634,320 k=3 クラス・全 law 検査 0 違反・2e7 で K3341 published 値と完全一致・10 違反クラス完全再現）+ witness grounding 10/10 + 決定性（byte-identical）
---

# K3418: q0 ∈ {8,10} kernel D ≤ 5 の完全理論パッケージ

> 改番注記（2026-12-26 0905Z）: 旧番号 K3415（bceece6・0ccc31c で出版）。
> 0745z レーンの K3414→K3415 改番（fa63e7a・599fe5c・FAM-Q13-I）が
> 本レーンの出版より先着していたため、後着改番規約（K3407→K3411
> 先例）により K3418 に改番。relations の FAM-Q13-I 参照は改番済みの
> K3415 に更新済み。

## 概要

K3328（q0=4・EQ-GAP2/EQ-LEQ5）と K3341（2e7 census）の間にあった
q0 ∈ {8, 10} の理論的空白を埋める。核は 3 つの全称補題:

1. **EQ-GAP2-GEN**: q0 = 2h 原始類の x-gap はすべて h の倍数。
   証明は A_i² ≡ A_j² (mod q0²) から (A_i−A_j)(A_i+A_j) ≡ 0
   (mod 4h²) を展開し gcd(kx, h) = 1 で割るだけの初等論法。
   これにより kernel 側 Dx ≡ 0 (mod h) が無条件になり、
   形状空間・ALL-SPLIT 還元の前提がすべて定理に昇格した。
2. **EQ-MOD2Q0**: M ≡ w0x² (mod 2q0)（2 行証明）。q0 = 8, 10 の
   剰余分類 {1,9} と w0x の対応を確定。
3. **ALL-SPLIT-K8K10**: kernel D ≤ 5 ⟹ x-gap h の点対（A-gap
   2h²）が存在 ⟹ c | 2h² ⟹ q0 ∈ {8,10} では c = 1。q0 = 6 では
   c ∈ {1,3,9}（K63 レーンの仮定と整合）。
4. **GAP-FAM**: M = (t²+h²)(b²+h²) の族が A-gap 2h² の 2 点を
   構成的に持つ（z1 = αβ̄, z2 = αβ）。既知 witness 5 つすべてが
   族内分解し、K3330（h=2）・K3339（h=3）を一般化。

有限側は census を 2e7 から 1e9 へ 50× 拡張し、kernel D ≤ 5
実現形が 8 クラス（4 M × 鏡映）で安定すること、q0 = 4 の
kernel D ∈ {6..10} 真空（K3411 予想 KERNEL-Q4-D11 の有限側）を
exhaustive-M で独立検証した。

## 各証明の全文

実験 README（artifacts 参照）に証明全文・場合分け・p = q 排除を
含む完全な記述がある。要点:

- EQ-GAP2-GEN: w = x_i − x_j として (A_i − A_j)(A_i + A_j) =
  2hw·(2kx + 2hm) ≡ 0 (mod 4h²) ⟹ w·kx ≡ 0 (mod h) ⟹ h | w。
- ALL-SPLIT-K8K10: Dx = h（h ∈ {3,4,5}）・p ≠ q（p = q なら
  Dx = X ≥ 2h > 5）・x_p − x_q = X − h ∈ {±X, ±g1, ±g2} の
  場合分けで ±X・−g_i がすべて矛盾し、隣接 gap の一方が h。
- GAP-FAM: z1 = αβ̄ = (h²+tb) + h(b−t)i・z2 = αβ = (tb−h²) +
  h(b+t)i・N(z1) = N(z2) = N(α)N(β) = M・Re(z1) − Re(z2) = 2h²。

## 未解決（次課題）

- 族内完全分類: GAP-FAM インスタンスのうち kernel D ≤ 5 を与える
  (t, b) の完全特徴づけ（ALL-SPLIT-K8K10 により候補は c = 1 の
  族インスタンスに限られる。1e9 では (4,22)@h3・(17,23)@h4・
  (43,73)@h4・(12,44)@h5 のみ）。
- kernel D ≤ 15 名簿の安定性（2e8 → 1e9 不変）の全称化。
  全 62 クラスが Dy = 0 であることの構造証明。
- EQ-8/EQ-10 の逆方向（M の剰余類からクラス数・goodness の
  計数公式への応用）。
