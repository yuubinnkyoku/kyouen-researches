---
id: K2412
title: "m≡2(4) diagonal族のVoronoi頂点の完全記述 DIAG-VERTEX-M2MOD4: rel(L_m) = {±(e_i^b,0)}∪{±(½s,±h)}∪{±(0,2h)}（24個・両包含を手証明で一般化）から V(L_m) = {|b_i|≤½}∩{|t|≤h}∩{|b|₁+2h|t|≤¾+h²}（box∩slab∩L1錐の閉形式）を導出し、頂点を完全列挙: **72個 = Type A 24個（t=0, b=perm(±½,±(¼+h²),0)）+ Type B 48個（t=±h, b=perm(±½,0,±(¼−h²))）**・全頂点が norm² = 5/16+h²/2+h⁴（恒等式 (¼+h²)²=(¼−h²)²+h²）で iso-vertex——**rho²(L_m) = (5m⁴+8m²+16)/16m⁴ を全称証明しK2405予想（≡2(4)クラス）を定理化**・Delaunay胞は全て6点・Type A（線分+正方形）/Type B（正方形+2頂点）の2幾何型でfacet構造はともに2正四角錐+4四面体（f=(6,13,13,6)・census胞型と整合）・f(V) = [72,156,108,24]（f0,f3は手証明・f1,f2は独立計算+census pin）・m∈{6,10,14,18,22,26}で機械検証（checks=124 failures=0・3回byte-identical）"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [DIAG-VERTEX-M2MOD4, ISO-VERTEX-M2, RHO2-M2MOD4-CLOSED-FORM, VORONOI-CELL-BOX-SLAB-L1CONE]
relations:
  - {type: proves, target: K2405, note: "rho²(L_m) の≡2(4)クラス閉形式 (5m⁴+8m²+16)/16m⁴ を全称証明（m≡2(4), m≥6）。K2405/K2406では2-3点の独立有限計算+予想だったものを定理化。census pin（m=6: 53/162, m=10: 397/1250, m=14: 1513/4802, m=18: 4121/13122, m=22: 9181/29282）と厳密一致"}
  - {type: proves, target: K2405, note: "Theorem A ≡2(4)クラスの逆包含（閉形式側⊆rel）を空直径球判定のタイプ別場合分けで手証明（K2405ではcensus機械検証のみだった一般m側を補完）。包含側はK2405 Lemma A1/A2（手証明済み）を引用。よって rel = 24 は m≡2(4), m≥6 で全称（手証明）"}
  - {type: extends, target: K2407, note: "K2407次課題(a)『m≡2(4)の頂点72個の構造（double-stack干渉）』を実施・決着。4|m（K2407・48頂点・積構造）と対になる m≡2(4) 側（72頂点・非積構造）の完全記述"}
  - {type: verifies, target: K2405, note: "Theorem A ≡2(4) relevant set を (b,t)座標の独立列挙（window+coset+空直径球）で再導出し、ambient閉形式と集合一致（m∈{6,10,14,18,22,26}）。型対応: (0,2h)↔δ/m・(½s,±h)↔e_i型(g∈{k,k+1})・(e_i^b,0)↔pair型（相補対の±同一により6個）"}
  - {type: verifies, target: K2406, note: "census（K2405出版ログ）の relevant_set・rho2・f_vector pin と厳密一致（m∈{6,10,14,18,22}）。f-vector [72,156,108,24] を f0（列挙）・f3（v/2∈V）・f2（co-active頂点のaffine次元）・f1（中点rank-3テスト）の独立計算で再現"}
artifacts:
  - {path: research/experiments/diag-vertex-m2mod4-1809z-20261215/scripts/diag_vertex_m2.js, role: verifier, note: "独立の列挙検証器（census機械部品不使用・純JS・依存なし・決定論的・BigInt Frac厳密有理数・整数Cramer・membershipはambient直接法）。m∈{6,10,14,18,22,26}。3回byte-identical・checks=124 failures=0"}
  - {path: research/experiments/diag-vertex-m2mod4-1809z-20261215/output/diagvertexm2-log.json, role: data, note: "run1正本（16154 bytes・JSON sha256 45cd4e11…・per-m結果・rel/頂点の(b,t)表現・pin照合結果）"}
  - {path: research/experiments/diag-vertex-m2mod4-1809z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 361a454a…・stderr空）"}
  - {path: research/experiments/diag-vertex-m2mod4-1809z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# m≡2(4) diagonal族のVoronoi頂点の完全記述 (DIAG-VERTEX-M2MOD4)

K2405（Theorem A/B・census）・K2406（fiber/phase構造）・K2407（4|m積構造）
の流れを受け、**m ≡ 2 (mod 4), m ≥ 6** クラスのVoronoi胞構造を
rel集合からDelaunay胞まで完全に決定する。K2405が予想として残していた
≡2(4)クラスの rho² 閉形式を全称証明し、K2407次課題(a)を決着する。

## 0. 座標と記法

L_m = Z⁴ + (1/m)Z·δ, δ = (1,1,1,1)。R⁴ の正規直交系:

- b₁ = π(e₁+e₂) = (½,½,−½,−½), b₂ = π(e₁+e₃) = (½,−½,½,−½),
  b₃ = π(e₁+e₄) = (½,−½,−½,½), u = δ/2 = (½,½,½,½)
  （π は u^\perp への直交射影。{b₁,b₂,b₃,u} は正規直交〔機械検証〕）
- x ∈ R⁴ を x = Σβ_j b_j + τu と書き (b,t) = (β₁,β₂,β₃,τ) と略記。
  h = 1/m。
- x ∈ L_m ⟺ m·x ∈ Z⁴ かつ全座標が mod m で合同（ambient直接判定）。
- m 偶（本クラス）の (b,t) 表示: β ∈ Z³ のとき τ ∈ 2hZ、
  β ∈ Z³+½(1,1,1) のとき τ ∈ h+2hZ。すなわち
  **L_m = (Z³, 2hZ) ∪ (Z³+½111, h+2hZ)**（2つの「stack」）。
- e_i^b は b-座標の第 i 単位ベクトル、s は {±1}³ の符号パターン、
  |b|₁ = Σ|β_i|。

## 1. 定理R: rel(L_m) = 24個（全称・手証明）

**rel(L_m) = {±(e_i^b, 0)} (6) ∪ {±(½s, ±h)} (16) ∪ {±(0, 2h)} (2)。**

K2405 Theorem A の ambient 閉形式（m = 4k+2:
{±δ} ∪ {±(me_i − gδ): g ∈ {k,k+1}} (16) ∪ {±((m/2)δ − me_a − me_b)} (6)）
との型対応: (0,2h) = δ/m ↔ ±δ、(½s,±h) ↔ e_i型
（τ = ½−2g/m が g=k で +h・g=k+1 で −h、b成分 π(e_i) = ½s）、
(e_i^b,0) = (m/2)(1,1,−1,−1)/m型 ↔ pair型（相補対 (a,b)|(a',b') は
±同一になるので6個）。

**包含 (rel ⊆ 24)**: K2405 Lemma A1（手証明済み: relevant v は
v ∉ 2L かつ自分の 2L-coset の厳密最小）より、rel は各coset最小の候補に
限られる。L/2L は16元。2L = (2Z³,4hZ) ∪ (2Z³+111, 2h+4hZ) で
(111,2h) ∈ 2L という同一視付きで、A-side 8 coset
{0}, (e_i,0)×3, (e_i+e_j,0)×3, (0,2h) と B-side 8 coset (½s,h)×8。
各coset最小（手計算・機械検証）:

- {0}コセット = 2L 自身: 最小非零 ±(0,4h)（norm² 16h²）だが 2L ⊆ L なので
  v ∉ 2L に反し除外。
- (e_i,0)×3: 最小 ±(e_i,0)（norm² 1）。
- (e_i+e_j,0)×3: (e₁+e₂,0) − (−e₃,2h) = 2·(½111,−h) ∈ 2L により
  ±(−e_k, ±2h)（norm² 1+4h²）が最小。後述の空直径球で不合格。
- (0,2h): 最小 ±(0,2h)（norm² 4h²）。
- (½s,h)×8: 最小 ±(½s,h)（norm² ¾+h²）。

よって rel ⊆ {±(e_i,0)} ∪ {±(0,2h)} ∪ {±(½s,h)} = 24個（の候補）。

**逆包含 (24 ⊆ rel)**: 空直径球判定（v relevant ⟺ v ∉ 2L かつ
[0,v] を直径とする球の内部・球面上に 0, v 以外の格子点がない）で
各タイプを直接確認（h² < ¼、すなわち m ≥ 3 を使用）:

- v = (e₁,0): 中心 (½,0,0;0)・r = 1。w ∈ (Z³,2hZ): (β₁−½)² ≥ ¼
  （β₁ ∈ {0,1} のとき等号）で、等号のとき (β₂)²+(β₃)²+τ² ≥ 1、
  等号は β₂=β₃=τ=0 すなわち w ∈ {0, v}。w ∈ (Z³+½111, h+2hZ):
  β₁ ∈ ½+Z から (β₁−½)² ≥ 9/4 > 1。よって空。
- v = (0,2h): 中心 (0,0,0;h)・r = h。w ∈ (Z³,2hZ): (τ−h)² ≥ h²
  （τ=0 で等号）で等号のとき β ≠ 0 より |β|² ≥ 1 > 0。τ = ±2h は
  w=v か (τ−h)² = 9h² > h²。w ∈ B: τ = h なら (τ−h)² = 0 だが
  |β|² ≥ ¾ > 0（β ∈ ½-coset は 0 を含まない）、τ = h±2h は
  (τ−h)² ≥ h²·(3/2)² > h²。よって空。
- v = (½111, h): 中心 (¼111, h/2)・r² = 3/16+h²/4。w ∈ A:
  (τ−h/2)² ≥ h²/4（τ=0 で等号）で等号のとき |β−¼111|² ≥ 3/16、
  等号は β = 0（w=0）。β ≠ 0 なら各座標 |β_i−¼| ≥ ¼ で
  |β−¼111|² ≥ 4·(1/16) = ¼ > 3/16。τ ≠ 0 なら (τ−h/2)² > h²/4。
  w ∈ B: τ = h で等号のとき β ∈ ½+Z 各座標 |β_i−¼| ∈ {¼, ¾,…}
  で |β−¼111|² = 3/16 ⟺ β = ½111（w = v）。τ ≠ h なら
  (τ−h/2)² ≥ (3h/2)² > h²/4。よって空。

O_h（b-座標の符号付置換）× τ→−τ（L_m の対称）で全24個に波及。∎

（m=2 は h² = ¼ で逆包含の議論が崩れ、実際 K2406系1 の D4* 例外。）

## 2. 定理V: Voronoi胞の閉形式

**V(L_m) = {|b_i| ≤ ½ (i=1,2,3)} ∩ {|t| ≤ h} ∩ {|b|₁ + 2h|t| ≤ ¾+h²}。**

24個のrelベクトルの半空間 2x·v ≤ |v|² を整理: (±e_i,0) → |b_i| ≤ ½、
(0,±2h) → |t| ≤ h、(½s,±h) 4符号組 → |b·s| + 2h|t| ≤ ¾+h²。
max_{s∈{±1}³} |b·s| = |b|₁ により最後の族は |b|₁+2h|t| ≤ ¾+h² に簡約。∎

box ∩ slab ∩ L1錐という単純な形が m≡2(4) クラスの特徴
（4|m は box×区間〔K2407〕）。

## 3. 定理X: 頂点の完全列挙（72個）

**Vert(V) = Type A ∪ Type B:**
- **Type A (24)**: t = 0, b = perm(σ₁·½, σ₂·(¼+h²), 0)
- **Type B (48)**: t = σ_t·h, b = perm(σ₁·½, 0, σ₃·(¼−h²))
- ただし perm は (p₁,p₂,p₃) の6順列、σ ∈ {±1}。

証明。頂点は rank 4 の active 平面組を持つ。

**(i) 0 < |t| < h に頂点なし**（t > 0 側のみ示す。τ→−τ 対称）。
t ∈ (0,h) で active になり得る法線は (e_i,0) と (½σs, h) 型のみ
（(½s,−h) の平面 b·s−2ht = ¾+h² は |b|₁+2ht ≤ ¾+h² と矛盾）。
4本独立なactiveの組合せ:

- 3 cube + 1 s: |b|₁ = 3/2 > ¾+h²−2ht（制約違反）で不可。
- 2 cube + 2 s: b₁,b₂ = ±½ と s 平面2つの差 (σ−σ')·b = 0 から
  b₃ = 0 または b₃ = ±… を強制され、残りの等式は
  2ht = −¼+h² < 0 か b の既定座標との矛盾か 2ht = ¾+h² > h のいずれか。
- 1 cube + 3 s: 差ベクトル (0,±2,±2) 型から b の2座標が確定し、
  残り等式 2ht = ¼+h² ≥ ¼/(2h) > h（m ≥ 6）か |b|₁ 過大か矛盾。
- 4 s: 差が3次元なら b = 0 で 2ht = ¾+h² > h、2次元以下なら rank < 4。

**(ii) t = 0**: このスライスは {cube ∩ |b|₁ ≤ ¾+h²}。c = ¾+h² ∈ (¾,1)
（h² < ¼）。2-face（1座標 = ±½）上の |b_i|+|b_j| = ¼+h² の菱形の頂点
(±½, ±(¼+h²), 0)-perm がスライス頂点（1 cube + 2 s で in-slice rank 3）。
cube の辺・頂点は |b|₁ ≥ 1 > c で切られる。4D頂点条件:
in-slice rank 3 の平面組 + t方向成分 (½s,±h) の対（t=0 で両方 active）
で rank 4（例: (e₁,0),(½111,±h),(½(1,1,−1),±h) の det = ±h ≠ 0）。
in-slice rank ≤ 2 なら 4D rank ≤ 3。よって t=0 の頂点 = 24個。

**(iii) t = ±h**: active に (0,2σ_t h) が加わり、スライスは
{cube ∩ |b|₁ ≤ ¾−h²}。c' = ¾−h² ∈ (½,¾) で同様に菱形頂点
(±½, 0, ±(¼−h²))-perm が24個/slice。(0,2h) は in-slice 平面の
span に入らない（rank 4）。（ii）（iii）より計 24+48 = 72個。∎

**系（iso-vertex・rho²）**: Type A の norm² = ¼+(¼+h²)²、
Type B = ¼+(¼−h²)²+h²。恒等式 (¼+h²)² = (¼−h²)²+h² により両者は
**5/16 + h²/2 + h⁴** に等しい。V は凸なので max は頂点で達成され

**rho²(L_m) = 5/16 + 1/(2m²) + 1/m⁴ = (5m⁴+8m²+16)/16m⁴**
（m ≡ 2(4), m ≥ 6）

K2405 が予想として掲げた ≡2(4) クラスの閉形式が全称証明された。
census pin: m=6: 53/162, 10: 397/1250, 14: 1513/4802, 18: 4121/13122,
22: 9181/29282（全て厳密一致〔機械検証〕）。m=26 は新規値
17893/57122。

## 4. Delaunay胞（6点・2幾何型）

各頂点 x の on-set（距離² = rho² の格子点 ∪ {0}）はちょうど6点:

- **Type A** 頂点 (σ₁½ at p₁, σ₂(¼+h²) at p₂, 0 at p₃; 0):
  {0, (σ₁e_{p₁},0)} ∪ {(½(σ₁@p₁,σ₂@p₂,±1@p₃), ±h)}（4点）
- **Type B** 頂点 (σ₁½ at p₁, 0 at p₂, σ₃(¼−h²) at p₃; σ_t h):
  {0, (σ₁e_{p₁},0), (0,2σ_t h), (σ₁e_{p₁},2σ_t h)} ∪
  {(½(σ₁@p₁,±1@p₂,σ₃@p₃), σ_t h)}（2点）

〔機械検証: 全72頂点で on-set サイズ6・予測式と集合一致〕

胞構造: Type A = 線分 {0,(e₁,0)} + 正方形 {(½111,±h),(½(1,1,−1),±h)}
の2つの錐、Type B = 正方形 {(0,0),(e₁,0),(0,2h),(e₁,2h)} + 2頂点
{(½111,h),(½(1,−1,1),h)}。supporting hyperplane 全列挙により
両型とも facet はちょうど6個 = **2正四角錐 + 4四面体**
（f = (6,13,13,6): Type A の辺 = 正方形4 + 両錐8 + 線分1 = 13、
2-face = 正方形1 + 錐三角形8 + 線分錐三角形4 = 13。Type B も同様）
〔機械検証: 6 facet の coplanar+sided+完全性・pyramid/tetra 構造〕。
census の胞型 (6,13,13,6)×72 と整合。

## 5. f-vector

- f₀ = 72（定理X）・f₃ = 24（定理R・各 v/2 ∈ V〔機械検証〕）: 手証明。
- f₂ = 108: rel対 {v,w} のうち「両方activeな頂点集合のaffine次元 = 2」
  となるものの個数〔独立計算〕。
- f₁ = 156: 頂点対 (u,v) で中点が V 内かつ active 法線 rank = 3
  （⟺ F(mid) が1-face）〔独立計算〕。
- Euler: 72−156+108−24 = 0 ✓。
- 頂点・active 平面の組合せ構造は h に依存しない（定理Xの分類で
  頂点型とactive集合のパターンが m 非依存）ため組合せ型は定数。
  m ∈ {6,10,14,18,22,26} で同一値、うち5点は census pin と一致。

## 6. 機械検証（diag-vertex-m2mod4-1809z-20261215）

- 独立列挙: window |v|² ≤ 3.2（部分格子 Z³×2hZ の被覆半径 ¾+h²
  ⟹ 4rho² ≤ 3+4h² < 3.2）→ 16 coset バケット → 厳密coset最小性
  （K2405 Lemma A1）→ 空直径球判定 → rel = 24。
- rel は K2405 Theorem A ambient 閉形式・census relevant_set pin
  （m ∈ {6,10,14,18,22}）と集合一致。
- 頂点: C(24,4) = 10626 の4平面厳密解（整数Cramer）→ 全制約充足
  → dedup → 72。予測72（Type A/B閉形式）と一致、全頂点 rank 4。
- iso・rho² 公式・pin、f-vector 独立計算、on-set 6点・予測式一致、
  Delaunay胞 facet 全列挙 = 予測6個。
- **checks=124 failures=0**、3回実行 byte-identical
  （JSON sha256 45cd4e11…・stdout sha256 361a454a…・stderr空）。
- check.py/build.py 未実行（repo checkout なし・fast-lane慣例・開示）。

## 7. 既知の境界と注意

- m = 2 は例外（h² = ¼ で菱形が退化・D4* 型・K2406系1 と整合）。
  定理は m ≡ 2(4), m ≥ 6 で有効。
- ach = {2,3,4,5,6}（census）との関係: 6 = Delaunay胞。5 は
  pyramid facet の外接球中心と整合するが本itemでは未証明（観察）。
- 11×11 接続: 本構造は一般化（r人対戦・d次元版）の d=4・diagonal
  格子の基礎データを提供（11×11巨大探索への直接適用は長期レーン）。

## 8. 次課題

- **(a) 奇数m（K2407次課題(b)）**: 4相構造（τ位相 {0,h/2,h,3h/2}、
  β-cosetごとに位相が m mod 4 で入れ替わる）。rel 30個の (b,t)
  表示は Theorem A 対応で予測可能（e_i型 (½s_even,±h/2)・pair型
  (±e_i^b,±h)・δ型 (0,2h)）だが、制約が非対称
  （|b·s ± hτ| ≤ K₁ と |b·s ∓ 3hτ| ≤ K₂ の組で、±τ対称でない）
  ので頂点120個の構造は別途解析が必要。rho² = 5/16+3h²/8+5h⁴/16
  = (5m⁴+6m²+5)/16m⁴（m=3: 29/81 pin）の全称証明が目標。
- **(b) f₁ = 156・f₂ = 108 の軌道計数による手証明**（対称群
  O_h × τ-flip × ±、位数192の軌道分解）。
- **(c) K2386経由の依存整理**: 定理Rの包含側は K2405 Lemma A1 に
  依存。A1の (b,t) 座標での自己完結な再証明で独立第2証明化。
- **(d) D4d族（D4G系）への同手法の適用**。
