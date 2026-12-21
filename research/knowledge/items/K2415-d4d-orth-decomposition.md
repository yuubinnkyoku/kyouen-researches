---
id: K2415
title: "D4d族の直交分解とVoronoi構造 (D4D-ORTH): 定理E『D4d_m = D4 + Z(1/m)δ が正準直交分解 Zb1⊕Zb2⊕Zb3⊕Z(1/m)δ を持つ ⟺ m偶』を手証明（包含+det一致 2/m・奇数mは (1,1,0,0) の対角成分 k=m/2∉Z で不可能）し、偶数m全体で rel=8・V=4-box・rho²=3/4+1/m²・f=(16,32,24,8)・ach={2,4,8,16}・Delaunay 4-box×16 を積構造から全称導出（K2405のD4d 2^k 4点予想を全偶数mに拡張しK2405次課題(c)を決着）——奇数mは完全新census: rel=26閉形式（±(1/m)δ・12混合符号根 ±(e_i−e_j)・12個 ±((m−1)/(2m)δ−(e_i+e_j))）・56頂点=5型閉形式（t1,t2の16頂点がiso・t3,t4,t5の40頂点は第二ノルム）・rho²=(3m²+1)/4m²=3/4+1/(4m²)・f=(56,144,114,26)・Delaunay 40単体+16交叉多面体・relに非自明直交分割なし（既約・全ペア列挙）・m∈{3,5,7,9,11,13}で268 checks failures=0"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-ORTH, THEOREM-E-ORTHOGONAL-DECOMPOSITION, RHO2-D4D-EVEN-UNIVERSAL, D4D-ODD-CENSUS, D4D-REL-IRREDUCIBLE-ODD, D4D2-IS-Z4]
relations:
  - {type: proves, target: K2405, note: "次課題(c)『D4d族のrelevant set代数導出と 3/4+1/m² の証明』を決着。偶数m: rel={±b_i}∪{±(1/m)δ}・rho²=3/4+1/m² を定理E（直交分解）から全称手証明。K2405ではD4d 2^k の4点census+予想だったものを全偶数mに拡張・定理化。census pin（m=2: 1, 4: 13/16, 8: 49/64, 16: 193/256）と独立計算で厳密一致"}
  - {type: extends, target: K2406, note: "次課題(d)『D4d族への同型手法（D4∩Ru=Zδが障害になるか）』を決着。答え: 直交崩壊は4|m不要・m偶数全体で成立。障害の正体はD4∩Ruではなく、u=δ/2=(m/2)(1/m)δ が Z(1/m)δ に入るかどうか（m偶のとき入る）。Z4d族の fiber/phase分解（4|m: A3*⊕(2/m)Zu）に対し、D4d族は正準直交分解 Z³_b⊕Z(1/m)δ でm偶数一括"}
  - {type: extends, target: K2407, note: "次課題(d)『D4d族の頂点構造』を決着。偶数m: 16頂点=box頂点・全iso・rho²=3/4+1/m²（積構造から全称）。奇数m: 56頂点5型の閉形式（t1,t2が16 iso頂点・rho²=(3m²+1)/4m²）を m∈{3..13} で機械検証（56/56一致・一般mは予想）"}
  - {type: extends, target: K2412, note: "次課題(d)『D4d族（D4G系）への同手法の適用』を実施。D4d_m の rel・V・頂点・Delaunayをm偶奇両側で決定。Z4d族（K2407: 4|m・K2412: m≡2(4)・K2413: odd）と対になるD4d側の記述。D4d_4≅D4G・D4d_2≅Z⁴（正規直交基底{b1,b2,b3,δ/2}）はK2405出版表（D4d2=D4i2-10・D4d4=D4G）と整合"}
  - {type: verifies, target: K2405, note: "census D4d行（m∈{2,4,8,16}）の rho2・rel個数8・f=(16,32,24,8)・ach {2,4,8,16}・胞{16,32,24,8:16} を独立計算（完全window+空直径球+BigInt Cramer・census機構不使用）で再現・pin照合4点全一致"}
  - {type: related, target: K2413, note: "rho²公式の族間対比: Z4d族はm mod 4で3クラス（odd (5m⁴+6m²+5)/16m⁴・≡2(4) (5m⁴+8m²+16)/16m⁴・4|m 5/16+1/m²）、D4d族はm parityで2クラス（偶数 3/4+1/m²・奇数 3/4+1/(4m²)）。D4d側は補正項がm偶奇でちょうど4倍（1/m² vs 1/(4m²)）。奇数mでD4dのrelに混合符号根±(e_i−e_j)が残る点がZ4d（同符号根の直径球に(1/m)δが入り脱落）と異なる構造的差分"}
artifacts:
  - {path: research/experiments/diag-d4d-orth-1853z-20261215/scripts/diag_d4d_orth.js, role: verifier, note: "独立列挙検証器（census機械部品不使用・純JS・依存なし・決定論的・BigInt Frac厳密有理数・float不使用・自己sha256）。完全window |v|²≤4+空直径球でrel、C(rel,4)厳密解で頂点、部分集合法でf-vector、facet列挙でDelaunay胞、全ペア列挙orthSplitsで直交既約性。偶数12値+奇数6値。268 checks failures=0・3回byte-identical"}
  - {path: research/experiments/diag-d4d-orth-1853z-20261215/output/log.json, role: data, note: "run1正本（29960 bytes・偶数12値+奇数6値のrel/頂点/f/onset/cells/ach/orth_splits完全データ・pins）"}
  - {path: research/experiments/diag-d4d-orth-1853z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 2f0e3639…・stderrは環境由来のnode警告のみ）"}
  - {path: research/experiments/diag-d4d-orth-1853z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族の直交分解とVoronoi構造の完全決定 (D4D-ORTH)

K2405（LAT4-DIAG-ALLM・対角census）・K2406/K2407/K2412/K2413（Z4d族の
m-parity別の完全記述）の流れを受け、**D4d_m = D4 + Z·(1/m)δ**（K2405で
2冪4点のみcensus・予想だった族）のVoronoi構造をm偶奇両側で決定する。
K2405次課題(c)、K2406次課題(d)、K2407次課題(d)、K2412次課題(d)を決着する。

## 0. 対象・記法

D4d_m := D4 + Z·(1/m)δ, δ=(1,1,1,1), D4 = {x ∈ Z⁴ : Σx_i ≡ 0 (mod 2)}, m ≥ 2。
D4 ⊂ D4d_m は指数 m（(k/m)δ ∉ D4 for 0<k<m〔機械検証〕）で det D4d_m = 2/m。

- b₁ = (½,½,−½,−½), b₂ = (½,−½,½,−½), b₃ = (½,−½,−½,½), u = δ/2。
  **{b₁,b₂,b₃,u} は正規直交系**〔機械検証〕、b_i ⊥ δ、span{b₁,b₂,b₃} = δ^⊥。
- d_i := b_i − u = (0,0,−1,−1), (0,−1,0,−1), (0,−1,−1,0) ∈ D4（D4根）。

## 1. 定理E: 正準直交分解 ⟺ m 偶（手証明・全称）

**m 偶 ⟹ D4d_m = Zb₁ ⊕ Zb₂ ⊕ Zb₃ ⊕ Z(1/m)δ（直交直和）。**

証明. u = δ/2 = (m/2)·(1/m)δ は m 偶のとき Z(1/m)δ ∈ D4d_m に入る。
b_i = d_i + u ∈ D4d_m、(1/m)δ ∈ D4d_m より Zb₁⊕Zb₂⊕Zb₃⊕Z(1/m)δ ⊆ D4d_m。
右辺の covolume: b_i は δ^⊥ 内で正規直交なので rank-3 因子の covol = 1、
rank-1 因子は |δ/m| = 2/m、計 2/m = det D4d_m。包含と covolume 一致により
等号。∎

**m 奇 ⟹ この分解は不可能（手証明）。** x = (1,1,0,0) ∈ D4 ⊂ D4d_m を
x = a + k·(1/m)δ（a ∈ δ^⊥）と書くと 2 = x·δ = 4k/m、k = m/2 ∉ Z。∎

**系（m 偶の完全記述・全称・積構造から導出）**:
直交直和なので V(D4d_m) = V(Z³_b) × V(Z(1/m)δ) = [−½,½]³ × [−1/m,1/m]（4-box）。
積格子の標準事実（rel・on-set・Delaunay・f-vector はすべて因子の積）により:

- **rel = {±b_i} ∪ {±(1/m)δ}（8本）**、**rho² = 3/4 + 1/m²**
  （因子 rho²: Z³_b は 3/4・rank-1 は 1/m²）
- 頂点 16 = box 頂点、全て iso-vertex
- **f = (16,32,24,8)**（cube (8,12,6,1) × interval (2,1) の積f-vector）
- **ach = {1,2,4,8,16}**（因子ach {1,2,4,8}×{1,2} の積・census慣例では
  {2,4,8,16}）: on-set(x) = on_A(x_A) × on_B(x_B) は全称
- **Delaunay胞 = 4-box（16点）× 16胞**（Z³のcube × rank-1のsegment）
- D4d_2 ≅ Z⁴（{b₁,b₂,b₃,δ/2} が正規直交基底・det 1）、
  D4d_4 ≅ D4G（K2405出版表と整合）

census pin: m ∈ {2,4,8,16} の rho2・rel数・f・ach・胞型が K2405 D4d行と
独立計算で厳密一致〔機械検証〕。m ∈ {6,10,12,20,24,32,48,64} は
2冪外の新規値（いずれも閉形式と一致）。

**直交既約性（機械検証・m∈{3,5,7,9,11,13}）**: rel の非自明な直交分割
（rel = S ⊔ Rest, span(S)·span(Rest) = 0, 両側非空）の全ペア (v,w) 列挙
（rank-1側は v=w、多因子は grouping で検出）により、奇数mでは
**いかなる自明でない直交積分解も存在しない**（0 splits）。偶数mは
4重rank-1直積（各mで64 splits・正の対照）。一般奇数mへの拡張は次課題。

## 2. 奇数mの完全新census（機械・m ∈ {3,5,7,9,11,13}・完全列挙）

K2405のcensusはD4dを2冪のみカバーし、奇数mは全く未測だった。
完全window（|v|² ≤ 4・rho²(D4d_m) ≤ rho²(D4) = 1 は包含による単調性）+
空直径球判定（relevant ⟺ v ∉ 2L かつ閉直径球 ∩ L = {0,v}）で:

**rel = 26 = {±(1/m)δ} ∪ {±(e_i−e_j)} (12) ∪ {±((m−1)/(2m)δ−(e_i+e_j))} (12)。**

- norm² はそれぞれ 4/m²・2・(1+1/m²)。
- Z4d族（K2405 Theorem A）では同符号根 (e_i+e_j)型の直径球に (1/m)δ が
  入ってrelevantから脱落するが、**D4dでは混合符号根 (e_i−e_j) が
  relevantのまま残る**（(1/m)δ はその閉直径球の外: |(1/m)δ−(e_i−e_j)/2|²
  = 4/m²+½ > ½）。同符号根 (e_i+e_j) は Z4d と同様に脱落
  （|(1/m)δ−(e_i+e_j)/2|² = ½−2/m+4/m² ≤ ½ for m≥2）。
  この混合符号根の残存が手分析で見落としていた点で、機械が発見した。

**Voronoi頂点 = 56 = 5型（閉形式・全6値で56/56機械一致）**:

| 型 | 個数 | 座標パターン（σ ∈ {±1}） | norm² |
|---|---|---|---|
| t1 | 8 | σ(3m+1)/4m at i, −σ(m−1)/4m at 残り3 | (3m²+1)/4m² |
| t2 | 8 | σ(3m−1)/4m at i, −σ(m+1)/4m at 残り3 | (3m²+1)/4m² |
| t3 | 8 | σ(3m²+2m−3)/4m² at i, −σ(m²−2m−1)/4m² at 残り3 | (3m⁴−2m²+3)/4m⁴ |
| t4 | 8 | σ(3m²−2m−3)/4m² at i, −σ(m²+2m−1)/4m² at 残り3 | 同上 |
| t5 | 24 | σ(3m²−1)/4m² at i, −σ(m²−3)/4m² at j≠i, −σ(m²+1)/4m² at 残り2 | 同上 |

- **t1+t2 = 16 iso 頂点 → rho² = (3m²+1)/4m² = 3/4 + 1/(4m²)**
  （t1: (3m+1)²+3(m−1)² = 12m²+4、t2: (3m−1)²+3(m+1)² = 12m²+4 が
  恒等式として一致）
- t3+t4+t5 = 40 頂点は第二ノルム² (3m⁴−2m²+3)/4m⁴ < rho²
  （差 = 3(m²−1)/4m⁴）
- **rho² 公式の対比**: 偶数 3/4+1/m² vs 奇数 3/4+1/(4m²)。
  補正項がm偶奇でちょうど4倍。

**f = (56,144,114,26)**（Euler ✓）・Delaunay胞 = **40単体 (5,10,10,5) +
16交叉多面体 (8,24,32,16)**、8点胞（交叉多面体）はちょうど16個のrho²頂点に
配置・頂点on-set sizes {5:40, 8:16}・face-center on-set hist
{1d:1:64, 1d:4:80, 2d:2:24, 2d:5:54, 2d:8:36, 3d:5:14, 3d:8:12}・
ach witnesses {1,2,4,5,8}（下界のみ・ach全決定はopen）〔機械検証〕。

**W-map（Hitchhiker型簡約・機械検証）**: y = x − ((m−1)/(4m))(x·δ)δ と
置くと |x|² = |y|² + ((m²−1)/4)(y·δ)²、制約は
|y_i+y_j| ≤ (m²+1)/2m²・|y_i−y_j| ≤ 1・|y·δ| ≤ 2/m²。

## 3. 機械検証（diag-d4d-orth-1853z-20261215）

- 純JS・依存なし・決定論的・BigInt Frac厳密有理数・float不使用・自己sha256。
- 偶数 m ∈ {2,4,6,8,10,12,16,20,24,32,48,64}: 分解事実（b_i ∈ L・Gram・
  det=2/m・指数m）・rel=8予測一致・box頂点一致・iso・rho²閉形式・f・
  on-set hist {2:8,4:24,8:32,16:16}・ach witnesses・box胞・census pin 4点。
- 奇数 m ∈ {3,5,7,9,11,13}: rel=26予測一致・56頂点5型閉形式一致（56/56）・
  rho²・第二ノルム・f・on-set・胞型・W-map恒等式・直交既約性。
- **268 checks failures=0**・3回実行 byte-identical
  （stdout sha256 2f0e3639…・stderrは環境由来のnode警告のみ）。

## 4. スコープの区別（重要）

- **全称手証明**: 定理E（両方向）・偶数mの rel/V/rho²/f/ach/Delaunay
  （積構造の標準事実: rel(A⊕B) = rel(A) lifted ∪ rel(B) lifted、
  on-set・Delaunay・f-vector の積公式）。
- **per-lattice機械検証（有限）**: 偶数12値・奇数6値の数値pin。
  奇数mの rel=26・頂点5型・rho²=(3m²+1)/4m²・直交既約性は
  m ∈ {3,5,7,9,11,13} の完全列挙による確認であり、**一般奇数mへの
  全称主張は現時点で予想**（閉形式はmで多項式・6点一致）。
  【→ 決着: rel=26・rho²はK2466（D4D-ALLM・Theorem O）と
  K2423（D4D-ODD-SYM・(b,t)座標）の独立2経路で全称証明・
  頂点5型の全称頂点性と頂点on-set {5:40,8:16}はK2423で全称決定】
- **open**: 奇数mのach全決定（witnesses {1,2,4,5,8} が全部か）・
  直交既約性の一般奇数m拡張・頂点集合の完全性（==方向）の全称化。
  【rel/頂点の全称証明は決着: rel=26・rho²はK2466+K2423の独立2経路・
  56頂点5型の全称頂点性・頂点on-set {5:40,8:16}はK2423】
- 11×11空盤はUNKNOWN（不変）。rank-4 open {11,13,14,15} 不変。
  verdicts不消費。check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）。PC到達不可（scheduled task実行）。

## 5. 次課題

- (a) 奇数m rel=26 の全称手証明（K2405 Lemma A1/A2 のコセット最小値手法
  のD4dへの適用。2L のコセット構造は Z4d と異なる）。
  【→ 決着: K2466（2Λコセット16類のconfig解析・辞書式補題）と
  K2423（(b,t)直交座標: 格子特徴づけがm非依存で全制約がu=1/m²線形・
  S1パターン全称relevance+S3区間実行可能性の逆包含）の独立2経路で
  全奇数m≥3を機械証明】
- (b) 奇数m 頂点5型・rho²=(3m²+1)/4m² の全称証明（K2412 定理X型の
  場合分け。W-map制約の非対称slab解析）。
  【→ 決着: rho²部分はK2466（隅on-set下界+max恒等式上界）と
  K2423（双変数恒等式F(x)=u(x−½)((3u+1)x−(5+3u)/2)≤0・等号はちょうど
  16 iso点）の独立2経路。t1..t5頂点5型の全称頂点性（t3,t4,t5の40
  第二ノルム頂点の分類を含む・tight {6,6,4,4,4}+rank-4）と頂点on-set
  {5:40,8:16}全称はK2423（S2+S5）】
- (c) 奇数m ach の全決定と、D4d族のach和集合のrank-4 open {11,13,14,15}
  への寄与の有無。
- (d) 11×11接続: D4G系（D4d_4）の盤面側解析への本構造の供給
  （11×11巨大探索は長期レーン）。
