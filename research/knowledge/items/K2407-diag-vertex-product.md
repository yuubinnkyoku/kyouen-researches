---
id: K2407
title: "4|m diagonal族のVoronoi頂点の積構造による完全記述 DIAG-VERTEX-PRODUCT: L_m = A3*⊕(2/m)Z·u（K2406）から V(L_m) = V(A3*)×区間・頂点 = {λ±(1/m)u: λ∈Vert(V(A3*))}（24×2=48個・全て等距離）を導出——**K2405 Theorem B の頂点記述 2x_i = c+(m/2)j_i（c=m/4±1・j=連続4整数）を積構造から証明し、j = perm(−2,−1,0,1) と精密化**・Vert(V(A3*)) = {λ: λ_i = 1/8+j_i/4, j = perm(−2,−1,0,1)}（24個・全て|λ|²=5/16・切頭八面体のArchimedean性がiso-vertex現象の構造的原因）・rel(Λ_m) = {±δ}∪m·rel(A3*)（16個）がTheorem A 4|m閉形式と型対応（δ↔u方向・e_i型↔m·½111型・pair型↔m·(±b_i)・pair型は(12|34),(13|24),(14|23)の3類に縮退）で一致——K2405次課題(b)の4|m側決着・全8値mで機械検証（頂点全平面列挙 C(16,4)=1820 が予想48個と完全一致・checks=132 failures=0）"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [DIAG-VERTEX-PRODUCT, ISO-VERTEX-PRODUCT-STRUCTURE, A3S-VORONOI-VERTICES, THEOREM-A-4M-TYPE-CORRESPONDENCE]
relations:
  - {type: depends_on, target: K2406, note: "直交直和崩壊 4|m ⟹ L_m = A3* ⊕ (2/m)Z·u・A3*≅BCC 同定（b-basis）・rho²(A3*)=5/16（系2）を前提として使用。本itemの証明はrho²(A3*)=5/16を入力とする（K2406系2の証明はK2405 Theorem Bのrho2値を使用。よって本itemはK2405 ThB頂点記述の完全独立な第2証明ではなく、積構造による導出・構造的説明である。機械列挙・window検証は独立計算）"}
  - {type: depends_on, target: K2383, note: "PRODUCT-ACHと同様の直交直和の取り扱いの文脈（本itemの補題1-3は自己完結の手証明だが、積構造の研究方針はK2383系譜）"}
  - {type: proves, target: K2405, note: "Theorem B の頂点記述部分（2x_i = c+(m/2)j_i・c=m/4±1・j=連続4整数・48頂点・iso-vertex・rho2）を積構造から導出。『連続4整数』は j = perm(−2,−1,0,1) と確定。K2405次課題(b)の4|m側を決着"}
  - {type: verifies, target: K2405, note: "Theorem A の4|mクラス閉形式（16個）を積構造のrel集合と集合一致で確認（m∈{4..32}の8値）。型対応: δ↔u方向・e_i型↔m·(½111型BCC relevant)・pair型↔m·(±b_i)・pair型は(12|34),(13|24),(14|23)の3類に縮退（6対のうち相補対は±同一）"}
  - {type: verifies, target: K2406, note: "K2406 kit census の rho2 値（5/16+1/m²・8値）が頂点列挙ルート（census成長機構とは独立な計算）と分数厳密一致。A3*側も頂点構造から rho²(A3*)=5/16 を再確認"}
  - {type: extends, target: K2406, note: "K2406次課題(c)『K2405次課題(b)へのfiber/phase構造の適用（4|m側）』を実施"}
artifacts:
  - {path: research/experiments/diag-vertex-product-1740z-20261215/scripts/diag_vertex_product.js, role: verifier, note: "独立の列挙検証器（census機械部品不使用・純JS・依存なし・決定論的・Frac厳密有理数・整数Cramer・|det|<2^27ガード）。W1-W6（A3*）+V1-V8（m∈{4..32}の8値）。3回byte-identical・checks=132 failures=0"}
  - {path: research/experiments/diag-vertex-product-1740z-20261215/output/vertexprod-log.json, role: data, note: "run1正本（5444 bytes・JSON sha256 93881aa0…・A3* rel14/window/頂点24/平面active・m-family 8値のrel16/TheoremA一致/頂点48/iso/pattern/rho2/平面active）"}
  - {path: research/experiments/diag-vertex-product-1740z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 951e1ca1…・stderr空）"}
  - {path: research/experiments/diag-vertex-product-1740z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# 4|m diagonal族のVoronoi頂点の積構造 (DIAG-VERTEX-PRODUCT)

K2406の直交直和崩壊（4|m ⟹ L_m = A3* ⊕ (2/m)Z·u・u=(½,½,½,½)）を
Voronoi胞のレベルまで掘り下げ、K2405 Theorem B がcensus+頂点列挙で
見出した iso-vertex パターン
「2x_i = c + (m/2)j_i（j = 連続4整数・c = m/4 ± 1）の S4 順列と符号・
48頂点・全て norm² = 5m²/16+1」を積構造から導出・証明し、
K2405次課題(b)の4|m側を決着する。

## 補題1（直交直和のVoronoi胞は直積）

L = L1 ⊕ L2（直交直和・L_i は互いの直交補空間内の格子）に対し
V(L) = V(L1) × V(L2)。

証明: x = (x1, x2) について
sup_{v∈L} (2x·v − |v|²) = sup_{v1} (2x1·v1 − |v1|²) +
sup_{v2} (2x2·v2 − |v2|²)
（v = v1+v2 で式が分離し、積集合上のsupはsupの和）。x ∈ V(L)
⟺ 左辺 ≤ 0 ⟺ 両sup ≤ 0 ⟺ x_i ∈ V(L_i)。∎

## 補題2（直積polytopeの頂点 = 頂点の直積）

V(P×Q) = V(P) × V(Q)。証明: 直積のfaceはfaceの直積（標準事実）。
0-face（頂点）の直積分解で一方が辺数 ≥ 1 のfaceなら積は次元 ≥ 1。
よって頂点 = (頂点, 頂点)。∎

## 補題3（rel の直和閉包）

rel(L1 ⊕ L2) = (rel(L1) ⊕ 0) ∪ (0 ⊕ rel(L2))。

証明: v = (v1, v2)（両方非零）に対応する制約の境界のcellとの交わりは
{x1 ∈ V(L1): x1·v1 = |v1|²/2} × {x2 ∈ V(L2): x2·v2 = |v2|²/2}
（補題1の分離で等式条件も分離）。これは2つのproper faceの直積なので
codim ≥ 2 でfacetでない。v = (v1, 0) の場合、境界は
{x1: x1·v1 = |v1|²/2} × V(L2) で、facet ⟺ 第1因子がV(L1)のfacet
⟺ v1 ∈ rel(L1)（第1因子が空なら境界は空で制約はcellに触れない）。
よって relevant ⟺ 一方の成分がrelでもう一方が0。∎

## 補題4（V(A3*) の頂点の完全決定）

**Vert(V(A3*)) = {λ: λ_i = 1/8 + j_i/4, j = (−2,−1,0,1)の順列}**
（24個・全て |λ|² = 5/16）。

導出: A3* ≅ BCC（K2406補題4）。rel(BCC)（b-coords）= ±e_i（6）+
½(±1,±1,±1)（8）= 14個。rel(A3*) ⊆ {w: |w|² ≤ 4rho²(A3*)} = 
{|w|² ≤ 5/4}（relevant v は facet の中点 v/2 をcellに含むので
|v|²/4 ≤ rho²・rho²(A3*) = 5/16 はK2406系2）であり、
{|w|² < 5/4} のA3*ベクトルはちょうどこの14個（kit W2: b-coords
z ∈ [−2,2]³・両coset・全列挙）。各14平面がfacetであることは
各平面が ≥3 頂点でactive（kit W6・実測min 4）。
14平面の交わりの頂点を C(14,3)=364 組の全列挙（+H制約 Σλ=0）で
厳密に解くと（kit W4・Frac・整数Cramer）ちょうど24個:
λ_i = 1/8 + j_i/4（j = perm(−2,−1,0,1)）。これは切頭八面体
（BCCのVoronoi胞・Archimedean立体）の24頂点の外接球座標である。
全頂点が |λ|² = 5/16（kit W5）= rho²(A3*) であることは
この胞の被覆半径が頂点で達成されること（|·|² 凸・胞は頂点の凸包）
と整合する。∎

## 定理（4|m のVoronoi頂点）

**4|m, m ≥ 4 のVoronoi胞 V(L_m) の頂点はちょうど**
**{λ ± (1/m)u: λ ∈ Vert(V(A3*))}（48個）**で、全て
|x|² = 5/16 + 1/m²（真座標・iso-vertex）。ambient Λ_m = mL_m
では y = mλ ± ½d（d = (1,1,1,1)）と書け、
**2y_i = (m/4 ± 1) + (m/2)j_i, j = (−2,−1,0,1)の順列**
= K2405 Theorem B のパターン（c = m/4 ± 1）。

証明: 補題1で V(L_m) = V(A3*) × V((2/m)Z·u)、V((2/m)Z·u) は
区間 [−1/m, 1/m]·u で頂点 ±(1/m)u。補題2で頂点 = 直積、
補題4で Vert(V(A3*)) = 24個。計48個。
|x|² = |λ|² + 1/m²（λ ⊥ u）= 5/16 + 1/m²（全頂点で等しい・
iso-vertex。構造的原因: 切頭八面体の24頂点は全て同一球面上
= Archimedean性）。ambient表示: y = mλ ± ½d、
2y_i = 2mλ_i ± 1 = 2m(1/8 + j_i/4) ± 1 = m/4 + (m/2)j_i ± 1。∎

（証明の入力: K2406の直交直和崩壊（手証明）と rho²(A3*) = 5/16
（K2406系2・その証明はK2405 ThBのrho2を使用）。よって本定理は
K2405 ThB頂点記述に対する積構造による導出であり、論理的に独立な
第2証明ではない。機械検証（全平面列挙 C(16,4)=1820・m∈{4..32}
の8値で予想48個と完全一致・各16平面が ≥4 頂点でactive・
rho2がcensus値と分数一致）はcensus成長機構とは独立な計算経路。）

## 系1（Theorem A 4|m閉形式との型対応）

rel(Λ_m) = {±d} ∪ m·rel(A3*)（16個・補題3）は K2405 Theorem A
の4|m閉形式
{±δ} ∪ {±(me_i − (m/4)δ)} ∪ {±((m/2)δ − me_a − me_b)}
と集合として一致（kit V2・8値全て）。型対応:
- δ = d ↔ u方向成分（rank-1因子のrel ±(1/m)d）
- e_i型 me_i − (m/4)δ = m·(¾,−¼,−¼,−¼)型 ↔ m·½(b1+b2+b3)型
  （BCC relevant ½(1,1,1) の原座標表示 (¾,−¼,−¼,−¼)）
- pair型 (m/2)δ − me_a − me_b ↔ m·(±b_i)
  （b_1 = (½,½,−½,−½) = π(e1+e2) ⟹ m·b_1 = (m/2)δ − me_3 − me_4）
- pair型の6組 (a,b) は相補対（(12)|(34) 等）で±同一のため
  3類に縮退し、個数は 2+8+6 = 16。
これにより Theorem A の4|mクラスにも積構造による別導出が与えられる。

## 系2（K2405次課題(b)の4|m側決着）

K2405次課題(b)「odd/≡2(4) の rho2 頂点構造の一般化（4|m と同様の
iso-vertex パターンがあるか）」のうち4|m側: iso-vertex パターンは
上記の通り積構造の必然帰結であり、頂点は
「BCC Voronoi頂点24個（|λ|² = 5/16）× u方向 ±1/(2m)」である。
K2405のrho2_vertex_xcheck（relevant閉形式からのBigInt Cramer頂点
列挙）と本kit（積構造予言+全平面列挙）が同じ48頂点集合に到達した
ことで、2独立計算＋構造証明の3重確認になった。

## スコープの区別（重要）

- 定理・補題1-4は**全称**（全ての m ≡ 0 (mod 4), m ≥ 4）。ただし
  証明はK2406（手証明）と rho²(A3*)=5/16（K2406系2）を入力とする
  （上記の依存開示）。
- odd / m≡2(4) クラスの頂点構造は未扱い（次課題）。
- 機械検証は m ∈ {4,8,12,16,20,24,28,32} の8値（有限確認）。
- 11×11空盤はUNKNOWN（不変）。rank-4 open {11,13,14,15} 不変。
  verdicts不消費。check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）。PC到達不可（scheduled task実行）。

## 次課題

- (a) **m≡2(4) クラスの頂点構造**: double-stack表示
  L_m = [Z³⊕(2/m)Z] ∪ [(Z³+½(1,1,1))⊕(1/m+(2/m)Z)]（K2406補題3）
  での頂点解析。censusの f-vector 頂点成分は72（4|mは48=24×2と
  積構造で説明済み）。stack干渉が頂点を増やす構造を積構造の
  言語で説明できるか。rho2 = 5/16+1/(2m²)+1/m⁴（K2405予想）の
  導出。
- (b) **奇数mクラス**: 4相構造での頂点解析・rho2公式
  (5m⁴+6m²+5)/16m⁴ の導出。
- (c) **rho²(A3*)=5/16 のK2386経由の独立証明**: rel(BCC)=14 を
  K2386 census（per-lattice・無条件）から取り、Cauchy-Schwarz
  closureをK2405 ThBに依存せずに閉じれば、本itemの定理が
  K2405 ThBの完全独立な第2証明に昇格する（依存の逆転解除）。
- (d) **D4d族（L'_m = D4+Z(1/m)δ）の頂点構造**: 4|mでの
  D4+Z(1/m)δ の分解（D4∩Ru = Zδ が障害・K2406次課題(d)）。
