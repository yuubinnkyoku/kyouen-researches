---
id: K2469
title: "D4d族奇数mの面構造の全称決定 (D4D-FACE): 頂点集合の完全性（==方向）をC(26,4)=14,950部分系のu-アフィンsweepで全称機械証明（(β,w=u·j)未知数化でviolationsがu線形・g₂≡0。det≠0の7,440候補中∞-feasible 232は全て56閉形式に恒等・bounded 7,208はmmax≤1<3で全奇数m≥3不成立・chosen 4制約はCramer構成から恒等的tight・falsification 0件・M*=1）——K2423 S2（⊆）と合わせ頂点集合==56点が全称確定。tie補題（A∈½Z≤0・grid全体でB≤2・A<0ならm²≤4<9・例外列挙0件）でper-m tight集合==always-tight集合（全奇数m）⟹面格子・f-vector (56,144,114,26)・Delaunay胞{40単体+16交叉多面体}の全称化。relint on-setスペクトラム{1,2,3,4,5,8}の全称決定（次元別: dim0 5(×40)/8(×16)・dim1 4(×144)・dim2 3(×114)・dim3 2(×26・on-set={0,w_F})・内部1）。K2423次課題(a)(b)(c)決着・K2466(a)決着。K2415/K2423出版face_center_onset_hist {1,2,4,5,8}はGram特異時の先頭頂点フォールバックを含む混合統計と確定（真射影{1,2,3,4}・dim≥1を新規計算）。311 checks failures=0・3回byte-identical"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-FACE, D4D-VERTEX-COMPLETENESS-UNIVERSAL, D4D-FVECTOR-UNIVERSAL, D4D-DELAIUNAY-CELLS-UNIVERSAL, D4D-RELINT-ONSET-SPECTRUM, D4D-FACE-CENTER-HIST-FALLBACK]
relations:
  - {type: proves, target: K2423, note: "次課題(b)『頂点集合の完全性(==方向)の全称化』を決着。C(26,4)=14,950部分系のu-アフィンsweep: det=0は7,510（skip・点を定めない）。det≠0の7,440候補はCramer解(β,w)=(P+uQ)/det（uアフィン）を持ち、各制約のviolationsはdet·2·v(u)=g₀+u·g₁（u線形・g₂≡0）でmでの実行可能性はsdet(g₀m²+g₁)≤0というm²線形条件。分類: ∞-feasible 232候補は全て56閉形式のいずれかに恒等（P/det=β₀, Q/det=β₁c, P₃=0, Q₃/det=κ）・bounded 7,208はmmax≤1<3（全奇数m≥3で不成立）・h₀=0∧h₁>0は0件。chosen 4制約はCramer構成から恒等的tight（chosenTightBad=0・『特定mでのみtightな候補』は存在しない）。falsification 0件・M*=1・m∈{3..25}で56閉形式の被覆確認。K2423 S2（⊆方向）と合わせV(D4d_m)の頂点集合は全奇数m≥3でちょうど56閉形式点"}
  - {type: proves, target: K2423, note: "次課題(c)『f-vector (56,144,114,26)・Delaunay胞{40単体+16交叉多面体}の全称化』を決着。U2 tie補題: パターンwが閉形式頂点でtight ⟺ A=0∧B=0（always-tight）。A=b·β₀−|b|²/2∈½Z≤0・B=b·β₁c+κj'−j'²/2で、grid（b∈{−1,0,1}³×j'∈[−8,8]・パリティ付き・tie候補の被覆は|p|≤2|c|≤2ρ, ρ²=3/4+u/4（K2423 S4）と積分性|b|²≤3で保証）全体でB≤2（maxB=2）・A<0なら|A|≥½よりm²≤4<9で例外mなし（例外列挙0件）⟹per-m tight集合==always-tight集合（全奇数m）⟹面格子（340面・mask閉包）・f-vector・Delaunay胞はm非依存。胞構造は整数(b,j')座標で検証（5点組: 差4本のdet≠0でアフィン独立=4単体・8点組: 4対の対蹠対+rank4=交叉多面体）・線形同型で全m保存"}
  - {type: proves, target: K2423, note: "次課題(a)『ach全決定』を決着（K2415(c)継承）。U4: 全340面+内部の重心c_F=avg(vertices)∈relint(F)（標準事実: 全頂点正重み・真の面は全頂点を含む）のon-set S(c_F)=always-tie集合（u非依存・A^c∈(1/(2k))Z, B^c≤2で例外列挙は厳密実行・0件）。**サイズは次元だけで決まる**: dim0: 5(×40)/8(×16)・dim1: 4(×144・全辺)・dim2: 3(×114・全2面)・dim3: 2(×26・全facet・on-setはちょうど{0,w_F}でw_Fはそのfacetのrelevantパターン)・内部: 1。スペクトラム{1,2,3,4,5,8}全称。m∈{3,25}で全340面のwindow on-set（独立完全走査）と集合単位で一致"}
  - {type: extends, target: K2466, note: "次課題(a)『奇数mの f・ach・胞型の全称決定』を決着（f-vector・Delaunay胞型・relintスペクトラムの全称化）。次課題(c)『ach規約の文書統合』に寄与: 3規約（重心relint {1,2,3,4,5,8}・真射影 {1,2,3,4}（dim≥1・per-m）・K2415混合 {1,2,4,5,8}）が同じm非依存構造の別側面でK2405/K2466のfacet最近接サイズ[2,3,4,5,8]（≥2規約=重心スペクトラムから1を除く集合）とも整合と確定"}
  - {type: verifies, target: K2423, note: "per-m census m∈{15,17,19,21,23,25}の出版値（f_vector・onset・cells・face_hist・ach・rho2・secondary_norm2）と全項目一致・m∈{3..13}はK2415出版pin（K2423 PINS_ALL経由）と全項目一致（相互検証）。face_center_onset_hist {1d:1:64,1d:4:80,2d:2:24,2d:5:54,2d:8:36,3d:5:14,3d:8:12}を正確に再現するとともに構造を初めて説明: K2423のaffineHullCenterはGram特異（k≥dim+2）時にsolveNがnullを返し先頭頂点v₀へフォールバックするため、出版値は真射影（辺144本=64+80・三角形2-face 24枚=2d:2）と頂点on-set 5/8（四角形2-face 90枚=2d:5/8・全facet 26枚=3d:5/8）の混合統計"}
artifacts:
  - {path: research/experiments/diag-d4d-face-2105z-20261215/scripts/d4d_face.js, role: verifier, note: "面構造全称kit（純JS・依存なし・決定論的・BigInt Frac・float不使用・自己sha256）。U1 sweep+U2 tie補題+U3面格子/胞+U4 relint+per-m census 12値。311 checks failures=0・3回byte-identical"}
  - {path: research/experiments/diag-d4d-face-2105z-20261215/scripts/pins.json, role: data, note: "m∈{3..25}正規化pin（m=3..13: K2415 via K2423 PINS_ALL・m=15..25: K2423 census log.json・source属性付き）"}
  - {path: research/experiments/diag-d4d-face-2105z-20261215/output/log.json, role: data, note: "run1正本（32,678 bytes・universal層sweep/incidence/faces/vertex_onsets/relint詳細+12値census完全データ+pin照合結果・4回目実行でもbyte同一をcmp検証）"}
  - {path: research/experiments/diag-d4d-face-2105z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 5354eb8e…・stderrは環境由来node警告のみ・PIDはrunごとに異なる）"}
  - {path: research/experiments/diag-d4d-face-2105z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・pins・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族奇数mの面構造の全称決定: 頂点完全性・f-vector・Delaunay胞・relint on-setスペクトラム (D4D-FACE)

K2423（D4D-ODD-SYM）は(b,t)座標でD4d_m（m奇数≥3）のrel=26・rho²・
56頂点5型の全称頂点性（⊆方向）・頂点on-set {5:40,8:16}を機械証明したが、
面構造（頂点完全性==方向・f-vector・Delaunay胞・ach）はper-m census
m∈{3..25}のまま残置していた。本itemはこれらを全て**全奇数m≥3に対して**
決着する。中心的観察は2つ:

1. **u-アフィン化（U1）**: 未知数を(β, w := u·j)にすると、26制約の
   violationはuについてアフィンになる（g₂≡0）。Cramer解もuアフィン
   なので、C(26,4)部分系の実行可能性分類がm²の線形条件で完結する。
2. **tie補題（U2/U3/U4）**: 頂点/面重心と格子点(b,j')のtie方程式
   A·m²+B=0（A∈½Z≤0・B≤2）は、A<0ならm²≤4<9で例外を生まない。
   A=0∧B=0が恒等的tight。よってtight構造・on-setが全てm非依存。

## 1. 頂点集合の完全性（==方向・U1・K2423次課題(b)決着）

V=V₂₆（K2423 S1+S3）の頂点はrank-4のtight部分系のCramer解として
現れる。C(26,4)=14,950部分系を全列挙:

- det=0: 7,510（点を定めない・skip）。
- det≠0: 7,440。Cramer解 (β,w)=(P+uQ)/det。chosen 4制約はCramer
  構成から**恒等的tight**（u恒等式として機械検証・「特定mでのみtight」
  な候補は存在しない）。他22制約は det·2·violation(u)=g₀+u·g₁
  （g₀ = 2b'·P[0..2]+2c'·P[3]−det|b'|², g₁ = 2b'·Q[0..2]+2c'·Q[3]−det·c'²）
  で、mでの実行可能性は sdet(g₀m²+g₁) ≤ 0（m²線形）。
- 分類結果: **∞-feasible 232候補は全て56閉形式のいずれかに恒等**
  （identityMatch: P/det=β₀, Q/det=β₁c, P₃=0, Q₃/det=κ）。
  **bounded 7,208候補は全てmmax ≤ 1 < 3**（どの奇数m≥3でも実行不可能）。
  h₀=0∧h₁>0（全mで不可）もboundedに含む。falsification 0件・M*=1。
- 被覆: m∈{3..25}の各値で56閉形式の全てが≥1個のfeasible候補でhit。

K2423 S2（56点は全奇数mで頂点・⊆方向）と合わせて
**V(D4d_m)の頂点集合は全奇数m≥3でちょうど56閉形式点**。
per-m census（独立のwindow走査）も12値でvertex_count=56・正準一致。

## 2. tight/incidence構造のm独立性（U2）と面格子（U3）

パターンw=(b,c)が閉形式頂点v=(β₀,β₁c,κ)でtight ⟺
A·m²+B=0（A=b·β₀−|b|²/2, B=b·β₁c+κj'−j'²/2、格子点(b,j')対応）。
A∈½Z（β₀∈½Z³）・grid全体でB≤2（maxB=2・機械検証）より、
A<0ならm²=B/|A|≤4<9で例外mなし（例外列挙は厳密実行・0件）。
A=0∧B=0がalways-tight。**grid充足性**: tieする格子点pは
|p|≤2|v|≤2ρ（Cauchy-Schwarz）・ρ²=3/4+u/4（K2423 S4）より
|p|²≤3+1/9⟹|b|²≤3⟹b∈{−1,0,1}³、|j'|≤4（B>0要件）。
よって列挙gridは全tie候補を被覆。

⟹ **per-m tight集合==always-tight集合（全奇数m）**。よって:

- **面格子**: mask閉包から340面（56+144+114+26）・面の頂点集合・
  次元は全てm非依存。per-m直接列挙（per-m tight maskから独立再構成）が
  m∈{3..25}でuniversal構造と一致（頂点集合・次元とも）。
- **f-vector = (56,144,114,26) for ALL odd m ≥ 3**。
- **Delaunay胞 = 40単体+16交叉多面体 for ALL odd m ≥ 3**:
  頂点on-set {0}∪always集合（5点/8点）のconv。5点組は差4本の
  det≠0（整数(b,j')座標・線形同型で全m保存）で4単体、8点組は
  重心に関する4対の対蹠対+rank4で交叉多面体。胞f-vector
  (5,10,10,5)/(8,24,32,16)は標準的組合せ帰結。

## 3. relint on-setスペクトラム（U4・K2423次課題(a)/K2415(c)決着）

各面F（+V自体）の重心c_F=avg(vertices)はrelint(F)に属する（標準事実:
c_Fが真の面F'に入れば全頂点がF'に入りF'=V/F）。on-set S(c_F)は
relint(F)上で一定（標準Voronoi事実）で、tie解析（A^c∈(1/(2k))Z・
B^c≤2・例外列挙厳密実行0件）により**always-tie集合==S(c_F)・u非依存**。

**サイズは次元だけで決まる**（全奇数m≥3）:

| dim | on-set size | 個数 |
|-----|------------|------|
| 0 | 5 / 8 | 40（第二ノルム頂点）/ 16（iso頂点） |
| 1 | 4 | 144（全辺） |
| 2 | 3 | 114（全2面） |
| 3 | 2 | 26（全facet・on-setはちょうど{0, w_F}・w_Fはfacetのrelevantパターン） |
| 4（内部） | 1 | 1 |

**スペクトラム{1,2,3,4,5,8}全称確定**（ach全決定）。m∈{3,25}で
全340面の重心についてwindow完全走査のon-setと**集合単位で**一致。
facetのon-set={0,w_F}は26 relevantパターンと1:1対応（Delaunay双対）。

## 4. face_center_onset_histの構造確定（K2415/K2423出版値の説明）

K2423の`affineHullCenter`（0からaff(F)への射影足）は、面の頂点が
アフィン従属（k≥dim+2・Gram特異）のとき`solveN`がnullを返し
**先頭頂点v₀へフォールバック**する。よって出版値
{1d:1:64, 1d:4:80, 2d:2:24, 2d:5:54, 2d:8:36, 3d:5:14, 3d:8:12} は:

- 真射影: 辺144本（1d:1:64・1d:4:80）+ 三角形2-face 24枚（2d:2・k=3）
- フォールバック（=頂点on-set 5/8）: 四角形2-face 90枚（k=4・
  2d:5:54+2d:8:36）+ 全facet 26枚（k≥5・3d:5:14+3d:8:12）

の混合統計と確定。本kitは(1)出版値をpinとして正確に再現、
(2)フォールバックなしの**真射影統計**（新規）
{1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}（m∈{3..25}で同一・
per-m census）を計算、(3)重心relint規約（§3）と合わせ3規約を同一kit内で
確定した。K2466のach [2,3,4,5,8]（facet最近接サイズ≥2規約）は
重心スペクトラムから1（内部）を除く集合で、K2415規約{1,2,4,5,8}は
混合統計。**規約間の矛盾はなく、同じm非依存構造の別側面**。

## 5. per-m census（m∈{3..25}奇数12値）

rel=26・頂点56（正準一致）・rho²=(3m²+1)/4m²・f=(56,144,114,26)・
頂点on-set {5:40,8:16}・cells {5:(5,10,10,5):40, 8:(8,24,32,16):16}・
face_hist/ach（K2415規約）{1,2,4,5,8}。m∈{3..13}はK2415出版pin
（K2423 PINS_ALL経由）と、m∈{15..25}はK2423 census出版値と
全項目一致（相互検証）。per-m window on-set（独立完全走査）が
universal always-set（原点を含む）と全56頂点×12値で一致。

## 6. スコープの区別（エピステミック）

- **全称機械証明**: 頂点集合の完全性（==方向・§1）・tight/incidenceの
  m独立性（§2）・面格子・f-vector・Delaunay胞型（§2）・relint on-set
  スペクトラム{1,2,3,4,5,8}と次元別サイズ（§3）。
- **帰結として従属**（標準理論）: 面の組合次元==アフィン次元・
  胞f-vector・Delaunayタイル分割の被覆性。
- **有限census**: m∈{3..25}奇数12値のper-m完全列挙・真射影統計
  （12値で同一だが全称解析は次課題）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 7. 検証

kit: research/experiments/diag-d4d-face-2105z-20261215/
（scripts/d4d_face.js 49,530 bytes・scripts/pins.json・output/log.json
32,678 bytes・run{1,2,3}.{log,err}・MANIFEST-sha256・README.md）。
**311 checks failures=0**・3回実行stdout byte-identical
（sha256 5354eb8e…）・log.json決定論的（sha256 b6c85e18…・4回目実行で
cmp検証）。stderrは環境由来node [UNDICI-EHPA]警告のみ（PIDはrunごとに
異なる・内容は警告のみ）。純JS・依存なし・BigInt Frac・float不使用・
自己sha256。

## 8. 次課題

- (a) 真射影統計の全称化: 射影足のrelint帰属とon-set size
  {1d:1/4, 2d:2/3, 3d:2}の一般m証明（現在は12値census+構造説明）。
  【→ 決着: K2471（D4D-PROJ）。射影足p_F(M)=P/(2Δ)の記号閉形式化と
  Sturm根計数で on-set(p_F(m²))==W*_F for ALL odd m≥3（全284面）を機械証明。
  半径補題ρ²(M)≤7/9 on [9,∞)（Sturm）からon-set⊆window・β'∈{−1,0,1}³。
  S∞≤0（全7668ペア）・有界ペア6950は帯空（H_num根ゼロ）・尾ペア718は
  拡大極限帯で候補5334件全てNum>0（Sturm）・W*メンバー754件はNum≡0
  （恒等）。relint帰属はM非依存（⟸は制約多項式G_w>0のSturm機械検証・
  ⟹は3行の平均値論法）でrelint 196面（80辺+90四角+26 facet）・
  非relint 88面（64辺+24三角形）が確定。真射影統計
  {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}が全称確定】
- (b) 偶数m側（K2415定理E: f=(16,32,24,8)・4-box×16）との面構造の
  対比・統一記述（Delaunay胞・relintスペクトラムの偶数m版）。
  【→ 決着: K2427（D4D-PARITY・Part E）。偶数m≥2でrel=8パターン
  {±b_i}∪{±(2/m)u}（S1E/S3E・格子特徴づけはj偶・m非依存）・
  f=(16,32,24,8)（tight mask m非依存・14値同一）・頂点on-set=16 cell corners
  （dist²=rho²=3/4+1/m²）・relint on-set 2^(4−d)・spectrum {1,2,4,8,16}・
  64 splits全て交叉積恒等零・Delaunay胞=4-box×16。14値censusはK2466出版
  pinと全項目一致。パリティ定理（rho²=3/4+1/lcm(2,m)²・直交積⟺m偶数）も全称化】
- (c) Delaunay胞のf-vector (5,10,10,5)/(8,24,32,16) の明示的組合せ
  証明のkit内実装（現在は標準帰結として文書化のみ）。
  【→ 決着: K2471（D4D-PROJ・Part V）。単体40は重心座標関数φ_i（5×5
  厳密解）でu_T=Σ_{i∉T}φ_iのargmin==Tを全31非空部分集合で要素検証
  （全31が露出顔）・交叉16はλ(x)=G⁻¹(x−c)で16 facet+80 (S,ε)顔を要素
  検証（対蹠対を含む部分集合は平均値論法でproperになり得ない）。
  f=(5,10,10,5)/(8,24,32,16)・Euler 0・独立実装cellFvector交差検証一致】
- (d) 11×11接続は長期レーン（不変）。
