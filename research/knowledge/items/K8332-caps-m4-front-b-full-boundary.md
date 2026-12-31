---
id: K8332
title: "CAPS クロス除数問題 m=4 行: 定理FRONT-B (完全境界正値) — 全 v ≥ 2・全 a ≥ 6 で M に関する仮定なしに NumL_a(M+1, v) > 0 (M = ⌊(a−1)/(v+1)⌋)。K8331 定理BFP (M ≥ 4) の別ルートによる独立証明 (6項恒等式 + M+s vs v 三分割 + G-POS 補題) としての交叉検証に加え、播種前の年 M ∈ {0,1,2} (t = 1,2,3) への拡張が新結果: t=1 では厳密閉形式 Num(1,v) = 3(a−5)·v(v−1)(v−2)·PN、t=2 では Num(2,v) = PN·4v(2v−1)(B−u²)、t=3 では Num(3,v) = PN·(G−6v·u(u−1)(u+1))"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, front-b-boundary-positivity, bfp-independent-proof, bfp-cross-validation, pre-seed-extension, master-identity, trichotomy, g-pos-lemma, exact-closed-form, m0-t1-factorization, m1-t2-factorization, m2-t3-domination, rational-r5-domination, k8331-bfp-verified]
aliases: []
relations:
  - extends K8331
  - verifies K8331
  - extends K8333
  - extends K8325
artifacts:
  - research/experiments/caps-m4row-front-b-20261231/README.md
  - research/experiments/caps-m4row-front-b-20261231/scripts/verify_front_b.py
  - research/experiments/caps-m4row-front-b-20261231/output/front_b_verification.json
  - research/experiments/caps-m4row-front-b-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal theorem、手証明 + 機械対照 551,886 チェック)。

  **定理FRONT-B — 全 v ≥ 2・全 a ≥ 6 で (M 仮定なし): NumL_a(M+1, v) > 0、
  M := ⌊(a−1)/(v+1)⌋、s := (a−1)−M(v+1) ∈ [0,v]**。NumL_a は m=4 行構成子
  (6項積形式、SEED-T キットの build_NumL_a と同一対象)。

  **K8331 定理BFP との関係 (レース開示)**: 1815z レーンが 18:02:18Z
  (397be95d) に同一不等式を仮定 M ≥ 4 で先行出版 (5項恒等式 + オフセット
  多重集合の position-wise 優越)。本レーンのスコープクレーム cef4c9fe
  (17:58:51Z) が3分27秒先行したが両レーン並走、1815z レーンは
  「independent verification under K8332 welcome」と明記済み。本項目の
  M ≥ 4 部分は**別ルートの独立証明** (主恒等式・支配論法とも相異) で
  BFP の交叉検証であり、**M ∈ {0,1,2} 部分が新規** (BFP・SEED-T は
  M ≥ 4 / t=4 のみ、K8333 も M ≥ 4 にスコープ、t ≤ 3 行をスコープ外と
  明記)。これにより境界正値から M ≥ 4 仮定が除去される。

  証明 (各ステップは検証器の gate で機械対照):
  (F1) 主恒等式: PN = Π_{j=4}^{a−1}(N−j)、A = (N−1)(N−2)(N−3) (N = t(v+1))
  とおくと t1 = PN·(tv)_4・t2 = (t−1)t·PN·(tv)_3・t3 = tv·A·PN・
  t4 = (t−a)t·A·PN より **Num(t) = PN·G − 2·t5 − t6**、G = 4(tv)_4 +
  2(t−1)t(tv)_3 − A·t(2v+t−a)。t = M+1 では N−j ≥ v+1−s ≥ 1 で PN > 0。
  (F2) 三分割 (完全): tv−(a−1) = v−M−s より **Case I** (M+s ≤ v−1, tv ≥ a)、
  **Case IIb** (M+s = v, tv = a−1: t5 = 0・t6 = M(M+1)(a−1)!)、**Case IIa**
  (M+s ≥ v+1, tv ≤ a−2: t5 = t6 = 0)。
  (F3) 補題G-POS (全ケース): M=0: G = v(v−1)(v−2)(2v+a−13) > 0 (v ≥ 5 強制)。
  M=1: G = 2(2v)(2v−1)·B、B = 2(2v−2)²−(2v+1)u ≥ 6v²−17v+8 > 0 (v ≥ 3)、
  v=2 は s=2 強制で B=8。M=2: G ≥ 4(3v)_4 > 0。M ≥ 3: 2v+t−a = −((M−2)v+s)
  で3項すべて正。
  (F4) Case IIa: Num = PN·G > 0。
  (F5) Case IIb: PN = (a+M−4)!/M!。M=0 は t6=0・t5=0 で Num = PN·G、
  G = 3v(v−1)(v−2)(v−4) > 0 (a = v+1 ≥ 6)。M ∈ {1,2,3} は G ≥ 4(tv)_4 で
  マージン 4(a−3)(a−4) > 2 resp. (a−2)(a−3)(a−4) > 3 resp.
  (a−1)(a−2)(a−3)(a−4) > 18 (a ≥ 6)。M ≥ 4 は A ≥ M⁶・v ≥ M・
  (M−2)v+s = (M−1)v−M ≥ M(M−2)・Π_{i=a}^{a+M−4} ≥ M^{2M−6}・M! ≤ M^{M−1}
  で G·Π > M(M+1)M! (⟺ PN·G > t6)。
  (F6) Case I M=0 (a = s+1 ≤ v): **厳密閉形式 Num(1,v) = PN·v(v−1)(v−2)·3(a−5)**
  (t5 = PN·(v−s)·v(v−1)(v−2)、t6 = 0、G = v(v−1)(v−2)(2v+a−13) の代入で
  2v+a−13−2(v−s) = 3s−12 = 3(a−5))。
  (F7) Case I M=1 (u = v−s ∈ [2,v]): **厳密式 Num(2,v) = PN·4v(2v−1)(B−u²)**、
  B = 2(2v−2)²−(2v+1)u。B−u² ≥ 5v²−17v+8 > 0 (v ≥ 4)、v=3 は u=2 で 14 > 0。
  (F8) Case I M=2 (u ∈ [3,v]): R5·W = 6v·u(u−1)(u+1) ≤ 6v·v(v−1)(v+1)、
  G ≥ 4(3v)_4 ≥ 324v(v−1)³、G−R5W ≥ 6v(v−1)(53v²−109v+54) > 0 (v ≥ 2)。
  (F9) Case I M ≥ 3: t5 = PN·R5n/R5d (R5n = Π_{m=v−M−s}^{v−s} m・
  R5d = Π_{k=1}^{M−3}(tv+k))、W = 2+M(M+1)/(v−M−s) で交叉乗算厳密。
  R5·W ≤ v⁴(M+1)^{5−M} ≤ 16v⁴ < 108v⁴ ≤ M³(M+1)(M−2)v⁴ ≤ G。

  **系1 (M ≥ 4 スライス)**: Z-ROW + 崩壊恒等式 (K8331) と組み合わせて
  K8331 定理FRONT-DEPTH の境界 d_{M−3}(4,v) = Num(M+1,v) > 0 が別ルートで
  再確定 = **BFP の独立検証** (検証器 G10 は M ≥ 4 インスタンスを定理文と
  して直接照合、G11 は Z-ROW・崩壊・d_k=0 (k ≤ M−4) を有限差分で独立再導出)。
  **系2 (M ≤ 3 スライス・新)**: 播種前の年でも境界正値: a ≤ v で
  Num(1,v) = 3(a−5)·v(v−1)(v−2)·PN (完全因数分解)、v+2 ≤ a ≤ 2v+2 で
  Num(2,v) > 0、2v+3 ≤ a ≤ 3v+3 で Num(3,v) > 0、3v+4 ≤ a ≤ 4v+4 で
  Num(4,v) > 0 (M=3、SEED-T と一致)。K8333 STAIRCASE の反対角線正値の
  播種前年版に相当。

  スコープ外: k > M−3 の非消滅 (FRONT 則の完全化・単一交叉構造との接続)、
  t ≤ 3 行の (t,k) 差分構造 (K8333 スコープ外リスト)、t+k ≥ M+2 の符号、
  L3 停滞則・e(2) グリッチ・退化域成長則の全称化、L(33) 以降の完全分類、
  行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、他次元・多人数一般化。
evidence: |
  検証器 verify_front_b.py (標準ライブラリのみ・厳密整数・fail-closed・
  @gate 構成、~53秒): G1 主恒等式・項因数分解・多項式構成子 (独立経路) との
  一致 (a ≤ 80 × v ≤ 40 × t ∈ {1,2,3,4,7,M+1,M+2}) 18,757 / G2 PN > 0
  (a ≤ 200 × v ≤ 100) 19,305 / G3 補題G-POS (M 別閉形式 + 証明書、
  a ≤ 150 × v ≤ 80) 11,455 / G4 Case IIa 2,715 / G5 Case IIb (M=0 閉形式・
  M∈{1,2,3} マージン・M≥4 支配鎖全成分 + G·Π > M(M+1)M! の厳密照合) 955 /
  G6 Case I M=0 厳密閉形式 (a,v ≤ 300) 43,660 / G7 Case I M=1 厳密式 +
  5v²−17v+8 grid v ≤ 200,000 + 単調性証明書 222,197 / G8 Case I M=2 支配 +
  53v²−109v+54 grid v ≤ 200,000 + 証明書 (v=2 で 48・導関数 106v−109 ≥
  103) 207,203 / G9 Case I M≥3 交叉乗算厳密 + 境界鎖 (108v⁴ > 16v⁴) 3,488 /
  G10 エンドツーエンド Num(M+1,v) > 0 (dense a ≤ 200 × v ≤ 100 = 19,500 +
  sparse a ∈ {400..5000} × v ∈ {200..6000} = 30。M ≥ 4 インスタンスは
  K8331 BFP の直接交叉照合) 19,335 / G11 前面接続の独立再導出 (Z-ROW・
  d_k = 0 for k ≤ M−4・崩壊 d_{M−3} = Num(M+1) > 0 を有限差分で直接計算、
  a ≤ 60 × v ≤ 20) 2,816。**計 551,886 チェック・0 失敗・ALL GATES PASS**。
  2回実行でチェック数完全一致 (決定論的、タイムスタンプ以外の JSON 完全一致)。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8332: CAPS m=4 行 定理FRONT-B — 完全境界正値 (BFP 独立証明 + 播種前拡張)

**定理FRONT-B (全称)**: 全 v ≥ 2・a ≥ 6 で M 仮定なしに NumL_a(M+1,v) > 0。
M ≥ 4 部分は K8331 定理BFP (1815z レーン・397be95d 18:02:18Z 先行出版) の
**別ルート独立証明** (主恒等式: 6項→PN·G−2t5−t6、支配論法: オフセット優越で
なく陽な境界鎖) で交叉検証。**M ∈ {0,1,2} (播種前の年 a ≤ 3v+3) は新結果**:
t=1 では構成子の値が完全因数分解された厳密閉形式 Num(1,v) = 3(a−5)·v(v−1)(v−2)·PN
になる (a = s+1 ≤ v)、t=2 では Num(2,v) = PN·4v(2v−1)(B−u²)、t=3 では
Num(3,v) = PN·(G−6v·u(u−1)(u+1))。境界正値から M ≥ 4 仮定が除去され、
K8333 STAIRCASE の反対角線正値の播種前年版が埋まる。

証明構造: (F1) 主恒等式 Num = PN·G − 2t5 − t6 (t3・t4 の共通因数 A·PN が鍵)、
(F2) tv−(a−1) = v−M−s による完全三分割 (Case I / IIb / IIa)、(F3) 補題G-POS、
(F4-F9) 各ケースの支配 (M=0 は t6=0、M∈{1,2,3} は G ≥ 4(tv)_4 + マージン、
M ≥ 4 は M⁶-型支配鎖、Case I は M 別の厳密式/有理 R5 支配 108v⁴ > 16v⁴)。

検証器 551,886 チェック・ALL GATES PASS (G10 エンドツーエンド 19,335 は
M ≥ 4 スライスで BFP の直接交叉照合、G11 は FRONT-DEPTH 接続の独立再導出)。
レース: 本レーンのクレーム cef4c9fe (17:58:51Z) は BFP 出版の3分27秒先行、
1815z レーンのコミットメッセージが「independent verification under K8332
welcome」と明記、本項目はその要請への応答。
