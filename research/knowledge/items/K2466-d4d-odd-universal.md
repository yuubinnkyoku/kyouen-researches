---
id: K2466
title: "D4d族奇数mの全称決定 (D4D-ALLM): Theorem H『Hadamard変換 T(x)=Hx/2（H=4次Hadamard）が等長・対合で T(L'_m)=D4+(2/m)Ze_1』を確定し、Theorem O『奇数m≥3で rel(L'_m)=26閉形式（T座標）{±(2/m)e_1}∪{±(e_i±e_j)}∪{±((σ/m)e_1+τe_j)}・rho²=3/4+1/(4m²)・minNorm²=4/m²』を2Λコセット16類のm非依存config解析（zero+strict13+tied2・辞書式補題9>4・窓int≤3完備性3+4/9<4）+隅demihypercube on-set（下界）+26半空間max恒等式2レジーム解析（上界）で全称証明（K2415次課題(a)決着・(b)のrho²部分決着）——統一公式 rho²=3/4+1/lcm(2,m)²（全m≥2）・census偶数m∈{2..28}全14値+奇数m∈{3..19}9値・Hermite交叉検証・121084 checks failures=0"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-ALLM, THEOREM-O-D4D-ODD-UNIVERSAL, THEOREM-H-HADAMARD-CANONICALIZATION, D4D-RHO2-UNIFIED-FORMULA, D4D-CENSUS-EVEN-2-28-ODD-3-19]
relations:
  - {type: proves, target: K2415, note: "次課題(a)『奇数m rel=26の全称証明』を決着（2Λコセット16類のconfig解析で26閉形式の特徴づけ）"}
  - {type: extends, target: K2415, note: "次課題(b)のrho²公式部分を全称決定（下界=隅on-set偶パリティ8頂点・上界=26半空間のmax恒等式2レジーム解析）。t3,t4,t5第二ノルム頂点の全称分類は残置"}
  - {type: verifies, target: K2405, note: "published census pins D4d{2,4,8,16}（ach・f・rho2・rel・胞型）を全一致で再現+偶数m∈{14,18,22,26,28}新規pin・Hermite基底交叉検証"}
  - {type: related, target: K2413, note: "Z4d族との対比: D4d族は偶奇でrho²補正項がちょうど4倍（1/m² vs 1/(4m²)）・統一公式 rho²=3/4+1/lcm(2,m)²"}
artifacts:
  - {path: research/experiments/diag-d4d-allm-1945z-20261215/scripts/diag_d4d_allm.js, role: verifier, note: "kit本体・K2405 census機構verbatim+D4d driver・121084 checks failures=0・3回byte-identical"}
  - {path: research/experiments/diag-d4d-allm-1945z-20261215/output/d4dallm-log.json, role: data, note: "28格子の全censusデータ+CLASSMIN 199/199+HOLE 100/100+UBOUND 199/199サマリ"}
  - {path: research/experiments/diag-d4d-allm-1945z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
  - {path: research/experiments/diag-d4d-allm-1945z-20261215/README.md, role: doc, note: "定理・証明構成・エピステミック開示・検証の詳細"}
---

# D4d族奇数mの全称決定 (D4D-ALLM)

K2415（D4D-ORTH）の次課題(a)「奇数m rel=26の全称証明」を決着し、
(b)のrho²部分を決着する。censusも偶数m∈{2..28}・奇数m∈{3..19}に拡張。
対象は D4d_m := D4 + Z(1/m)δ, δ=(1,1,1,1), m≥2（K2405・K2415と同じ族）。

## 1. Theorem H（Hadamard正準化・手証明+機械検証）

T(x) = Hx/2, H = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]] は
線形等長（HH^T = 4I）かつ対合（H² = 4I）で、T(D4) = D4・
T((1/m)δ) = (2/m)e_1。よって T(L'_m) = D4 + (2/m)Ze_1 =: Λ_m。
census基底（ambient = m·Λ_m）: SB = {2e_1, m·b_1, m·b_2, m·b_3}
（b_1=(1,-1,0,0), b_2=(0,1,-1,0), b_3=(0,0,1,-1)）、det(SB) = -2m³。
偶数m: e_2, e_3, e_4 が (1/m)Z-span{SB} に入り Λ_m は矩形格子
(2/m)Z×Z³ に崩壊。奇数m: Λ_m は (1/m)Z×Z³ の指数2部分格子
（coset不変量 χ = (j+z_2+z_3+z_4) mod 2）。

## 2. Theorem O（奇数m≥3・全称・主成果）

rel(L'_m) = 26閉形式（T座標）:
{±(2/m)e_1} ∪ {±(e_i+e_j), ±(e_i−e_j) : 2≤i<j≤4}
∪ {±((σ/m)e_1+τe_j) : j∈{2,3,4}, σ,τ∈{±1}}、
rho² = 3/4+1/(4m²)・minNorm² = 4/m²。
T座標閉形式は T で K2415 の原始座標閉形式と同型。

### 証明構成（kit内で全恒等式を機械検証）

- **rel**: relevant は 2Λ_m コセット（16類）の厳密最小。各類
  eps∈{0,1}⁴ の最小値は m 非依存の config 解析（Part C2）で全称決定:
  int = (a1−a2)²+(a2−a3)²+a3² と x = 4δ²（δ = a0+m·a1/2 の a0 最適化・
  r = (2·eps_0+m·a1) mod 4 で x∈{0,1,4}）の辞書式最小。
  窓 int≤3 の完備性: 窓内最小 ≤ 3+4/9 < 4。辞書式補題:
  (int_b−int_a)m² ≥ 9 > 4 ≥ x_a−x_b（m≥3）。
  結果: zero 1類 + strict 13類（(A,x) = (0,4)×1, (2,0)×6, (1,1)×6）+
  tied 2類（(3,1)）。strict類の最小点の和集合がちょうど26閉形式。
  数値相互照合（Part C1）: 奇数m∈{3..399}全199値で C1とC2が類別に一致
  + census rel 集合と等号（m∈{3..19}）。
- **rho² 下界**: box隅 x* = (1/(2m),1/2,1/2,1/2) の on-set は偶パリティ
  8頂点（demihypercube）で距離² ちょうど rho²、より近い格子点はない
  （Part D1・奇数m∈{3..201}全100値）。
- **rho² 上界**: 26半空間は max 恒等式 max_{σ,τ}(σu+τv) = |u|+|v| で
  {|x_1| ≤ 1/m, |x_i|+|x_j| ≤ 1, |x_1|/m+|x_j| ≤ c'}（c'=(1+1/m²)/2）
  に束ねられる。WLOG x≥0・a = x_1 ∈ [0,1/m]・cap = c'−a/m の2レジーム:
  cap≥1/2 は M-補題（M²+2(1−M)² ≤ 3/4 on [1/2,5/9]）、cap<1/2 は
  上に凸2次 q(a) = a²+3(c'−a/m)² の頂点 a* = 3c'm/(m²+3) ≥ 1/m による
  区間単調性で max = q(1/(2m)) = rho²（Part D2・m∈{3..399}）。

## 3. 統一公式

rho²(L'_m) = 3/4 + 1/lcm(2,m)²（全 m≥2）。偶数mは Theorem E
（K2415先取・本kitはHadamard経由の独立再導出）・奇数mは Theorem O。

## 4. census拡張とpin

偶数m∈{2..28}全14値（新規pin: 14,18,22,26,28）・奇数m∈{3..19}9値
（新規pin: 15,17,19）全て閉形式と一致。奇数側 f=(56,144,114,26)・
ach=[2,3,4,5,8]・胞型 {5,10,10,5:40, 8,24,32,16:16}。
Hermite基底交叉検証 m∈{2,4,8,3,9} 全OK + 原始座標閉形式 rel 集合等号。
census奇数m∈{21,23,25,27}は xm guard で SKIPPED（onset R2d サイト・
基底非依存）。K2405 published pins D4d{2,4,8,16} 全一致。

## 5. ach規約差の注記

本censusの ach は Voronoi facet 上の最近接点集合サイズ≥2（K2405慣例・
facetは{0,v}で2）。K2415の witnesses {1,2,4,5,8} は bisectorcount基準
（facet=1）。矛盾ではなく規約差（文書統合は次課題）。

## 6. スコープ区別（過大主張なし）

- 全称（手証明+機械検証）: Theorem H/E/O（rel・rho²・minNorm²・
  偶数mのbox構造・奇数mの隅on-set構造）。
- 有限census pinのみ: 奇数mの f・ach・胞型（m∈{3..19}の9値）。
- t3, t4, t5 第二ノルム頂点の全称分類は残置（K2415次課題(b)の残り）。
- kit docstring の暫定番号 K2414 は歴史的（検証チェーン保持のため不変）。
- check.py/build.py は repo checkout なし（fast-lane慣例・開示）。

## 7. 次課題

(a) 奇数mの f・ach・胞型の全称決定（census pin 9値→一般m）
   【→ 決着: K2469（D4D-FACE）。f-vector (56,144,114,26)・Delaunay胞
   {40単体+16交叉多面体}・relint on-setスペクトラム {1,2,3,4,5,8} が
   全奇数m≥3で全称確定（頂点完全性==方向のsweep+tie補題による）】
(b) t3, t4, t5 第二ノルム頂点の全称分類（K2415次課題(b)の残り）
   【→ 決着: K2423（S2・5型56点の全称頂点性・tight {6,6,4,4,4}+rank-4）】
(c) ach規約（facet最近接点サイズ vs bisectorcount）の文書統合
   【→ 寄与: K2469。3規約（重心relint {1,2,3,4,5,8}・真射影 {1,2,3,4}
   （dim≥1・per-m）・K2415混合 {1,2,4,5,8}）が同一kit内で確定し、
   本itemのach [2,3,4,5,8]は重心スペクトラムから1（内部）を除く集合と
   判明（矛盾なし・規約差の説明完了）】
(d) 11×11への構造供給は長期レーン
