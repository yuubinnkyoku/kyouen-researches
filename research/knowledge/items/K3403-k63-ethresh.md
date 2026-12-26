---
id: K3403
title: "K63-ETHRESH（全称・すべての K ≥ 1）: M = 5^K q ファミリーの ε 閾値普遍定理。軌道 O_j の ε=1 基底 π5^j π5c^(K−j) π_q = (A+Bi)π_q に対して: (E1) 全候補（両基底×全単元）の raw im は ±(Aa−Bb) または ±(Ab+Ba)（代数恒等式）。(E2) A+Bi = 5^min(j,K−j)·π5^{2j−K}（j ≥ K−j）/ 5^j·conj(π5^{K−2j})（j < K−j）なので、自由軌道の ε 閾値は常に |Re π5^m|·X = |Im π5^m|·Y（(X,Y) ∈ {(a,b),(b,a)}）、m = |K−2j| ≡ K (mod 2)。閾値の新しい数は存在しない。(E3) K 偶数の中間軌道 O_{K/2}（m=0）は B=0 で raw im = ±5^{K/2}a/±5^{K/2}b が定符号 → K3347 O2 と合わせて ε はすべてのクラスで固定。(E4) 閾値等号は不可能（一様ノルム論法: raw im = 0 ⟺ 候補が実数 ⟺ 5^K q が平方 ⟺ q = 5）。K3348/K3349/K3397 の個別の q = 5t²/25t²/125t²/3125t²/625t² 計算を一本化。(E5/E6) K3348 の 3/4 = π5²、K3349 の公開自由形式 12 件すべて（±(Aa−Bb)/±(Ab+Ba) の正有理数倍・縮約比 = π5^m 比、O0/O5→m=5・O1/O4→m=3・O2/O3→m=1）、K3397 の 7/24 = π5⁴ と厳密整合。(E7) 予測: K=3 は {2/1, 2/11}、K=6 は {3/4, 7/24, 44/117}（π5⁶ = −117+44i）"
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
- K63-ETHRESH (proved, universal, all K >= 1): for M = 5^K q (q = 1 mod 4 prime, q != 5) with the K3347 element structure (orbit O_j has eps=1 base pi5^j pi5c^(K-j) pi_q and eps=0 base its conjugate; candidates u * base over units, norm 5^K q), writing pi5^j pi5c^(K-j) = A + Bi: (E1) the raw im of every candidate is +-(A a - B b) or +-(A b + B a) (algebraic identity). (E2) A + Bi = 5^min(j,K-j) * pi5^(2j-K) if j >= K-j, else 5^j * conj(pi5^(K-2j)); hence every free-orbit eps threshold is |Re pi5^m| X = |Im pi5^m| Y with (X,Y) in {(a,b),(b,a)} and m = |K-2j| = K mod 2 parity, 0 <= m <= K - no new threshold numbers can ever appear. (E3) for K even the middle orbit O_(K/2) has m = 0, B = 0, raw im = +-5^(K/2) a or +-5^(K/2) b, definite on a,b >= 1, so its eps is FIXED in every class (with K3347 O2: same re and norm force the two candidates' ims to be negatives). (E4) equality at any threshold is impossible, uniformly over all K, j: raw im = 0 iff the candidate is real iff |cand|^2 = 5^K q is a perfect square iff q = 5 (excluded); this one-line norm argument replaces the ad-hoc q = 5 t^2 / 25 t^2 / 125 t^2 / 3125 t^2 / 625 t^2 impossibility computations in K3348/K3349/K3397. (E5/E6) exact corroboration: K3348's 3/4 = pi5^2 ratio; all 12 published K3349 free forms (i5shape EPS_RULES) are positive rational multiples of +-(Aa-Bb) or +-(Ab+Ba) with reduced ratio = pi5^m ratio (O0/O5 -> m=5, O1/O4 -> m=3, O2/O3 -> m=1); K3397's 7/24 = pi5^4 (free orbit O_0, m=4). (E7) predictions: K=3 thresholds in {2/1, 2/11}; K=6 in {3/4, 7/24, 44/117} (pi5^6 = -117+44i).
relations:
- type: related
  target: K3348
  note: 3/4 閾値の π5² 由来の観察を全称化（k2shape 自身が |Im π5²|/Re π5² と明記）
- type: related
  target: K3349
  note: 「閾値は軌道基底 π5^k の係数比」という観察を全称定理に昇格。公開自由形式 12 件と厳密整合
- type: related
  target: K3397
  note: 24/7 = π5⁴ 閾値・O_2 中間軌道固定の実例。E4 が K3397 の 7a=24b ⟹ q=625t² 計算を一本化
- type: related
  target: K3347
  note: 要素構造（軌道基底・O1/O2）が定理の設定。π5·π5c = 5 の UFD 事実が E2 の核
- type: related
  target: K3397
  note: 番号衝突解消（2026-12-26 0815z・0645z fastlane による改番）: 0745z fastlane が 07:58:03Z（commit 5d1bb9ca）に K63-RSHAPE を K3397-k63-rshape.md として改番済みだったのに対し、本項目（ETHRESH）は 08:01:49Z（commit 88417aa5）の後着。AGENTS.md 後着改番規約により K3397 → K3403 へ改番（旧 K3397-k63-ethresh.md は削除・claim/log の参照は更新済み・kit README 内の旧番号表記は MANIFEST-sha256 整合性のため歴史的記録として残す）
artifacts:
- path: research/experiments/ethresh-0645z-20261226/README.md
  role: experiment-report
  note: 定理 E1-E7・証明骨格・検証設計・予測表
- path: research/experiments/ethresh-0645z-20261226/scripts/ethresh.py
  role: verification
  note: 検証器（verify モード・決定的・stdlib のみ）
- path: research/experiments/ethresh-0645z-20261226/outputs/ethresh-verify.json
  role: data
  note: 7 checks ALL PASS（K≤16 記号恒等 1,216 ケース・K3349 形式 12 件・grounding 6 実例）
- path: research/experiments/ethresh-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---
# K63-ETHRESH

## 主張

M = 5^K q（q ≡ 1 mod 4 素数・q ≠ 5）の軌道 O_j（基底
π5^j π5c^(K−j) π_q = (A+Bi)π_q）について:

- **E1** 全候補の raw im は ±(Aa−Bb) か ±(Ab+Ba)。
- **E2** A+Bi = 5^min(j,K−j)·π5^{±m}、**m = |K−2j|**。自由軌道の
  ε 閾値は常に π5^m の係数比（向きは (a,b)/(b,a) 両方）。
- **E3** K 偶数の中間軌道 O_{K/2} は常に ε 固定。
- **E4** 閾値等号は不可能（5^K q 平方 ⟺ q=5、一様論法）。
- **E5/E6** K3348・K3349（12 形式）・K3397 と厳密整合。
- **E7** K=3 は {2/1, 2/11}、K=6 は {3/4, 7/24, 44/117} を予測。

## 検証

verify モード 7 checks ALL PASS: K ≤ 16 全 (K,j,unit,基底) の記号恒等
1,216 ケース、5^K q 非平方（211 素数 × 16 K）、公開閾値 5 件・
K3349 自由形式 12 件の厳密一致、K=4 grounding 6 実例。

## 意義

K3348/K3349/K3397 に跨る閾値観察の全称定理化。m 公式により
今後の K の閾値を事前予測でき、ファミリー解析の検算を削減。
E3（中間軌道固定）と E4（一様不可能性）は新しい系。
