---
id: K3349
title: "K63-I5SHAPE（全称）: I1I5（M = 3125q・q ≡ 5 mod 12 素数・q ≠ 5）の k=3 クラス 3点幾何の完全決定。π_q = a+bi に対して: (T1) 3つの軌道対 re-gap は (type, π_q mod 6) で決まる明示的線形形式で、type A は 90 | gap(1,3)・288 | gap(1,5)・18 | gap(3,5)、type B は 90 | gap(2,4)・288 | gap(0,4)・18 | gap(0,2)（内部形式の mod-6 残差 3/0/3 による）。kx=5 は全 gap 符号反転。(T2) ε 3つ組は各サブケースで 1-2 個の固定軌道（im raw 形式の定符号）+ 自由軌道（明示的不等式 11a vs 2b・2a vs b・41a vs 38b 等）で決定。等号は q = 5t² / 125t² / 3125t² を強制し素数 q で不可能。閾値の係数はすべて軌道基底 π5^k の Re/Im（π5 = 2+i・π5³ = 2+11i・π5⁵ = −38+41i）に由来（K3348 の 3/4 = π5² 由来と同構造）。(T3) 生き残りは u·π5^x π5c^y π_q^ε と確定分解され、ペア G = 5^(min x + min y)·q^[同 ε]、三重 Gt = 5^(全 min)·q^[全同 ε]（UFD・gcd(π5^i, π5c^j) = 1）。値域: G(1,3) ∈ {125q, 625, 25q}、G(3,5) ∈ {125q, 25q, 25, 125}、G(1,5) ∈ {5q, 625}、Gt ∈ {5q, 125, 25}。(T4) 6 | im-gap（自明）。負の知見: 点は 5 で割れるとは限らない（ε=0 基底は π5c 冪のみ）。fam1・非 fam1 両方をカバーし、K3346 が対象外だった非 fam1 I1I5 を初めて決定"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- gaussian-integers
- orbit-structure
aliases:
- K63-I5SHAPE (proved, universal): for I1I5 (M = 3125q, q = 5 mod 12 prime, q != 5), each class C_kx (kx in {1,5}) has exactly 3 points, one per passing orbit (type A: orbits {1,3,5}, pi_q mod 6 in {(1,2),(4,1),(5,4),(2,5)}; type B: {0,2,4}, in {(1,4),(4,5),(5,2),(2,1)}; K3347). (T1) the three pairwise re-gaps are explicit linear forms in pi_q = a+bi per (type, sub-case) with divisibility 90 | gap(1,3) [resp. gap(2,4)], 288 | gap(1,5) [gap(0,4)], 18 | gap(3,5) [gap(0,2)] (inner forms are 3, 0, 3 mod 6 on the sub-case residue); kx=5 negates all signed gaps. (T2) the eps-triple per sub-case: orbits with definite-signed raw im forms have FIXED eps, the others are FREE with explicit inequalities (11a vs 2b, 2a vs b, 41a vs 38b, 38a vs 41b, 2a vs 11b, a vs 2b); equality forces q = 5*t^2 / 125*t^2 / 3125*t^2, impossible for prime q != 5; all inequality thresholds are Re/Im coefficient ratios of the orbit bases pi5^k (pi5 = 2+i, pi5^3 = 2+11i, pi5^5 = -38+41i) - the same structural phenomenon as K3348's 3/4 from pi5^2 = 3+4i. (T3) survivors factor as u * pi5^x pi5c^y pi_q^eps with per-orbit exponent tables; pairwise G = 5^(min x + min y) * q^[same eps] and triple Gt = 5^(min over all) * q^[all same eps] by UFD (gcd(pi5^i, pi5c^j) = 1 for i,j <= 5, pi_q coprime to pi5/pi5c since N = q prime != 5); value sets G(1,3) in {125q, 625, 25q}, G(3,5) in {125q, 25q, 25, 125}, G(1,5) in {5q, 625}, Gt in {5q, 125, 25} (type A; B analogous); G is kx-independent (eps all flip for kx=5, min-structure and same-eps relation preserved). (T4) 6 | im-gap (trivial). NEGATIVE FINDING: class points need NOT be divisible by 5 (eps=0 bases carry only pi5c powers; e.g. q=17 gives p5 = (193,126) with 193 = 3 mod 5), in contrast to K3348 where all points are divisible by 5. MACHINE: subcase mode = finite proof core (forced units with kx=5 negation, gap-form tables, inner-form mod-6 residues, fixed/free eps classification, gcd(pi5^i, pi5c^j) = unit for all i,j <= 5, and 8x8 eps-triple gcd grounding on the smallest real instance per sub-case) ALL PASS; sweep q<1e6: 19,610 classes (both types, both kx) fully enumerated, K3347 gate + T1 (signed gaps, both kx) + T2 (eps rules + kx=5 all-flip) + T3 (pairwise G + triple Gt) + T4, 0 violations, 0 equality cases; oos sweep q in [1e6, 1.6e6): 10,706 classes, 0 violations.
relations:
- type: depends_on
  target: K3347
  note: 軌道構造（I1I5 常時 k=3・type A ⟺ {1,3,5} / B ⟺ {0,2,4}・O1 強制 unit・O2 共役ペアリング）を土台に使用
- type: related
  target: K3346
  note: fam1 I1I5 の shape（z, Dx, Dy）決定と相補。本項目は fam1・非 fam1 全 I1I5 の対幾何（gap・ε・G）を決定。fam1 での両不変量系の整合確認が次課題
- type: related
  target: K3348
  note: k=2 type M I4R1 の対幾何と本項目の 3点対幾何で閉形式化が完了。自由 ε の不等式閾値が軌道基底 π5^k の係数比に由来する点が共通の構造現象。K3348 と異なり点は 5 整除とは限らない（負の知見）
- type: related
  target: K3320
  note: shape 定義（X, T, z, Dx, Dy・k=3）との接続: fam1 I1I5 で K3346 不変量と本結果の gap/G の関係の理論化が次課題
- type: related
  target: K3354
  note: γ 計数理論との接続（γ と ε 3つ組・G 値の対応）が次課題
artifacts:
- path: research/experiments/i5shape-0645z-20261226/README.md
  role: experiment-report
  note: 定理 T1-T4・サブケース表・証明骨格・検証設計・負の知見・次課題
- path: research/experiments/i5shape-0645z-20261226/scripts/i5shape.py
  role: verification
  note: 検証器（subcase / sweep 2 モード・決定的・stdlib のみ・8サブケース表内蔵）
- path: research/experiments/i5shape-0645z-20261226/outputs/subcase.json
  role: data
  note: 有限証明核（強制 unit・gap 形式・ε 分類・gcd 接地 8×8×8）ALL PASS
- path: research/experiments/i5shape-0645z-20261226/outputs/sweep-1000000.json
  role: data
  note: q < 1e6 全 19,610 クラス検証（違反 0・等号 0・tally・サンプル）
- path: research/experiments/i5shape-0645z-20261226/outputs/sweep-oos-1600000.json
  role: data
  note: oos q ∈ [1e6, 1.6e6) 全 10,706 クラス（違反 0）
- path: research/experiments/i5shape-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---
# K63-I5SHAPE

## 主張

I1I5（M = 3125q・q ≡ 5 mod 12 素数・q ≠ 5）の各クラス（kx ∈ {1,5}）は
3点を持ち（type A: 軌道 {1,3,5}・type B: {0,2,4}）、π_q = a+bi に対して:

- **T1** 3つの軌道対 re-gap は明示的線形形式。type A: 90 | gap(1,3)、
  288 | gap(1,5)、18 | gap(3,5)（type B は鏡像）。kx=5 で全符号反転。
- **T2** ε 3つ組は固定軌道（im 定符号）+ 自由軌道（明示的不等式）で決定。
  等号不可能（q = 5t² 等を強制）。閾値は基底 π5^k の係数比。
- **T3** G = 5^(min x + min y)·q^[同 ε]・Gt = 5^(全 min)·q^[全同 ε]。
  値域: G(1,3) ∈ {125q, 625, 25q}、G(3,5) ∈ {125q, 25q, 25, 125}、
  G(1,5) ∈ {5q, 625}、Gt ∈ {5q, 125, 25}。kx 非依存。
- **T4** 6 | im-gap。点は 5 整除とは限らない（負の知見）。

## 検証

subcase（有限核・8サブケース）ALL PASS・sweep q<1e6 で 19,610 クラス・
oos [1e6, 1.6e6) で 10,706 クラス、いずれも違反 0・等号 0。

## 意義

K3346（fam1 のみ）・K3347（軌道レベル）の後に、I1I5 全体の 3 点対幾何を
閉形式化。M = 5^K q ファミリーで閉形式化が残るのは I4R1 k=3 type R
non-fam1（Dx=0）のみ。
