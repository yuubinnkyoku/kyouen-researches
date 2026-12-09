---
id: K1942
title: "(3,3,m) 安定化の確定: s(3,3,m) = 27 ∀ m ≥ 20（明示27点証人・独立2経路検証）+ 型別列予算定理（役割ペア法・全称）: 極大安全集合の列石数 k_i に対し m − k_i ≤ B(i,k,m)、型(e)は構造ごと perPair[軌道][役割]·k_a·k_b 上界（m非依存・zeroJは4次根≤4で全称・Faltings不要）。系: m ≥ 663 で全極大安全集合が列満杯（T_scan=663・T_quartic=777・被覆機械確認）で K1939 の 4603 を7.0倍改善。真の安定化長 m* ∈ [6,20]（実測 s(3,3,2..5)=6,7,8,9・H=19 はヒューリスティック失敗）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 3d-box, maximal-safety, stabilization-length, budget-theorem, explicit-witness, construction, local-search, 33m]
aliases: [33m s27 stabilization m20, safe27 witness height 19, column budget theorem 33m, role-pair bound, per-pair structure bound, T scan 663, T quartic 777, zeroJ quartic root bound]
relations:
- type: depends_on
  target: K1936
  note: 型(e)の15軌道×D4構造表・5型分類・zeroJ多項式P4・zeroK正定値はK1936の成果をそのまま使用。分類器とBigInt幾何エンジンの二重検証もK1936スタックと同一構成
- type: related
  target: K1939
  note: 汎用列予算定理の(3,3,m)型別版。K1939は型分類不要の汎用閾値4603、本項目はK1936型分類をフル使用した型別予算で663に改善。証人により s=27 の成立範囲は更に m≥20 まで拡大（K1939の系 s(3,3,m)=27 ∀m≥4603 は本項目で全面的に置き換え）
- type: related
  target: K1938
  note: Q(3,3,m) の閉形式・ペル成分の解数増大（K1938）が型(e)の解族構造の基盤。本項目の役割ペア法は解数に依存しない上界を与え、ペル増大を閾値問題から除去
- type: related
  target: K1931
  note: (2,2,m)列構成予算定理の(3,3,m)対応物。役割ペア法はK1931の型別計数の一般化技法
- type: related
  target: K1940
  note: (2,2,m)レーンの s(2,2,m)=9,9,10,10 (m=11..14) 完全探索と対照的: (3,3,m)は証人+容量で全称確定、(2,2,m)は小mの精确値が主戦場
artifacts:
- path: research/experiments/33m-column-budget-20261209/scripts/sbound_33m.js
  role: code
  note: 型別予算定理の機械検証一式（V0分類器vs幾何・V1陽性6144件・V2/V3違反0・V4両閾値・V5 f表全262144構成・V6 zeroJ走査・V7ペル照合）。ALL_CHECKS_PASS
- path: research/experiments/33m-column-budget-20261209/scripts/safe27_construct.js
  role: code
  note: 27点列満杯安全配置の局所探索（5型高速違反カウンタ）+独立2経路最終検証（分類器・BigInt幾何・17550組・不一致0）
- path: research/experiments/33m-column-budget-20261209/output/sbound_33m.log
  role: data
  note: V0〜V7全結果。T_scan=663・T_quartic=777・f表・内訳
- path: research/experiments/33m-column-budget-20261209/output/safe27_construct.log
  role: data
  note: H=6..21探索履歴・H=20(H=19)証人・2経路検証0違反
- path: research/experiments/33m-column-budget-20261209/README.md
  role: doc
  note: 証人表・検証スタック・証明と有限計算の区別・MANIFEST-sha256
scope: >-
  曲線4点ゲーム（q相異点の共円または共線が禁止）の3D箱 B(3,3,m) =
  {0,1,2}²×{0..m−1}（9縦列・容量27）における安定化の確定。
  (1) 明示27点証人（高さ≤19）+ 容量上界27（紙証明）により
  s(3,3,m)=27 ∀m≥20（全称・構成的）。(2) 型別列予算定理（役割ペア法・
  紙証明+機械検証）により m≥663 で全極大安全集合が列満杯（構造定理・
  K1939汎用4603の7倍改善）。(3) 未解決: 6≤m≤19 の s(3,3,m)。
---

## 主定理1（s(3,3,m) の確定・全称・構成的）

**s(3,3,m) = 27 ∀ m ≥ 20**（容量 = 27）。

- **上界（紙証明）**: 各縦列の石数 ≤ 3（同一列4点は同一縦直線上の4点で禁止）。
  9列なので |S| ≤ 27。
- **下界（明示証人）**: 以下の27点配置 S* は安全（下表・高さは全て [0,19]）。
  m ≥ 20 なら S* ⊆ B(3,3,m) なので s ≥ 27。

| 列(x,y) | 高さ |
|---|---|
| (0,0) | 9, 10, 15 |
| (0,1) | 0, 2, 7 |
| (0,2) | 10, 13, 17 |
| (1,0) | 9, 12, 19 |
| (1,1) | 16, 17, 19 |
| (1,2) | 1, 2, 14 |
| (2,0) | 3, 8, 14 |
| (2,1) | 4, 10, 16 |
| (2,2) | 0, 6, 12 |

検証: 全 C(27,4)=17550 組について (a) K1936 5型分類器（整数述語）
(b) BigInt 幾何エンジン（3点円Cramer+共面性・有理数厳密比較）の独立2経路で
違反 0・経路間不一致 0 を機械確認（safe27_construct.log）。

## 主定理2（型別列予算定理・全称・紙証明）

B(3,3,m) の極大安全集合 S（列石数 k_i・K1936型(a)で各 k_i ≤ 3）に対し、
k_i ≤ 2 の各列 i で

**m − k_i ≤ B(i,k,m) = k_i·Σ_{j≠i}C(k_j,2) + k_i·Σ_{L∋i}k_{j1}k_{j2}
+ 2·Σ_{L∋i}[C(k_{j1},2)k_{j2}+C(k_{j2},2)k_{j1}] + Σ_{構造∋i} structBound**

（L は i を通る xy 直線8本中の3点線・構造は K1936 の15軌道×D4×4役割）。

**役割ペア法（本定理の核・新技法）**: 型(e)の構造（p の役割 r）では
石2つの高さペアが自由差分を決める（role1: b−c、role2: c、role3/4: b）。
条件 Q=0 は残り変数の高々 perPair 次多項式:

| 軌道 | role1 | role2 | role3/4 |
|---|---|---|---|
| tiltA・linH (b²+2bc+1) | 2 | 2 | 1 |
| tiltB・linI (bc+1) | 2 | 1 | 1 |
| linG (c²−4bc+3b²+1) | 1 | 2 | 2 |
| numC・numD・numF（ペル型） | 2 | 2 | 2 |
| zeroJ (P4'・4次) | 4 | 4 | 4 |

よって構造1個のブロック数 ≤ **perPair·k_a·k_b**（解の個数に依存しない
m 非依存上界・全称）。ペル解の増大（K1938）が閾値を押し上げる問題を
完全に除去。zeroJ は4次根 ≤ 4 で全称処理（Faltings・走査不要）。
numE は c=b 族（k[ps]）と c=3b 族（minpairprod）で ≤ 12、bc0 は
k[pb]+k[pc] ≤ 6、zeroK は P4>0（K1936）で 0。

**系1**: 単調性（B は各 k_j で非減少）から閾値は単一欠損構成で支配的。
機械計算で **T_scan = 663**（zeroJ=0・m≤1001 で走査厳密）・
**T_quartic = 777**（zeroJ=4次上界・全称）。[663,1001] ∪ [777,∞) = [663,∞)。
**∀ m ≥ 663: 全極大安全集合は列満杯（Σ=27）**。K1939 の 4603 を 7.0 倍改善。
（証人により s=27 の値としては m≥20 が最強だが、本定理は
「全極大安全集合が列満杯」という構造主張として独立に成立。）

**系2（f表・較正）**: 予算可能構成の最小 Σ を f(m) とすると
f(2..5) = 2,2,2,2 ≤ 実測 s = 6,7,8,9 ✓（全262144構成走査）。
f(500)=26・f(698)=27。

## 未解決

- **6 ≤ m ≤ 19 の s(3,3,m)**: 実測 s(3,3,2..5)=6,7,8,9。真の安定化長
  m* ∈ [6,20]。H=19 では局所探索（8リスタート×3500歩）で証人未発見
  （ヒューリスティックな失敗であり s(3,3,19)<27 の証明ではない）。
  次課題: m=6..19 の完全探索（SAT/ILP・対称性除去）または s<27 の証明。
- 予算定理の閾値 663 と証人閾値 20 のギャップ: m ∈ [20,662] では
  「s=27 だが極大≠列満杯の配置が存在しうる」かどうか未解決。

## 証明と有限計算の区別

- 定理1の上界・定理2の本体（計数・役割ペア法・単調性・4次根上界）は紙証明。
- 定理1の下界は明示対象の有限全検査（17550組・2経路）。定理2のzeroJ走査
  （|k|,|c|≤1000・0解）は有限計算で m≤1001 のみで使用。
- 探索の失敗（H=19）はいかなる主張にも使わない。
