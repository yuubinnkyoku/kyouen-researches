---
id: K3419
title: "KERNEL-DMIN（全称・初等証明: q0=2h の kernel 側は D ≥ h・EQ-GAP2-GEN の系）+ HIGHBAND-CENSUS（q0∈{12,14,16,18,20,22,24}・M≤10⁹・2,190,868 k3クラス）+ KERNEL-DMIN-SHARP（minKerD=h が h∈{6..12} の全7帯で達成・全 witness が GAP-FAM 族インスタンスで形状 (−h,h,0)・D=−z=h。h∈{4,5} を含めると h∈{4..12} の9帯で sharp。h∈{13..24} は K3422 で証明済み）+ EQ-LEQ5-GEN の機械確認（高帯域 kernel D≤5 は 0 件）+ KERNEL-DMIN-EQ（K3422 で h∈{4..24} が証明済み・KERNEL-Q6-D4 は K3421 で全称証明済み・(−3,3,0)@6 不可能）"
kind: computation
status: computed
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
- conjecture
aliases:
- KERNEL-DMIN (proved, universal, elementary): at q0 = 2h every kernel-side (Dx > 0) k = 3 class has D >= h. Proof: D = |X - T| + Dx + Dy >= Dx (Dabs identity, |X-T| >= 0, Dy >= 0) and Dx >= h by EQ-GAP2-GEN (K3418: Dx = 0 mod h, kernel Dx > 0). At q0 = 4 this gives D >= 2, weaker than K3405 KERNEL-Q4-D6; the value is the general band lower bound plus its sharpness.
- HIGHBAND-CENSUS (finite computation): focused census of all M <= 10^9 at q0 in {12, 14, 16, 18, 20, 22, 24} (h in {6..12}), 2,190,868 k=3 classes (q0=12: 453,750, 14: 577,114, 16: 548,908, 18: 207,066, 20: 117,380, 22: 203,164, 24: 83,486). Results: minD = minKerD = h at ALL 7 bands (the global minimum D is kernel-side; endpoint D <= 5 is 0 at all 7 bands); kernel D <= 5 is 0 at all 7 bands (machine confirmation of K3418 EQ-LEQ5-GEN: no kernel D <= 5 at q0 >= 12); idfail = xgapFail = modFail = 0 over all 2,190,868 classes (EQ-GAP2-GEN and EQ-MOD2Q0 cross-validated at 7 new bands); kernel D <= 15 roster: 176 classes, ALL with Dy = 0 and Dx = 0 mod h (same pattern as the low bands in K3418).
- KERNEL-DMIN-SHARP (witness-proved existence, finite): minKerD = h is ACHIEVED at every h in {6..12}: M = 83,190,025 @q0=12 shape (-6,6,0) D=6, M = 210,983,425 @14 (-7,7,0) D=7, M = 42,079,297 @16 (-8,8,0) D=8, M = 12,855,961 @18 (-9,9,0) D=9, M = 9,965,009 @20 (-10,10,0) D=10, M = 3,985,865 @22 (-11,11,0) D=11, M = 126,926,785 @24 (-12,12,0) D=12; each x 2 mirror classes. All witnesses are GAP-FAM family instances M = (t^2+h^2)(b^2+h^2) with (t,b) = (13,637), (36,396), (25,247), (50,70), (33,91), (18,94), (49,223) respectively, with D = -z = Dx = h, Dy = 0. Combined with K3418's h=4 (M=166225) and h=5 (M=331409) witnesses, minKerD = h holds for ALL h in {4,...,12} (9 bands, M <= 10^9): the KERNEL-DMIN bound is sharp for h >= 4 in the census range. In contrast h = 2 (q0=4) has minKerD = 11 and h = 3 (q0=6) has minKerD = 4: the D = h shapes (-2,2,0)@4 and (-3,3,0)@6 (K3328 D <= 3 open-core kernel forms) are unrealized up to M = 10^9 (50x extension of the K3341 2e7 census).
- KERNEL-DMIN-EQ (PROVED for h in {4..24} in K3422, universal existence): for every h in {4..24} there exists a kernel-side k = 3 class with D = h (complete (−h,h,0) enumeration witnesses, no M cap; new bands h in {13..24}, min witnesses from M = 28,600,741 @h=15 to 488,975,494,657 @h=18). Combined with KERNEL-DMIN: minKerD = h EXACTLY at all 21 bands h in {4..24}; NOT sharp at h in {2,3} (universal non-existence, K3422 DMIN-DICHOTOMY). h >= 25 remains OPEN.
- KERNEL-Q6-D4 (PROVED in K3421, universal): every q0 = 6 kernel-side k = 3 class has D >= 4, i.e. the open-core shape (-3,3,0) with D = 3 is impossible at q0 = 6 (any M). Conjectured here on the evidence of 0 realizations among 1,049,154 k=3 classes at M <= 10^9 (K3418 census); proved in K3421 by the R1-R7 reduction to three difference-of-squares equations with exactly 5 candidate triples, all of class size k >= 4. Strengthens KERNEL-DMIN (D >= 3) at q0 = 6, sharply (minKerD = 4 achieved).
relations:
- type: depends_on
  target: K3418
  note: EQ-GAP2-GEN が KERNEL-DMIN の前提（Dx ≡ 0 mod h）。census プログラム・GAP-FAM 族 fit・低帯域 witness（h=4,5）は K3418 キットと同一
- type: related
  target: K3405
  note: q0=4 では KERNEL-Q4-D6（D ≥ 6）が KERNEL-DMIN（D ≥ 2）より強い。帯固有の改善と一般下界の関係
- type: related
  target: K3411
  note: KERNEL-Q4-D11 予想の有限側を M ≤ 10⁹ に強化（q0=4 kernel D ∈ {2..10} は 0 件）。D=11 witness M=6929 と D=13 M=2873 は K3418 census と同一
- type: related
  target: K3328
  note: D ≤ 3 open core の kernel 形（(−2,2,0),(−1,2,0),(−1,2,1)@4・(−3,3,0)@6）が M ≤ 10⁹ で不実現（2e7 → 1e9 延長）
- type: related
  target: K3341
  note: 2e7 census を高帯域に拡張。決定性・回帰手法は同一
- type: related
  target: K3421
  note: 予想 KERNEL-Q6-D4 は K3421 で全称証明（平方差帰着 R1–R7・候補 5 組はすべて k ≥ 4）。本 item の conjecture 行は proved に更新済み
- type: related
  target: K3422
  note: 予想 KERNEL-DMIN-EQ は K3422 で h∈{4..24} が解決（(−h,h,0) 帯ごと完全分類 DMIN-FINITE・全 21 帯で k3 witness 存在・h∈{2,3} は全称非存在 DMIN-DICHOTOMY）。本 item の conjecture 行は proved に更新済み。h ≥ 25 は OPEN
artifacts:
- path: research/experiments/k8k10-hb-0905z-20261226/README.md
  role: experiment-report
  note: KERNEL-DMIN 証明・高帯域 census 表・sharpness witness 表・予想・エピステミック区分
- path: research/experiments/k8k10-hb-0905z-20261226/scripts/k8k10.js
  role: verification
  note: K3418 キットと同一スクリプト + q0 リスト CLI パラメータ（デフォルト動作不変）・決定的
- path: research/experiments/k8k10-hb-0905z-20261226/outputs/k8k10-census.json
  role: data
  note: 高帯域 1e9 census（7 band の per-Q0 集計・kernel D≤15 名簿 176・全 law 検査 0 違反）
- path: research/experiments/k8k10-hb-0905z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
scope: KERNEL-DMIN は手証明（全称・初等・K3418 の系）。HIGHBAND-CENSUS・KERNEL-DMIN-SHARP は有限計算（M ≤ 10⁹・witness は存在命題として証明済み）。KERNEL-DMIN-EQ は K3422 で h∈{4..24} が証明済み（残る h ≥ 25 は外挿なし・OPEN）。KERNEL-Q4-D11 強化は全称主張しない（予想 KERNEL-Q6-D4 は K3421 で全称証明済み）。決定性は別 cwd 再実行で byte-identical（elapsedSec 除外）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明 1 本（KERNEL-DMIN）+ 高帯域 1e9 census（2,190,868 k=3 クラス・minD=minKerD=h が 7 帯で一致・kernel D≤5 は 0 件・全 law 検査 0 違反）+ minKerD=h witness 7 本（全 GAP-FAM 族内・D=−z=Dx=h）+ 決定性（byte-identical）
---

# K3419: 高帯域 census と KERNEL-DMIN の sharpness

## 概要

K3418 で確立した EQ-GAP2-GEN（q0 = 2h 原始類の x-gap は h の倍数）
から kernel 側の一般下界 D ≥ h（KERNEL-DMIN）が即座に従う。
この下界の sharpness を高帯域 q0 ∈ {12,…,24} で調べたところ、
**minKerD = h が全 7 帯で達成され、全 witness が GAP-FAM 族
インスタンス**（M = (t²+h²)(b²+h²)・形状 (−h,h,0)・D = −z = h）
だった。h ∈ {4,5} の低帯域 witness（K3418）と合わせ、
minKerD = h は h ∈ {4,…,12} の 9 帯で成立する。

一方 h = 2, 3 では D = h は達成されない（minKerD = 11, 4）。
D = h の形状は K3328 の D ≤ 3 open core kernel 形
（(−2,2,0)@4・(−3,3,0)@6）と一致し、M ≤ 10⁹ で不実現
（(−3,3,0)@6 の全称不可能性は K3421 で確定済み）。

## KERNEL-DMIN の証明

D = |X−T| + Dx + Dy ≥ Dx（Dabs 恒等式・非負項）で、
EQ-GAP2-GEN より kernel 側 Dx ≥ h。∎

## 高帯域データ（M ≤ 10⁹）

| q0 | h | k3 | minD = minKerD | kernel D≤5 | D≤15 名簿 |
|----|---|------------|---------------|-----------|-----------|
| 12 | 6 | 453,750 | 6 | 0 | 12 |
| 14 | 7 | 577,114 | 7 | 0 | 44 |
| 16 | 8 | 548,908 | 8 | 0 | 42 |
| 18 | 9 | 207,066 | 9 | 0 | 18 |
| 20 | 10 | 117,380 | 10 | 0 | 22 |
| 22 | 11 | 203,164 | 11 | 0 | 16 |
| 24 | 12 | 83,486 | 12 | 0 | 22 |

全 176 の kernel D ≤ 15 クラスが Dy = 0・Dx ≡ 0 (mod h)。
全 law 検査（id/xgap/mod）0 違反。

## 未解決（次課題）

- KERNEL-DMIN-EQ: K3422 で h∈{4..24} を解決（(−h,h,0) 完全分類・
  全 21 帯で k3 witness 存在・h∈{2,3} は全称非存在）。残りは
  h ≥ 25（または一般構成）。
- KERNEL-Q6-D4（(−3,3,0)@6 の不可能性）: K3421 で全称証明（帰着 R1–R7 + 平方差有限列挙・候補 5 組はすべて k ≥ 4）。
- 高帯域 kernel D ≤ 15 名簿の M 因数分解パターンの理論化。
