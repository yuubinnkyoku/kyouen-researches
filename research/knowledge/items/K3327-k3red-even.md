---
id: K3327
title: "M 偶数帯の K3-RED 完成とプログラム完全決着（L-ODDGAP・EVEN-REDUCE・K3-RED-EVEN・K3-RED-FINAL）: M ≡ 2 (mod 4) では全表現が奇奇なので類内の全 2 点間 x 距離が偶数（L-ODDGAP・q0 奇は EQ-0 の対偶）になり、bad 形 D_x ∈ {1,3} が強制する奇数距離 1/3 のペアと矛盾して即死する（奇数帯で 9,216 ケースの記号分割 + 3.2 億 solves の grind を要した Dx=3 カーネルの M 偶数版が 1 行のパリティで閉じる）。M ≡ 0 (mod 4) は全表現偶偶により M/4-類への 2 倍化全単射（EVEN-REDUCE: 点 = 2×(M/4-類) + 一様 x-シフト・(D,z,D_x,D_y) すべて 2 倍・k 保存）で原始族に還元。以上と ENDPT（K3325・M パリティ自由）・XGAP（K3322）・RED-BAD（K3320）の合わせ技で **M 偶の k=3 type d 類はすべて D ≥ 6（K3-RED-EVEN）**。K3325（奇数帯）+ K3327（M 偶）+ K3326（q0 偶は否認）により **K3-RED プログラム完全決着: D ≥ 6 ⟺ q0 奇（K3-RED-FINAL）**"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- parity
- sum-of-two-squares
aliases:
- L-ODDGAP (proved, universal): for M = 2 (mod 4), every representation (A,S) of M has A,S both odd (odd^2 + odd^2 = 2 mod 4); for any two points of a level-q0 class (q0 odd, forced since M even => q0 odd by EQ-0's contrapositive, K3326), A_i - A_j = q0*(x_i - x_j) is even, hence EVERY pairwise x-distance is even. Consequently D_x in {1,3} is unrealizable: with the sorted x-gaps a,b >= 1 (X = a+b, pairwise distances {a,b,a+b}), D_x = 1 forces x_p - x_q = X-1 in {a,b} hence the other gap = 1; D_x = 3 forces x_p - x_q = X-3 in {a,b,-a,-b,0(p=q)} giving a=3 or b=3 or (a,b)=(1,1) or (X=3, distances {1,2,3}) - in every case a pair at ODD x-distance 1 or 3 exists, contradicting L-ODDGAP. Machine-checked: all 73,246 M=2 (mod 4) k=3 classes at M <= 2e7, q0 <= 49 have all pairwise x-distances even (0 failures).
- EVEN-REDUCE (proved, universal): for M = 0 (mod 4) all representations are even, and the level-q0 class of M at kx maps bijectively (k preserved) to the level-q0 class of M/4 at w0x' = w0x*2^{-1} (mod q0), with points exactly 2*(M/4-class points) + uniform x-shift delta in {0,-1} (delta = (w0x - 2*w0x')/q0); since a uniform (u,v)-shift leaves D invariant and the 2x scaling doubles it, (D, z, D_x, D_y) all DOUBLE. Stripping all factors of 4, every M-even class reduces to a base class with M' = 1 (mod 4) [odd band: D >= 6 by K3325] or M' = 2 (mod 4), and D(M) = 2^j*D(M') >= 6*2^j >= 12 for the M' = 1 (mod 4) branch. Machine-checked on all 6,746 M=0 (mod 4) k=3 classes at M <= 2e6, q0 <= 49: exact multiset + doubling verification, 0 failures.
- K3-RED-EVEN (proved, chain): every M-even k=3 type d class has D >= 6. Proof: M even => q0 odd (EQ-0 contrapositive), so RED-BAD applies (D < 6 iff B1-B4; L-PAR needs only q0 odd). By EVEN-REDUCE it suffices to handle M = 2 (mod 4). There every bad shape dies: (0,0) by L-CONC; the D_x = 0 endpoint shapes B1 (4,0,1..4), B2 (2,0,1..3), B3 (-2,0,1) by ENDPT (K3325 - its proof uses only q0 odd and XGAP, never M parity); D_x in {1,3} by L-ODDGAP; D_x in {2,4} by XGAP (K3322: q0 | 2g with g in {2,4} forces q0 | 4 resp. 8, impossible for odd q0 >= 3; the all-even-distance sub-case (a,b)=(2,2) of D_x=4 dies on the distance-2 XGAP); D_x >= 5 automatic (D >= 2*D_x + z >= 6). Census corroboration: 73,246 classes at M <= 2e7, 0 violations, minD 10 (M=850=2*425, q0=3, shape (-2,6,0)); matches K3320's even-band minD 10, whose source is exactly the M=2 (mod 4) primitive family.
- K3-RED-FINAL (proved dichotomy; closes the K3-RED program): for k=3 type d classes, D >= 6 IF AND ONLY IF q0 is odd. (<=) q0 odd: M = 1 (mod 4) by the K3325 chain (K3-RED-ODD: K3320+K3321+K3322+K3324+K3325), M even by K3-RED-EVEN (this item). (=>) q0 even: FALSE - refuted by K3326's 10 counterexample classes (D in {4,5}, M <= 1e7). The K3318 conjecture is settled with a sharp parity dichotomy: the inequality holds on exactly the q0-odd regime, both M parities.
relations:
- type: depends_on
  target: K3326
  note: EQ-0 の対偶（M 偶 ⟹ q0 奇）と 3 レジーム分解を継承。レジーム (iii) を本項目が閉じる
- type: depends_on
  target: K3325
  note: ENDPT（D_x=0 端点形の全称排除・q0 奇のみ使用で M パリティ自由）と K3-RED-ODD（奇数帯ベースケース）
- type: depends_on
  target: K3322
  note: XGAP（D_x ∈ {2,4} の排除・q0 | 2g）
- type: depends_on
  target: K3320
  note: RED-BAD 還元（D < 6 ⟺ B1–B4・q0 奇で適用）・L-CONC・L-AUTO
- type: related
  target: K3318
  note: K3-RED 不等式の予想元。K3-RED-FINAL により二分法（D ≥ 6 ⟺ q0 奇）として完全決着
- type: related
  target: K3321
  note: 奇数帯では Dx=3 カーネルに 9,216 ケース分割 + bounded grind（3.2 億 solves）を要したが、M 偶数版は L-ODDGAP の 1 行で閉じる（grind 不要）
- type: related
  target: K2569
  note: Lemma CD の k=3 制限は全レジームで決着（q0 奇: 成立・q0 偶: 反例）
artifacts:
- path: research/experiments/k3meven-0240z-20261226/README.md
  role: experiment-report
  note: L-ODDGAP・EVEN-REDUCE・K3-RED-EVEN・K3-RED-FINAL の全文書
- path: research/experiments/k3meven-0240z-20261226/scripts/k3meven.js
  role: computation
  note: 2 モード検証器（meven: M ≡ 2 (mod 4) 全数 census + L-ODDGAP 検査・m4reduce: M/4-類との厳密対応検査）
- path: research/experiments/k3meven-0240z-20261226/outputs/k3meven-census.json
  role: data
  note: meven 集計（M ≤ 2e7・73,246 類・違反 0・L-ODDGAP 0 失敗・minD 10・per-q0 統計）
- path: research/experiments/k3meven-0240z-20261226/outputs/k3meven-m4reduce.json
  role: data
  note: m4reduce 集計（M ≤ 2e6・6,746 類・EVEN-REDUCE 0 失敗）
scope: L-ODDGAP・EVEN-REDUCE は全称・初等証明（機械確認付き）。K3-RED-EVEN は既存定理との合わせ技による全称定理。K3-RED-FINAL は K3325 + K3327 + K3326 の合成による二分法の全称定理（q0 偶方向は有限完全反例による否認）。census は相関確認（決定的全数）で証明の代替ではない
evidence: 手証明（L-ODDGAP・EVEN-REDUCE・場合分け表）+ 決定的機械検証（meven M ≤ 2e7: 73,246 類・L-ODDGAP/D ≥ 6 とも 0 違反・m4reduce M ≤ 2e6: 6,746 類 0 失敗）+ K3320 k3d-even.json minD 10 との一致・決定的
---

# K3327: M 偶数帯の K3-RED 完成とプログラム完全決着

## 発見

K3326 の 3 レジーム分解で残った未解決はレジーム (iii)（M 偶 & q0 奇）の
カーネル形 B3 (3,0)/(3,1)・B4 (3,0) のみ（端点形は ENDPT で排除済み）。
奇数帯ではこれらの排除に K3321/K3324 の大規模 grind が必要だった。
しかし M ≡ 2 (mod 4) では**全表現が奇奇**であるため、類内の 2 点間
R-gap は常に偶数 − bad 形 D_x = 3 が強制する「x 距離 1 または 3 の
ペア」（R-gap = q0·g は奇）と即座に矛盾する。カーネルはパリティで空。

## L-ODDGAP（証明）

M ≡ 2 (mod 4) ⟹ A² + S² ≡ 2 (mod 4) ⟹ A, S とも奇。
類の点: A = q0·x − w0x（A は M の表現）⟹ 任意の 2 点で
A_i − A_j = q0·(x_i − x_j)。両 A 奇 ⟹ 左辺偶 ⟹ q0 奇より
**x_i − x_j は偶**。

**D_x ∈ {1,3} の排除**: 3 点の x 座標をソートし gap を a, b ≥ 1
（X = a+b）。2 点間距離は {a, b, a+b}。
- D_x = 1: x_p − x_q = X − 1。X−1 ∈ {a, b}（= −a は 2a+b=1、
  = −b は a+2b=1 で不可。p = q なら X = 1 で 3 相異 x と矛盾）。
  よって他方の gap = 1 ⟹ **奇数距離 1**。
- D_x = 3: x_p − x_q = X − 3 ∈ {a, b, −a, −b, 0, ±X}:
  = a ⟹ b = 3・= b ⟹ a = 3・= −a ⟹ 2a+b=3 ⟹ (1,1)・
  = −b 同様・= 0 (p=q) ⟹ X=3 ⟹ 距離 {1,2,3}・= ±X は不可。
  いずれも **奇数距離 1 or 3** が存在し L-ODDGAP と矛盾。∎

機械確認: M ≤ 2×10⁷ の M ≡ 2 (mod 4) k=3 類 73,246 類すべてで
全 2 点間 x 距離が偶数（0 失敗）。

## EVEN-REDUCE（証明）

M ≡ 0 (mod 4) ⟹ A² + S² ≡ 0 (mod 4) ⟹ A, S とも偶。
A = 2A'・S = 2S'（A'² + S'² = M/4）。類点 x = (A + w0x)/q0 は
2·((A' + w0x')/q0) + δ の形（w0x' = w0x·2⁻¹ (mod q0)・
δ = (w0x − 2w0x')/q0 ∈ {0, −1}・全点で一様）。y = S/q0 = 2·(S'/q0)。
一様 (u,v)-シフトは U_full・X・T を保存するアフィン変形なので
D → 2D・z → 2z・D_x → 2D_x・D_y → 2D_y・k は保存。

4 をすべて剥がすと基底は M' ≡ 1 (mod 4)（奇数帯・K3325 で D ≥ 6）
または M' ≡ 2 (mod 4) で、D(M) = 2^j·D(M') ≥ 6·2^j。∎

機械確認: M ≤ 2×10⁶ の M ≡ 0 (mod 4) k=3 類 6,746 類すべてで
M/4-類との厳密対応（多重集合・2 倍・シフト ∈ {0,−1}）を検証し 0 失敗。

## K3-RED-EVEN（M 偶数帯・合わせ技）

M 偶 ⟹ q0 奇（K3326 EQ-0 の対偶）⟹ L-PAR 成立・RED-BAD 適用
（D < 6 ⟺ B1–B4）。EVEN-REDUCE で M ≡ 2 (mod 4) に帰着し:

| bad 形 | 排除 |
|---|---|
| (0,0) | L-CONC |
| B1 (4,0,1..4)・B2 (2,0,1..3)・B3 (−2,0,1) | ENDPT（K3325・M パリティ不使用） |
| D_x ∈ {1,3} | **L-ODDGAP** |
| D_x ∈ {2,4} | XGAP（q0 \| 4・q0 \| 8 が不可。(2,2) 全偶サブケースも距離 2 で死） |
| D_x ≥ 5 | 自動（D ≥ 2D_x + z ≥ 6） |

> **K3-RED-EVEN**: M 偶の k=3 type d 類はすべて D ≥ 6。∎

census 相関: 73,246 類（M ≤ 2×10⁷）で違反 0・minD 10
（M=850 = 2·425・q0=3・(−2,6,0)）。K3320 k3d-even.json の
偶数帯 minD 10 と一致（来源は M ≡ 2 (mod 4) 原始族）。

## K3-RED-FINAL（プログラム決着）

- **q0 奇**: M ≡ 1 (mod 4) は K3325 チェーン・M 偶は K3-RED-EVEN
  ⟹ **D ≥ 6 全称成立**。
- **q0 偶**: K3326 の 10 反例（D ∈ {4,5}）⟹ **不成立**。

> **K3-RED-FINAL（二分法）**: k=3 type d 類において
> **D ≥ 6 ⟺ q0 奇**。K3318 の予想は完全決着。∎

奇数帯の Dx=3 カーネル（K3321/K3324: 9,216 記号ケース +
bounded grind 3.2 億 solves）が M 偶数版では 1 行のパリティで
閉じたことは、grind の重さが「q0 奇のもとで R-gap が奇になり得る」
（M 奇 ⟹ 表現 {奇,偶} ⟹ R-gap 奇可）ことに起因していたことを
裏付ける。

## エピステミック状態

L-ODDGAP・EVEN-REDUCE は全称・初等証明。K3-RED-EVEN は
K3320/K3322/K3325/K3326 との合わせ技の全称定理。K3-RED-FINAL は
二分法の全称定理。census（決定的全数）は相関確認で証明の代替ではない。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
