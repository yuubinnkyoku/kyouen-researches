---
id: K3324
title: "B3 (3,1) カーネルの全称閉包（K3-KERNEL-31・GRIND-31）: 奇数帯 k=3 type d 類に bad config B3 の (D_x, D_y) = (3,1) 形（z = −2）は全称的に存在しない。還元は K3321/K3322 と同一構造（XGAP-SPLIT で距離 3 ペア強制 → Q3-C で q0=3 → AO/TYPE-LEM で M = p²q・p ≡ 2 mod 3 → 因数分解方程式で α−β ∈ {1,3,9} or α+β ∈ {3,9} → 鏡映被覆）、shape 条件を D_y = 1（⟺ S_tr = min(S_p,S_q)+3）に差し替えた記号サブケース grind（bounded d=1/3/9 全範囲 0 サバイバー・dependent zt=−6 の 64 直線すべて空・計 3.2 億 solves）。これで B3 の残りは (0,1) のみ、K3-RED の残る bad config は D_x = 0 端点形（B1 (0,1..4)・B2 (0,1..3)・B3 (0,1)）と偶数帯のみ"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
aliases:
- K3-KERNEL-31 (proved, universal): for odd-band k=3 type d classes, no bad config of shape (D_x, D_y) = (3, 1) with z = -2 (the B3 (3,1) entry of the K3320 table) exists. Combined with K3321 ((3,0) closed) and K3322 (B4 fully closed, B3 (1,0),(2,0),(1,1),(2,1) closed by XGAP), the B3 family is now closed except for the endpoint shape (0,1), and the entire remaining K3-RED program for the odd band is the D_x = 0 endpoint shapes B1 (0,1..4), B2 (0,1..3), B3 (0,1) plus the even band.
- GRIND-31 (proved, universal, machine closure): same reduction chain as K3321 (XGAP-SPLIT forces the x-distance-3 pair, Q3-C forces q0=3, AO + TYPE-LEM force M = p^2 q with p = 2 mod 3, q = 1 mod 3, GAP-FACT forces alpha-beta in {1,3,9} or alpha+beta in {3,9}, mirror covering reduces to P-a/P-b), with the shape condition replaced by D_y = 1 iff S_tr - min(S_p, S_q) = 3 (third-of-roles point's S exceeds the smaller role-S by exactly 3; if tr were 3rd-ranked the top-2 sum minus (S_p+S_q) would be 0, so tr is 1st or 2nd ranked and the difference is S_tr - min). z-target is 3z = -6 only (B4 has D_y = 0 by definition, so no (3,1) with z = -4). Bounded sub-cases: Cauchy bounds identical to K3321 (max 1,195,691), d = 1 (109s, 63.3M solves), d = 3 (215s, 127.0M solves), d = 9 (211s, 126.7M solves) all SURVIVORS 0; the (8,1),(7,2),(5,4) alpha+beta=9 family is included in each run. Dependent sub-cases: k3line31.js (k3line2.js restricted to zt = -6), a superset check with NO shape condition: 144 feasible, 80 invalid (alpha,beta), all 64 lines empty (passing points 0, t in +-150,000, canonical particular solution) - emptiness without the shape condition closes (3,1) a fortiori; consistent with K3321's 128 lines = 64 (zt=-6) + 64 (zt=-12).
- E-31 (finite observation): 0 occurrences of the (z=-2, D_x=3, D_y=1) shape among all 20,434 q0=3 k=3 classes with M <= 1e7 (E-ENDPT, K3322 addendum).
relations:
- type: depends_on
  target: K3321
  note: (3,0) カーネルの grind 構造（k3grind.js・k3line2.js・Cauchy bound・鏡映被覆・TYPE-LEM）を直接流用し、shape 条件のみ差し替え
- type: depends_on
  target: K3322
  note: XGAP-SPLIT による D_x = 3 ⟹ 距離 3 ペア強制と B3 残形の特定を受け継ぐ
- type: depends_on
  target: K3320
  note: bad config B1–B4 表・Q3-C・AO・恒等式 D = 2·max(D_y, D_x+z) − z を継承
- type: related
  target: K2569
  note: 残る D_x = 0 端点形（B1/B2/B3 の (0, D_y)）と偶数帯の排除が完了すれば K3-RED 不等式（Lemma CD の k=3 制限）が全称成立する
artifacts:
- path: research/experiments/k3kernel31-0240z-20261226/README.md
  role: experiment-report
  note: (3,1) カーネルの還元・shape 条件・grind 実行記録
- path: research/experiments/k3kernel31-0240z-20261226/scripts/k3grind31.js
  role: computation
  note: (3,1) bounded grind 本体（zt=−6・shape 条件 S_tr = min(S_p,S_q)+3）
- path: research/experiments/k3kernel31-0240z-20261226/scripts/k3line31.js
  role: computation
  note: (3,1) dependent 直線解析（zt=−6 制限・スーパーセット・64 直線空）
- path: research/experiments/k3kernel31-0240z-20261226/outputs/grind31-summary.json
  role: data
  note: grind 集計（bounded 3 族 0 サバイバー・dependent 64 直線空・数値確認）
- path: research/experiments/k3kernel31-0240z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの SHA-256
scope: K3-KERNEL-31 は全称定理（手証明の還元チェーン K3321/K3322 継承 + 記号サブケース有限閉包 grind）。スコープは奇数帯（q0 奇数）k=3 type d 類。K3-RED 不等式（D ≥ 6）自体は未証明: 残る D_x = 0 端点形（B1 (0,1..4) 非対称枝・B2 (0,1..3)・B3 (0,1)）と偶数帯（XGAP 不適用）。E-31 は有限観測
evidence: 還元チェーン（K3321/K3322 の全称補題群）+ 記号サブケース有限閉包 grind（bounded 3.2 億 solves 0 サバイバー・dependent 64 直線空・決定的）+ 独立数値確認（1e7 で出現ゼロ）・決定的
---

# K3324: B3 (3,1) カーネルの全称閉包

## 設定

K3320 の記法を継承。bad config B3 は (z, D_x, D_y) = (−2, D_x ∈ 0..3,
D_y ∈ 0..1)。K3321 で (3,0)、K3322 の XGAP で (1,0),(2,0),(1,1),(2,1)、
K3320 の L-CONC で (0,0) が閉じ、残る (0,1) と (3,1) のうち本項目は
**(3,1) を閉じる**。(3,1) なら D = 2·max(1, 3−2) + 2 = 4 < 6 で
bad になる。

## 還元（K3321/K3322 と同一構造）

1. **XGAP-SPLIT (K3322)**: D_x = 3 ⟹ split (3,0)/(0,3) のみ ⟹
   x 距離 3 ペア（R-gap 9）。
2. **Q3-C (K3320)**: q0 = 3・c ∈ {1/3, 2/3}。
3. **AO + TYPE-LEM (K3320/K3321)**: k=3 ⟹ M ∈ {p²q, p⁵}・
   p⁵ と p ≡ 1 (mod 3) は統一型で gap-9 不可能 ⟹
   **M = p²q・p ≡ 2 (mod 3)・q ≡ 1 (mod 3)**。
4. **GAP-FACT (K3321)**: gap pair は (z₁,z₂)/(z₂,z₃)・
   8 方程式は (α∓β)·(線形) = ±9 ⟹ α−β ∈ {1,3,9} または
   α+β ∈ {3,9}。
5. **鏡映被覆 (K3321)**: P-a/P-b 解析 + 全 σ 列挙で被覆。

## (3,1) の shape 条件

D_y = (Y₁+Y₂) − (y_p+y_q) = 1 ⟺ (上位 2 つの S の和) −
(S_p + S_q) = 3（S = 3y・3 点のみ）。役割上の第 3 点 tr
（≠ p, q）が S 3 位なら上位 2 は {p, q} で左辺 0、矛盾。
tr が 1 位 or 2 位なら上位 2 は {tr, max(S_p,S_q)} で左辺は
**S_tr − min(S_p, S_q)**。よって

> **D_y = 1 ⟺ S_tr − min(S_p, S_q) = 3**

を k3grind31.js の shape 条件とした（K3321 の「Sv[tr] ≤ Sv[pp]
&& Sv[tr] ≤ Sv[qq]」の差し替え）。他の全フィルタは K3321 と同一。
z target は 3z = −6 のみ（B4 は D_y = 0 定義なので (3,1) に
z = −4 はない）。

## GRIND-31（機械閉包・主結果）

- **bounded**: サブケース構造・Cauchy bound（最大 1,195,691）は
  K3321 と同一（det/num の次数解析は zt に非依存、zt = −6 は
  K3321 の ztargets に含まれる）。d = 1（109.2s・63,293,952
  solves）・d = 3（215.0s・127,036,416）・d = 9（210.6s・
  126,669,312）の全範囲走査で **SURVIVORS: 0**。
  (8,1),(7,2),(5,4)（α+β=9 族）は各実行に同梱。
- **dependent**: k3line31.js（k3line2.js の zt = −6 制限）は
  **shape 条件なしのスーパーセット**解析: feasible 144・無効
  (α,β) 80・**64 直線すべて空**（passing points 0・t ∈ ±150,000・
  正準特殊解）。shape なしで空なら (3,1) も自動的に閉じる。
  K3321 の 128 直線 = 64 (zt=−6) + 64 (zt=−12) と整合。
- **数値**: E-ENDPT（K3322 追伸）で M ≤ 1e7・20,434 クラス中
  (3,1) 形出現 0。

以上で **奇数帯 k=3 type d 類に B3 (3,1) 形 bad config は存在
しない**（K3-KERNEL-31）。∎

## K3-RED 残課題の現状

| bad config | 状態 |
|---|---|
| B4 (z=−4) | **全形閉包**（K3321 (3,0) + K3322 XGAP） |
| B3 (z=−2) | (3,0) K3321・(3,1) 本項目・(1,0),(2,0),(1,1),(2,1) K3322・(0,0) K3320 ⟹ **残る (0,1) のみ** |
| B2 (z=2) | (1,·) K3322・(0,0) K3320 ⟹ **残る (0,1),(0,2),(0,3)** |
| B1 (z=4) | 対称枝 K3320 ⟹ **残る (0,1),(0,2),(0,3),(0,4) 非対称枝** |
| 偶数帯 | 別枠（XGAP 不適用・minD 10 観測） |

**残るのは D_x = 0 端点形のみ**（p, q が x 端点）。実測下界
（E-ENDPT: z=2 で min D_y = 4・M=325 が D=6 で緊達・z=4 で 14・
z=−2 で 8）は必要下界（B2: 4・B1: 5・B3: 2）を上回っており、
弦の高さの精密化（y_r > y_q + (x_r−x_min)(y_p−y_q)/X・
x_r − x_min ≥ q0 ≥ 3）で閉じる見込み。

## エピステミック状態

K3-KERNEL-31 は全称定理: 還元チェーン（K3321/K3322 の全称補題群・
手証明）+ 記号サブケース有限閉包 grind（決定的）。数値検出は独立
確認で証明の代替ではない。**K3-RED 不等式（D ≥ 6）自体は未証明**:
残る D_x = 0 端点形と偶数帯。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（checkout なし）。
