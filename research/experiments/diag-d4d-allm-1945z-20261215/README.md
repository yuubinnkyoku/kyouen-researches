# diag-d4d-allm-1945z-20261215 — D4d族の全m一括censusと全称定理 E/H/O (D4D-ALLM)

K2415（D4D-ORTH・同日18:53Z出版）で偶数mの直交分解と奇数mの有限census
（m∈{3..13}）が確定した D4d族 L'_m = D4 + Z(1/m)δ の後続レーン。
Hadamard変換 T(x) = Hx/2（Hは4次Hadamard）による正準化
T(L'_m) = D4 + (2/m)Ze_1 =: Λ_m を軸に、censusを偶数m∈{2..28}全14値・
奇数m∈{3..19}9値に拡張し、奇数mの全称定理（Theorem O）を機械検証付きで
確定した。K2415次課題(a)を決着、(b)のrho²部分を決着（t3〜t5は残置）。

## スコープと結果

RAN 28（偶数14 + 奇数9 + Hermite交叉検証5）・SKIPPED 4（奇数m∈{21,23,25,27}
・xm guard・下記）・checks=121084・failures=0・3回 byte-identical
（run log sha256 2f7c49dd…・JSON sha256 4425e0df…・stderr空・12.6秒/回）。

| クラス | m（走破） | rel | rho² 閉形式 | f | ach | Delaunay胞 |
|---|---|---|---|---|---|---|
| 偶数 | 2,4,6,…,28（全14値） | 8 | 3/4+1/m² | (16,32,24,8) | {2,4,8,16} | 16 hypercube/点 |
| 奇数 | 3,5,…,19（9値） | 26 | 3/4+1/(4m²) | (56,144,114,26) | {2,3,4,5,8} | 40単体+16交叉多面体/点 |

統一公式: rho²(L'_m) = 3/4 + 1/lcm(2,m)²（全 m≥2・偶奇で補正項がちょうど4倍）。

## 主要成果

1. **Theorem H（Hadamard構造・手証明+機械検証）**:
   T(x) = Hx/2, H = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]] は
   線形等長（HH^T = 4I）かつ対合（H² = 4I）で、T(D4) = D4・
   T((1/m)δ) = (2/m)e_1。よって T(L'_m) = D4 + (2/m)Ze_1 =: Λ_m。
   census基底（ambient = m·Λ_m）: SB = {2e_1, m·b_1, m·b_2, m·b_3}
   （b_1=(1,-1,0,0), b_2=(0,1,-1,0), b_3=(0,0,1,-1)）、det(SB) = -2m³。
   偶数m: e_2, e_3, e_4 が (1/m)Z-span{SB} に入り Λ_m は矩形格子
   (2/m)Z×Z³ に崩壊。奇数m: Λ_m は (1/m)Z×Z³ の指数2部分格子
   （coset不変量 χ = (j+z_2+z_3+z_4) mod 2）。
2. **Theorem E（偶数m≥2・全称）**: rel = {±(2/m)e_1, ±e_2, ±e_3, ±e_4}
   （8本）・rho² = 3/4+1/m²・box Voronoi胞・f=(16,32,24,8)・
   ach={2,4,8,16}・Delaunay 16 hypercube/点・minNorm²=4/m²。
   ※K2415が直交分解（同内容の定理E）による全称証明を先取。本kitは
   Hadamard経由の独立再導出（優先権・本流はK2415）。census偶数14値は
   閉形式と全点一致（新規pin: m=14,18,22,26,28）。
3. **Theorem O（奇数m≥3・全称・本成果）**: rel(L'_m) = 26閉形式（T座標）:
   {±(2/m)e_1} ∪ {±(e_i+e_j), ±(e_i−e_j) : 2≤i<j≤4}
   ∪ {±((σ/m)e_1+τe_j) : j∈{2,3,4}, σ,τ∈{±1}}、
   rho² = 3/4+1/(4m²)・minNorm² = 4/m²。
   T座標閉形式は T で K2415 の原始座標閉形式と同型
   （±(2/m)e_1 ↔ ±(1/m)δ・±(e_i±e_j) ↔ 混合符号根 ±(e_i−e_j)・
   ±((σ/m)e_1+τe_j) ↔ ±((m−1)/(2m)δ−(e_i+e_j))型の12本）。

## Theorem O の証明構成（kit内で全恒等式を機械検証）

- **rel（2Λコセット最小の特徴づけ）**: relevant は 2Λ_m コセット（16類）の
  厳密最小。各類 eps∈{0,1}⁴ の最小値は m 非依存の config 解析（Part C2）
  で全称決定: int = (a1−a2)²+(a2−a3)²+a3² と x = 4δ²（δ = a0+m·a1/2 の
  a0 最適化・r = (2·eps_0+m·a1) mod 4 で x∈{0,1,4}）の辞書式最小。
  窓 int≤3 の完備性: 窓内最小 ≤ 3+4/9 < 4 ≤ int≥4 configの値。
  辞書式補題: (int_b−int_a)m² ≥ 9 > 4 ≥ x_a−x_b（m≥3）。
  結果: zero 1類 + strict 13類（(A,x) = (0,4)×1, (2,0)×6, (1,1)×6）+
  tied 2類（(3,1)）。strict類の最小点の和集合がちょうど26閉形式。
  tied類の最小点は8個（±対4組）で relevant から除外される境界ケース。
  数値相互照合（Part C1）: 奇数m∈{3..399}全199値で C1（窓数値最小）と
  C2（config解析）が類別に一致 + census rel 集合と等号（m∈{3..19}）。
- **rho² 下界**: box隅 x* = (1/(2m),1/2,1/2,1/2) の on-set は偶パリティ
  8頂点（demihypercube）で距離² ちょうど rho²、より近い格子点はない
  （Part D1・奇数m∈{3..201}全100値・窓 |p_i−x*_i| ≤ sqrt(7/9) < 0.883）。
  同時に奇数mのVoronoi胞の隅におけるon-set 8頂点構造が全称的に確定。
- **rho² 上界**: 26半空間は max 恒等式 max_{σ,τ}(σu+τv) = |u|+|v| で
  {|x_1| ≤ 1/m, |x_i|+|x_j| ≤ 1, |x_1|/m+|x_j| ≤ c'}（c' = (1+1/m²)/2）
  に束ねられる。WLOG x≥0（制約は全て |·| 型・目的関数は各座標偶）・
  a = x_1 ∈ [0,1/m]・cap = c'−a/m の2レジーム: cap≥1/2 は M-補題
  （M²+2(1−M)² ≤ 3/4 on [1/2,5/9]・cap ≤ c' ≤ 5/9）、cap<1/2 は
  上に凸2次 q(a) = a²+3(c'−a/m)² の頂点 a* = 3c'm/(m²+3) ≥ 1/m による
  区間単調性で max = q(1/(2m)) = rho²。全恒等式を機械検証
  （Part D2・奇数m∈{3..399}全199値）。

## エピステミックな区別（過大主張なし）

- 全称（手証明+機械検証）: Theorem H/E/O（rel・rho²・minNorm²・
  偶数mのbox構造・奇数mの隅on-set構造）。
- 有限census pinのみ: 奇数mの f=(56,144,114,26)・ach=[2,3,4,5,8]・
  胞型 {5,10,10,5:40, 8,24,32,16:16}（m∈{3..19}の9値。全称は残置）。
- t3, t4, t5 第二ノルム頂点の全称分類は残置（K2415次課題(b)の残り）。
- census奇数m∈{21,23,25,27}は xm guard で SKIPPED（onset R2d サイト・
  基底非依存・JSONのskippedに記録）。CLASSMIN/HOLE/UBOUND は census
  機構と独立なので {3..399}/{3..201} まで走破済み。
- ach規約: 本censusの ach は Voronoi facet 上の最近接点集合サイズ≥2
  （K2405慣例・facetは{0,v}で2）。K2415の witnesses {1,2,4,5,8} は
  bisectorcount基準（facet=1）。矛盾ではなく規約差（文書統合は次課題）。
- kit docstring の暫定番号 K2414 は歴史的（検証チェーン保持のため不変）。
  本実験の正番号は K2466。
- check.py/build.py は repo checkout なし（fast-lane慣例・開示）。

## 検証

- 3回 byte-identical・決定論的・float不使用・BigInt Frac・自己sha256。
- pin: K2405 published D4d{2,4,8,16}（ach・f・rho2・rel・胞型）全一致。
- Hermite基底（superlatDef）交叉検証 m∈{2,4,8,3,9}: ach・f・rho2・rel・
  胞型 全一致 + 原始座標閉形式 rel 集合等号（偶数: {±δ}∪{±(m/2)H行}・
  奇数: {±δ}∪{±m(e_i−e_j)}∪{±(g,g,−h,−h)置換}、g=(m−1)/2, h=(m+1)/2）。
- CLASSMIN 199/199・HOLE 100/100・UBOUND 199/199（上記）。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。

## ファイル

- scripts/diag_d4d_allm.js — kit本体（K2405 census機構 lines 1-1157 verbatim
  + D4d driver・80,792 bytes・sha256 248276e1…）
- output/d4dallm-log.json — run1正本（52,470 bytes・28格子の全データ+
  CLASSMIN/HOLE/UBOUNDサマリ+pins）
- output/run{1,2,3}.log/.err — 実行ログ（3回byte-identical・err空）
- MANIFEST-sha256 — sha256 manifest（manifest自身を除く）
- README.md — 本ファイル
