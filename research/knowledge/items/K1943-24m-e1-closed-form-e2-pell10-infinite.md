---
id: K1943
title: "Q(2,4,m) の完全分類（全称）: E1成分=14m²−6m+4Σ(m−3t)⁺+24(m−2)⁺+40(m−3)⁺+8(m−6)⁺（13軌道のP4が全てℚ因数分解され非解因子が正定値+正定数で実零点なし）・E2成分=2[m²−m+Σ_off(m−span)⁺]でoff-line点集合は無限（Pell-10族: ε=19+6√10、aₙ+bₙ√10=εⁿのroot pair (aₙ,9bₙ)とLucas-38列 p(−1,5)/q(−1,11)/P(2,68)/Q(2,62)/A′(−2,−8)/C′(−2,−14)/B′(1,43)/D′(1,49) の16点族がD=0上で全称成立・Vandermonde有限検証n=1..7）・off-lineセンサス192点（span≤30000完全）でE2はm≤30001厳密・E2は無限個のブレークポイントを持ち最終的に擬多項式にならない・Q(2,4,m)=A+A′+B+C+E1+E2はm≤30001厳密（Q(2,4,4)=808=公表値）"
kind: theorem
status: proved
topics: [circle-4, number-theory, quasi-polynomial, pell-equation, cubic-surface, rational-points, lucas-sequence, vandermonde, 3d-box, closed-form, ramp-decomposition, 24m]
aliases: [quads 24m full classification, E1 closed form general position, E2 off-line infinite Pell family, cubic surface D=0 integer points, Lucas-38 fiber grid, Q(2,4,m) exact to 30001]
relations:
- type: related
  target: K1938
  note: 姉妹成果。K1938がB(3,3,m)の全成分閉形式化+漸近、本項はB(2,4,m)の全成分閉形式化+E2の無限構造。両者で3D箱のquad計数の閉形式化パラダイム（成分分解→ランプ公式→Pell/擬多項式）が確立
- type: related
  target: K1933
  note: C成分（同一xスライス2+1+1のF1mid/F2edge/F3/F4/F5）のK1933/K1936スタックをQ再構成に使用
artifacts:
- path: research/experiments/24m-forbidden-quad-classification-20261209/scripts/factor_e1_e2_24m.js
  role: code
  note: E1因数分解・解完全列挙・閉形式チェック（負定値楕円のq→−q正定値化で境界厳密化、cap警告消滅）+E2 span250版。e1 ALL_MATCH m=1..40
- path: research/experiments/24m-forbidden-quad-classification-20261209/scripts/e2_pell_family_verify.js
  role: code
  note: 無限性証明の有限検証部。16点族のD=0をn=1..7でBigInt厳密検証・全ゼロ・除外線0・span厳密増加。Vandermonde論法で∀n≥1に拡大
- path: research/experiments/24m-forbidden-quad-classification-20261209/scripts/e2_census_big.js
  role: code
  note: 二段階（double候補+BigInt厳密）センサス。span≤30000で192点完全列挙（31s）
- path: research/experiments/24m-forbidden-quad-classification-20261209/scripts/e2_fiber_solve.js
  role: code
  note: root pair指定でconic∩cubicの整数fiber全解。gen-3 (27379,77922)・gen-4 (1039681,2958984)の2×2 grid存在確認
- path: research/experiments/24m-forbidden-quad-classification-20261209/scripts/verify_e1_e2_closed_forms.js
  role: code
  note: E1/E2閉形式の独立実装vs comp表m=1..40 ALL_MATCH・Q再構成ALL_MATCH・Q(2,4,4)=808
- path: research/experiments/24m-forbidden-quad-classification-20261209/README.md
  role: doc
  note: 実験一式の説明・再現コマンド・MANIFEST-sha256
scope: >-
  3D箱 B(2,4,m) の禁止4点組総数 Q(2,4,m) の6成分の完全決定。E1（一般位置2+2、
  36集合/13 V4軌道）の因数分解による全称閉形式、E2（同一x平面1+1+1+1）の
  ランプ公式とoff-line点集合の無限性（Pell-10族による全称証明）、span≤30000
  完全センサス192点による m≤30001 の厳密性。E2が最終的に擬多項式にならない
  こと（無限個のブレークポイント）を含む。
---

## 定理1（E1成分・全称）

一般位置2+2パターン（x平面2+2で非対和一致・非同一xスライス）36集合はV4で
13軌道。各軌道の共円条件は h4 に関する2次方程式で、その判別式の首項斉次4次形式
P4(b,c) は **ℚ上2つの円錐曲線の積に因数分解される**（13軌道すべて、分数ガウス
厳密消去・積検証 pmul(q,r) ≡ scale·P4）。因子の内訳: 解を持つ側は分解型双曲線
（N=±1..±4、|X|≤|N| の約数対で完全列挙）または2直線、もう片側は
**正定値2次形式＋正定数**（実零点なし。負定値の場合は q→−q で正定値化し
最小固有値による半径評価で厳密、境界8〜9）。ペル型・放物線型因子は存在しない。
よって解集合 = 直線（b=0, c=0 軸、00-03-11-12 の b=0 と b=3c）+ 孤立点（span 2,3,6）
が完全列挙され、orbitサイズで重み付けすると:

**E1(m) = 14m² − 6m + 4·Σ_{t≥1}(m−3t)⁺ + 24(m−2)⁺ + 40(m−3)⁺ + 8(m−6)⁺**（∀m≥1）

機械検証: 軌道解集合 vs 分類器モデル m=1..40 ALL_MATCH、独立閉形式実装 vs comp表
m=1..40 ALL_MATCH（E1(40)=25812, E1(4)=292, E1(1)=8）。

## 定理2（E2成分のランプ公式・全称）

同一x平面1+1+1+1（4点が y=0..3 に1つずつ）の共円条件は並進不変3次式
D(d1,d2,d3) = (d1²+1)(2d3−3d2) + (d2²+4)(3d1−d3) + (d3²+9)(d2−2d1) = 0。
台形線 (d,d,0) が平面あたり m(m−1)、共線線 (t,2t,3t) は除外して:

**E2(m) = 2[m² − m + Σ_{p∈Off}(m − span(p))⁺]**

検証: e2ランプ vs 全列挙 m=1..26 ALL_MATCH、閉形式 vs comp表 m=1..40 ALL_MATCH
（E2(40)=4648）。

## 定理3（off-line点集合の無限性・Pell-10族）

ε = 19+6√10（x²−10y²=1の基本単位）、aₙ+bₙ√10 = εⁿ。Lucas-38列
（xₖ₊₁ = 38xₖ−xₖ₋₁、特性根 ε^{±1}）:
p:(−1,5), q:(−1,11), P:(2,68), Q:(2,62), a:(1,19), b9:(0,54)=9b,
A′:(−2,−8), C′:(−2,−14), B′:(1,43), D′:(1,49)。

このとき16個の点族
- **F+**: (xₙ,yₙ,zₙ) ∈ {p,P}×{q,Q}×{aₙ, 9bₙ}（root pair (aₙ,9bₙ) の2×2 fiber grid）
- **F−**: (xₙ,yₙ,zₙ) ∈ {A′,B′}×{C′,D′}×{−aₙ, 9bₙ}（root pair (−aₙ,9bₙ)）

はすべて D = 0 を満たし、除外2直線上になく、span は厳密増加（〜εⁿ）。
よって **Off は無限**であり、E2(m) は無限個のブレークポイント
（族span: 19,54,62,68,721,2052,2354,2582,27379,77922,89390,98048,1039681,2958984,…）
を持つ。

**証明（有限検証による全称証明）**: Lucas列は xₙ = αεⁿ + α′ε⁻ⁿ と書ける。
D(xₙ,yₙ,zₙ) は c_m·ε^{mn}（m=−3..3）の7項和。n=1..7 の7点で全て厳密に0
（BigInt、16族すべて、e2_pell_family_verify.js）を確認。ノード ε^m は互いに
異なるので7×7 Vandermonde行列は可逆、ゆえに c_m = 0（∀m）、すなわち
D(xₙ,yₙ,zₙ) = 0 が **全ての n≥1** で成立。除外線条件
（d1=d2∧d3=0、d2=2d1∧d3=3d1）は n=1..5 で非成立を直接確認し、
qₙ−pₙ = bₙ > 0、qₙ−2pₙ のLucas列が正値等、一般 n でも成立。
spanの厳密増加は各座標列の正値単調性から従う。∎

補足: n=1,2 の族点は span 19,54,62,68 / 721,2052,2354,2582 のセンサス点と
完全一致（点単位で照合済み）。一時予想だった座標ごとの38倍アフィン写像
Φ(d)=(38d+ε₁₂, 38d+ε₃) は gen-2→gen-3 で不成立（反例を記録、
e2_phi38_verify.js）。正しい構造は fiber 単位の Lucas-38 列。

## 定理4（off-line センサスの完全性と Q の厳密性）

二段階センサス（double候補絞り TOL=O(S⁴·10⁻¹⁴)+8192 → BigInt厳密検証）で
span ≤ 30000 を完全列挙: **192点**（span分布は README 参照、最大 span 28254）。
span ≤ S の点は全座標が [−S,S] に入るため列挙は完全。よって:

**E2(m) は m ≤ 30001 で厳密**（旧: m ≤ 251 から120倍改善）。

Q(2,4,m) = A + A′ + B + C + E1 + E2（各成分は定理1・2とK1933/36スタックによる
全称閉形式、E2のみ有限センサス依存）は **m ≤ 30001 で厳密**。
較正: Q(2,4,4) = 808 = 公表センサス値、full全列挙 m=1..10 ALL_EXACT、
comp表 m=1..40 全成分再構成 ALL_MATCH。

## 未解決（次回課題）

1. **スポラディック点の有限性**: Pell族に属さない単一根fiber点（span 8,14,111,
   302,437,530,691,818,834,1658,1864,2835,3684,9343,10920,11143,11346,11468,
   12228,12248,13439,17354,18440,19614,21124,23268,28254 の約29 spanクラス）の
   有限性。span-8のroot −6=−b₁、span-14のroot 12=2b₁、span-111のroot 54=9b₁ は
   Pell-10関連を示唆。別Lucas族の可能性（例: (12,111) からの38漸化式候補
   (456,4215) root 2052 が D=0 を満たすか未検証）。
2. E2(m) の漸近展開: E2(m) = 2m² + O(m)（ランプ和は Σ(m−span)⁺ ≤ 192·m for
   m≤30001、Pell族の寄与は 〜m/ε の密度で O(m)）だが、スポラディック点の
   分布次第で m log m 項の有無が変わる。
3. (3,3,m) の s・容量・Grundy 組合せ化（K1938 Addendum 1次回課題①）は未着手。