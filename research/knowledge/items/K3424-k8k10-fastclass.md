---
id: K3424
title: "FAST-CLASS（classSize のガウス整数 2 乗和表現列挙による厳密計算・M~10²⁶ まで・273/273 回帰一致）+ K3-ROSTER-CORRECTION（K3422 の k3 witness 名簿の過小計数訂正: +15 個・h∈{4..24} 計 87 個・定理は全て存続）+ KERNEL-DMIN-EQ-30（h∈{25..30} の全 6 新帯域で k3 witness 存在・KERNEL-DMIN-EQ は h∈{4..30} の 27 帯で証明済みに拡大）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- gaussian-integers
- factorization
- primality
aliases:
- FAST-CLASS (method, proved exact): classSize(M, h, kx) - the count of lattice points o^2 + (2hy)^2 = M with o >= 1, y >= 1, o = +-kx mod 2h - computed exactly by enumerating all sum-of-two-squares representations of M via Gaussian integers: deterministic factorization (Pollard rho + Miller-Rabin), Hermite-Serret representation of each 1 mod 4 prime (deterministic base search for sqrt(-1) mod p + Gaussian Euclid), full enumeration of conjugate-exponent vectors, dedup of essentially-distinct (|Re|, |Im|) pairs, count of orientations with b = 0 mod 2h, y >= 1, o = +-kx mod 2h. Handles M up to ~1e26 (the K3422 y-scan capped at M > (2h*5e6)^2). Completeness of the representation list is the standard unique-factorization theorem in Z[i].
- FAST-CLASS-REGRESS (verification, exact match): all 273 candidates at h in {2..24} whose classSize was known to the K3422 scanner match the fast computation exactly (0 mismatches); the remaining 212 unknown candidates are all resolved. Deterministic (no randomness, fixed iteration order).
- K3-ROSTER-CORRECTION (finite-data correction of K3422): K3422's per-band k3 witness lists undercounted wherever classSize was scan-capped. +15 additional k3 witnesses: h=12: 49,713,862,550,174,785 and 66,674,235,803,609,237,185; h=13: 12,379,191,167,773,205 and 200,875,696,595,622,985; h=17: 30,633,224,340,652,817; h=18: 3,340,155,703,922,656,705 and 408,878,862,661,720,225; h=19: 1,481,642,865,196,930,225, 35,080,021,550,129,911,265, 756,442,463,154,790,345; h=22: 8,981,232,589,687,854,145; h=23: 510,544,220,454,322,625 and 593,401,504,714,266,305; h=24: 16,287,271,269,258,457 and 44,019,119,407,821,337. Corrected total at h in {4..24}: 87 (all 72 published witnesses remain; additions only; per-band minima unchanged). ALL K3422 theorems survive: KERNEL-DMIN-EQ existence (witnesses only increase), DMIN-DICHOTOMY at h in {2,3} (both bands had zero unknowns: 4/4 and 5/5 known), DMIN-FINITE (classification unchanged).
- KERNEL-DMIN-EQ-30 (proved, extension): all six new bands h in {25..30} (q0 in {50..60}) have k = 3 witnesses (counts 3, 4, 5, 5, 9, 1). KERNEL-DMIN-EQ is now proved for h in {4..30} (27 bands), minKerD = h exactly at every band. Min witnesses: h=25: 15,320,079,607,232,149; h=26: 534,752,428,601; h=27: 207,710,779,585; h=28: 426,260,251,225; h=29: 419,796,447,305; h=30: 2,812,222,411,220,639,433,601. The subcase is empty at every h in {2..30}. h >= 31 remains OPEN.
relations:
- type: depends_on
  target: K3422
  note: 分類コード（K_m 全因数対列挙）をそのまま使用し h ∈ {25..30} に適用。K3422 の k3 名簿（有限データ）を訂正するが、K3422 の定理（全称主張）はすべて存続
- type: related
  target: K3423
  note: FAM-NEC の機械検証は全 485 候補（訂正後の k3 witness 15 個を含む）に対して実施済みなので、K3423 の定理は名簿訂正の影響を受けない。FAM-K3-TABLE の「72」は 87 が正しい
- type: related
  target: K3419
  note: KERNEL-DMIN（D ≥ h）と合わせ minKerD = h が h ∈ {4..30} の 27 帯でちょうど成立
- type: related
  target: K3418
  note: 表現列挙は K3418 の M = (t²+h²)(b²+h²) 族構造（K3423 で必要性も確定）と同じガウス整数の枠組み
artifacts:
- path: research/experiments/k8k10-fastclass-1230z-20261226/README.md
  role: experiment-report
  note: FAST-CLASS の算法・名簿訂正表・h ∈ {25..30} witness 表・検証 4 種・エピステミック区分
- path: research/experiments/k8k10-fastclass-1230z-20261226/scripts/fastclass.js
  role: verification
  note: 検証器（regress/bands/cert・BigInt・決定的 Pollard rho・Hermite–Serret）
- path: research/experiments/k8k10-fastclass-1230z-20261226/outputs/fc-regress-2-12.json
  role: data
  note: 回帰 h=2..12（既知全件一致・unknown 解決）
- path: research/experiments/k8k10-fastclass-1230z-20261226/outputs/fc-regress-13-24.json
  role: data
  note: 回帰 h=13..24（177 既知一致・190 unknown 解決）
- path: research/experiments/k8k10-fastclass-1230z-20261226/outputs/fc-bands-2-24.json
  role: data
  note: 訂正済み k3 名簿（h=2..24・全リストつき）
- path: research/experiments/k8k10-fastclass-1230z-20261226/outputs/fc-bands-25-30.json
  role: data
  note: 新帯域 h=25..30 の分類と k3 witness
- path: research/experiments/k8k10-fastclass-1230z-20261226/outputs/fc-cert-12-24.json
  role: data
  note: k3 witness 75 個の証明書（素因数分解・表現リスト・三点点組）
- path: research/experiments/k8k10-fastclass-1230z-20261226/outputs/fc-cert-25-30.json
  role: data
  note: k3 witness 27 個の証明書
- path: research/experiments/k8k10-fastclass-1230z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: FAST-CLASS は厳密算法（表現完全性は Z[i] の一意分解による標準定理・273/273 回帰は独立確認）。K3-ROSTER-CORRECTION は K3422 の有限データの訂正（K3422 の全称定理は存続・h ∈ {2,3} の非存在は unknown なしなので影響なし）。KERNEL-DMIN-EQ-30 は完全列挙 witness による全称的存在証明（分類は K3422 と同一コード・bf 1e9 一貫性検査済み・h=25..30 で数値安全性確認済み）。82 witness は元の y-走査で独立確認、20 witness（M 最大 ~3.5e19）は表現リスト証明書が根拠。h ≥ 31 は OPEN。11×11 空盤は UNKNOWN 不変・verdicts 不消費（repo checkout なし・慣例開示）
evidence: FAST-CLASS 算法（Z[i] 表現全列挙）+ 回帰 273/273 完全一致 + 212 unknown 解決 + k3 witness 102 個の証明書（全 nInClass=3）+ 82 個の独立 y-走査確認（0 不一致）+ bf 1e9 が h=25..30 で 0 件（分類予言と一致）+ 決定性
---

# K3424: FAST-CLASS による K3422 名簿訂正と KERNEL-DMIN-EQ の h ∈ {25..30} 拡大

## 概要

K3422 の classSize は y-全走査（SCAN_CAP = 5×10⁶）で計算したため、
M > (2h·5×10⁶)² の候補 212 個（h ∈ {2..24}）が unknown となり、
k3 witness の帯ごと名簿が過小計数になっていた。ガウス整数の
2 乗和表現全列挙による FAST-CLASS を実装し、

1. 既知 classSize 273 個と完全一致（0 不一致）を確認の上、
2. **15 個の追加 k3 witness** を発見（h ∈ {12..24}・訂正後 h ∈ {4..24}
   で計 87 個・公表済み witness は全て残存・各帯の最小値は不変）、
3. h ∈ {25..30} の 6 新帯域に分類を拡大し、**全帯で k3 witness を発見**
   （KERNEL-DMIN-EQ は h ∈ {4..30} の 27 帯で証明済み）。

K3422 の定理（DMIN-FINITE・KERNEL-DMIN-EQ の存在・DMIN-DICHOTOMY）
はすべて存続する。h ∈ {2,3} の非存在は影響を受けない（両帯は
unknown なし・4/4・5/5 既知）。

## FAST-CLASS の算法

classSize(M, h, kx) = #{(o,y) : o² + (2hy)² = M・o ≥ 1・y ≥ 1・
o ≡ ±kx (mod 2h)}。M を素因数分解し（決定的 Pollard rho）、
1 mod 4 素因数の表現を Hermite–Serret 法で求め、共役指数ベクトルを
全列挙してすべての本質的表現 (|Re z|, |Im z|) を列挙、
b ≡ 0 (mod 2h) の向きを数える。表現リストの完全性は Z[i] の
一意分解による標準定理。計算量は O(素因数分解 + ∏(e_i+1)) で、
M ~ 10²⁶ まで処理可能。

## 検証

1. 回帰: 既知 273 個と完全一致（h=2..24・0 不一致）。
2. 証明書: k3 witness 102 個（h ∈ {12..30}）すべてでクラス表現が
   ちょうど 3（nInClass=3）・素因数分解と表現リストつき。
3. 独立確認: スキャン可能な 82 個を元の y-走査で再計算し全件 k=3。
4. bf 一貫性: h=25..30・M ≤ 10⁹ で kernel D=h は 0 件（分類の予言どおり）。
   h ≤ 30 で K_m ≤ ~2.5×10¹⁰・A_q ≤ ~1.1×10¹³ は Number 安全範囲内。

## 未解決（次課題）

- h ≥ 31 への拡張（h=30 の分類は ~2 分・h=31..35 は試除コスト増大）。
- (u,v) 座標での k=3 条件の特徴付け（K3423 からの継続課題。
  証明書の素因数分解データが入力になる）。
- KERNEL-DMIN-EQ の一般 h 構成的証明（現在 27 帯で証明済み・
  反例帯は h ∈ {4..30} に存在せず）。
