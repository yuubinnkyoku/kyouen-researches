---
id: K3338
title: "K63-ITYPE-CENSUS（有限計算）: I型を含む M ≤ 2×10⁶（121,375 個・奇数・3∤M・素因数すべて ≡ 1 mod 4）の q0=6 センサス。k は全 M で両 w0x で等しい。k=3 は 961 クラスで、型パターン集計は K3337 C1 と完全整合（奇数指数 D 素数は常に偶数個・C1 族は ∏(e+1)=12・非 C1 族は D:4 R1:1 / D:4 Ri:1）。Dx=3 は 19 クラスで**すべて 25 | M**（5²·q·r 16 件・5⁴·q 2 件・5⁵·q 1 件）・Dy=0 は 18/19。kernel (−3,3,0)@q0=6 を実現する k=3 クラスは存在せず（z=−3 は 128605 で (Dx,Dy)=(24,0)、562105 で (0,46) と、z=−3 自体に障壁はなく Dx=3 との同時達成に障壁がある）"
kind: computation
status: computed
topics:
- rational-center
- class-invariant
- number-theory
- sum-of-two-squares
- goodness
- census
aliases:
- K63-ITYPE-CENSUS (computed, M <= 2*10^6): complete census of all 121,375 I-type-containing M (odd, 3∤M, all prime factors ≡ 1 mod 4, at least one p ≡ 5 mod 12) at q0=6, both w0x ∈ {1,5}, by direct point enumeration. k is w0x-independent in every single M (kUnequal = 0). k distribution: 0:85,857 / 1:23,249 / 2:10,119 / 3:961 / 4:1,052 / 5:21 / 6:108 / 7:1 / 8:7. k=3 type tally (top): D:2 D:1 D:1 (559), D:1 R1:2 D:1 (106), D:1 D:2 D:1 (96), R1:2 D:1 D:1 (70), D:4 R1:1 (28), D:5 D:1 (28), D:4 Ri:1 (23), D:1 D:1 D:2 (18), D:1 D:1 R1:2 (11), D:1 D:1 Ri:2 (6), D:2 R1:2 R1:1 (5), D:4 D:2 (4), D:6 R1:1 (2), D:2 R1:2 Ri:1 (4), R1:2 D:2 R1:1 (1) - every pattern has an EVEN number of odd-exponent D primes (K3337 C1). Dx=3: 19 classes, ALL with 25 | M: 12325 (z=-4), 53125 (z=-15), 54325 (z=-28), 181525 (z=-23), 270625 (z=-40), 308725 (z=-44), 372325 (z=-124), 515425 (z=-52), 533125 (z=-47), 547825 (z=-33), 577825 (z=+21), 739825 (z=-84), 828325 (z=-39), 1087825 (z=-68), 1453525 (z=-76), 1562725 (z=-51), 1795825 (z=+37), 1960225 (z=+154, the only Dy≠0: Dy=38), 1962325 (z=-71). No other D-prime square (e.g. 17^2) appears in any Dx=3 class. The q0=6 kernel (z,Dx,Dy) = (-3,3,0) is NOT realized by any k=3 class ≤ 2*10^6; z=-3 occurs twice but with (Dx,Dy) = (24,0) at 128605 = 5*17^2*89 and (0,46) at 562105 = 5*17^2*389, so z=-3 itself has no mod-3 obstruction - the obstruction is its simultaneous achievement with Dx=3.
- K63-ITYPE-DX3-25DIVIDES (observed, not proved): every one of the 19 Dx=3 classes has 25 | M. Conjectured mechanism (unproved): the A-gap-18 pair needs small-coordinate points, and p=5 (pi = 1+2i) is the smallest I-type prime; 53 dominates the q*r slots (7/16).
relations:
- type: depends_on
  target: K3332
  note: goodness・クラス点の定義枠組みを継承
- type: depends_on
  target: K3320
  note: k・Dx・Dy・z・kernel 形の定義を継承
- type: related
  target: K3337
  note: k=3 型パターン集計は C1（奇数指数 D 素数は偶数個・C1 族 ∏(e+1)=12）の実証例
- type: related
  target: K3335
  note: R型排除完了後の残課題「I型 k=3 での (−3,3,0)@q0=6 実現可能性」への実証マップ。M ≤ 2×10⁶ では kernel 非実現・Dx=3 は 25|M 型のみ
- type: related
  target: K3340
  note: 本項目の観察「Dx=3 ⟹ 25|M」の全称読みは K3340 で反証（M ≤ 10⁸ で12反例・うち9件は v₅=0）。M ≤ 2×10⁶ での観察（19件すべて 25|M）自体は正しいまま
artifacts:
- path: research/experiments/k63itype-0521z-20261226/README.md
  role: experiment-report
  note: センサス設計・全統計・Dx=3 の 19 クラス・z=−3 の 2 クラスの全文書
- path: research/experiments/k63itype-0521z-20261226/scripts/k63itype.js
  role: computation
  note: センサス本体（全ノルム M 要素列挙・両 w0x・k=3 形状解析・陽性対照）
- path: research/experiments/k63itype-0521z-20261226/outputs/k63itype-census-2000000.json
  role: data
  note: M ≤ 2×10⁶ センサス全文（121,375 個・k=3 の 961 エントリに fac・types・sh1/sh5）
- path: research/experiments/k63itype-0521z-20261226/outputs/k63itype-census-200000.json
  role: data
  note: M ≤ 2×10⁵（12,975 個・k=3 は 83）のスケール対照
- path: research/experiments/k63itype-0521z-20261226/outputs/k63itype-control.json
  role: data
  note: 陽性対照（M=12325 → k=3・Dx=3・z=−4・gaps=[3,24]/[24,3]、M=116365 → k=3、allPass）
scope: 有限計算（M ≤ 2×10⁶・q0=6・w0x ∈ {1,5}・直接点列挙・決定的）。全称ではない: Dx=3 ⟹ 25|M と kernel (−3,3,0) の I型非実現は M ≤ 2×10⁶ での観察であり、証明でも反例の不在証明でもない。次の調査指示: Dx=3 の 25|M 構造の証明（5 = 1²+2² の小ささが A-gap 18 を可能にする機構の形式化）、非 C1 族の Dx=3（5⁴·q 型・270625/533125 が実例）の一般化、z=−3 と Dx=3 の同時達成の不可能性。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 完全列挙（I型を含む M ≤ 2×10⁶ の 121,375 個すべて・ノルム M 要素の全列挙による直接点計数・両 w0x）+ 陽性対照（M=12325 が既知の (27,28,3,0,−4) を正確再現）+ K3336/K3337 の独立公式（タプル数え上げ・指標閉形式）が同じ k 分布を再現。stdlib のみ・決定的
---

# K3338: K63-ITYPE-CENSUS（I型 k=3 センサス M ≤ 2×10⁶）

## 問い

K3335 で R型側の (−3,3,0)@q0=6 排除が完了し、残るは I型側。
I型を含む M の k=3 クラスがどの M 形式で現れ、どのクラスが
Dx=3 を取るかの実証マップを作る。

## 結果〔有限計算・決定的〕

- 対象: M ≤ 2×10⁶・奇数・3∤M・素因数すべて ≡ 1 (mod 4)・
  I型素数（≡ 5 mod 12）を 1 個以上含む。**121,375 個**。
- k は全 M で両 w0x で等しい（kUnequal = 0）。
  k 分布: 0: 85,857 / 1: 23,249 / 2: 10,119 / 3: 961 / 4: 1,052 /
  5: 21 / 6: 108 / 7: 1 / 8: 7。
- k=3 は 961 クラス。型パターン上位は
  D:2 D:1 D:1 (559)、D:1 R1:2 D:1 (106)、D:1 D:2 D:1 (96)、
  R1:2 D:1 D:1 (70)、D:4 R1:1 (28)、D:5 D:1 (28)、D:4 Ri:1 (23)、
  D:1 D:1 D:2 (18)。**すべてのパターンで奇数指数の D 素数は偶数個**
  （K3337 C1 の実証）。C1 族は ∏(e+1)=12、D:4 R1:1 / D:4 Ri:1 は
  非 C1 族（例: 23125 = 5⁴·37 は G=6 → k=3）。
- **Dx=3 は 19 クラス、すべて 25 | M**:
  5²·q·r 型 16 件（q, r ∈ {17,29,41,53,89,101,...}・53 が 7/16 を占める）、
  5⁴·q 型 2 件（270625 = 5⁴·433・533125 = 5⁴·853）、
  5⁵·q 型 1 件（53125 = 5⁵·17）。
  Dy=0 は 18/19（唯一の例外 1960225 = 5²·89·881 は Dy=38）。
  z ∈ {−4,−15,−28,−23,−40,−44,−124,−52,−47,−33,+21,−84,−39,−68,
  −76,−51,+37,+154,−71}。17² 等の他の D 素数の平方を含む
  クラスは一度も Dx=3 を取らない。
- **kernel (−3,3,0)@q0=6 は非実現**（M ≤ 2×10⁶ の k=3 クラスに存在しない）。
  z=−3 は 2 件存在: 128605 = 5·17²·89（(Dx,Dy) = (24,0)・gaps=[24,81]）、
  562105 = 5·17²·389（(0,46)・gaps=[15,156]）。つまり z=−3 自体には
  mod 3 障壁はなく、障壁は Dx=3 との同時達成にある。

## 解釈（観察・未証明）

Dx=3 が常に 25 | M を伴う観察は、A-gap 18 のペアが小座標の点を
必要とし、5 = 1²+2²（π = 1+2i）が最小の I型素数である機構を
示唆する。z=−3 の 2 例はいずれも 5·17²·q 型で Dx≠3 であり、
(−3,3,0) の I型排除は「z=−3 と Dx=3 の同時達成」の不可能性として
定式化するのが次の攻撃対象。

## エピステミック状態

有限計算（決定的・完全列挙）。Dx=3 ⟹ 25|M と kernel 非実現は
M ≤ 2×10⁶ の観察であり全称ではない。k 分布・型集計は
K3336/K3337 の独立公式でも再現済み。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
