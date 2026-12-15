# diag-d4d-face-2105z-20261215 (K2469): D4d族奇数mの面構造の全称決定 — 頂点集合の完全性(==方向)・f-vector・Delaunay胞・relint on-setスペクトラムの全称機械証明

## スコープ

K2423（D4D-ODD-SYM）はD4d_m = D4 + Z·(1/m)δ（δ=(1,1,1,1), m奇数 ≥ 3）の
Voronoi構造のうち rel=26・rho²・56頂点5型の全称頂点性（⊆方向）・頂点on-set
{5:40,8:16} を全称機械証明し、次課題として
(a) ach全決定・(b) 頂点集合の完全性(==方向)の全称化・
(c) f-vector (56,144,114,26) とDelaunay胞 {40単体+16交叉多面体} の全称化
を残置した（いずれもper-m census m∈{3..25}のみ）。K2466（D4D-ALLM）も
次課題(a)「奇数mの f・ach・胞型の全称決定」を残置。本kitはこの3課題を
**全奇数m ≥ 3に対して**決着する:

1. **(b)決着・U1 sweep（==方向）**: C(26,4)=14,950の4制約部分系全列挙。
   (β, w=u·j) を未知数にすると制約のviolationsは**uについてアフィン**
   （g₂≡0・K2423のS1/S3と同じ線形化）。det≠0の7,440候補のうち
   ∞-feasibleは232で**全て56閉形式のいずれかに恒等**（P/det=β₀,
   Q/det=β₁c, P₃=0, Q₃/det=κ）、残り7,208はboundedでmmax ≤ 1 < 3
   （全奇数m ≥ 3で実行不可能）。falsification 0件・M*=1。
   K2423 S2（⊆方向）と合わせて **V(D4d_m)の頂点集合は全奇数m ≥ 3で
   ちょうど56閉形式点**（初の全称完全性証明）。
2. **(c)決着・U2 incidence + 面格子**: パターンwが閉形式頂点でtight
   ⟺ always-tight（tie方程式 A·m²+B=0・A ∈ ½Z, B ≤ 2 補題（grid全体で
   機械検証・maxB=2）・A<0ならm² ≤ 4 < 9 で例外mなし・例外列挙0件）。
   ⟹ per-m tight集合 == always-tight集合（全奇数m）⟹ **面格子・
   f-vector (56,144,114,26)・Delaunay胞 {40単体+16交叉多面体} は
   m非依存**（U3: on-set 5点組はアフィン独立4単体・8点組は4対の対蹠対
   +rank 4の交叉多面体・いずれも整数(b,j')座標でm非依存に検証）。
3. **(a)決着・U4 relint on-setスペクトラム**: 全340面（+内部）の重心
   c_F = avg(vertices) ∈ relint(F)（標準事実: 全頂点に正重み・真の面は
   全頂点を含む）に対し on-set S(c_F) = always-tie集合（u非依存・例外m
   なし・A^c ∈ (1/(2k))Z と B^c ≤ 2 で例外列挙は厳密実行・0件）。
   **スペクトラム {1,2,3,4,5,8} が全称確定**し、サイズは次元だけで決まる:
   dim0: 5(×40)/8(×16)・dim1: 4(×144・全辺)・dim2: 3(×114・全2面)・
   dim3: 2(×26・全facet・on-setはちょうど{0, w_F}でw_Fはfacetの
   relevantパターン)・内部: 1。

## 手法（K2423の(b,t)座標を承継）

β_k = x·B_k, τ = x·U4, j = τ·m, u = 1/m²。格子: β ∈ Z³, j ≡ Σβ (mod 2)。
26 relevantパターン: T:(0,0,0;±2)×2, E:(s;0)×12, S:(±e_i;±1)×12
（K2423 S1+S3で全称relevance済み・V = V₂₆）。閉形式頂点56点は
β = β₀ + β₁c·u, j = κ（κ ∈ {0,±½,±1}・5型 t1..t5 = 8+8+8+8+24）。

- **U1の線形化（本kitの中心的観察）**: 未知数を(β, w := u·j)にすると、
  制約 b·β + w·c ≤ |b|²/2 + u·c²/2 の左辺はuについてアフィン。
  Cramer解 (β, w) = (P + u·Q)/det（uアフィン）を代入すると
  det·2·violation(u) = g₀ + u·g₁（g₂ ≡ 0）。m での実行可能条件は
  sdet·(g₀m² + g₁) ≤ 0 という**m²の線形条件**。分類は自明:
  h₀ < 0（又はh₀=0∧h₁≤0）⟹∞-feasible・h₀ > 0 ⟹ m² ≤ −h₁/h₀
  （bounded）・h₀=0∧h₁>0 ⟹ 全mで不可。chosen 4制約はCramer構成から
  **恒等的tight**（機械検証・chosenTightBad=0）なので「特定mでのみtightな
  候補」は存在しない。
- **tie解析補題（U2/U3/U4共通）**: 頂点/面重心と格子点 (b, j') のtieは
  A·m² + B = 0（A = b·β₀ − |b|²/2 ∈ (1/2)Z ≤ 0, B = b·β₁c + κj' − j'²/2）。
  grid全体で **B ≤ 2**（maxB=2・機械検証）。A < 0なら |A| ≥ 1/2 より
  m² ≤ 4 < 9 で例外なし。面重心は A^c ∈ (1/(2k))Z まで下がるため
  例外列挙（m² = B/|A| が奇数平方になるケース）は厳密実行し**0件**。
- **grid充足性**: tieする格子点 p は |p| ≤ 2|c| ≤ 2ρ（Cauchy-Schwarz）・
  ρ² = 3/4+u/4（K2423 S4）より |p|² ≤ 3+1/9 ⟹ |b|² ≤ 3 ⟹
  b ∈ {−1,0,1}³。|j'| は B > 0 要件から |j'| ≤ 4（always-tieは
  jRangeOK検証済み）。よって列挙grid b ∈ {−1,0,1}³ × j' ∈ [−8,8]
  （パリティ付き）は全てのtie候補を被覆。

## 発見: K2415/K2423出版の face_center_onset_hist は混合統計

K2423の `affineHullCenter` は、面の頂点がアフィン従属（k ≥ dim+2・
Gram特異）のとき `solveN` がnullを返し**先頭頂点v₀へフォールバック**する。
よって出版値
{1d:1:64, 1d:4:80, 2d:2:24, 2d:5:54, 2d:8:36, 3d:5:14, 3d:8:12} は

- 真射影（0からaff(F)への射影足）: 辺144本（64+80）と三角形2-face 24枚
  （2d:2・k=3でGram非特異）
- フォールバック（v₀のon-set = 頂点on-set 5/8）: 四角形2-face 90枚
  （k=4・2d:5/8）と全facet 26枚（k≥5・3d:5/8）

の混合。本kitは(1)この出版値をpinとして**正確に再現**し、(2)フォールバック
なしの**真射影統計（新規・m非依存）**
{1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}
を計算した。3規約（重心relint {1,2,3,4,5,8}・真射影 {1,2,3,4}（dim≥1）・
K2415混合 {1,2,4,5,8}）が同じkit内で並列確定したことで、K2466次課題(c)
のach規約差（K2405/K2466のfacet最近接サイズ [2,3,4,5,8] vs K2415の
bisectorcount {1,2,4,5,8}）の関係も確定: いずれも同じm非依存構造の
異なる側面で矛盾なし。

## per-m census（有限・完全window・exact BigInt・m∈{3..25}奇数12値）

全12値で rel=26・頂点56（閉形式と正準一致）・rho²=(3m²+1)/4m²・
f=(56,144,114,26)・頂点on-set {5:40,8:16}・cells {5:(5,10,10,5):40,
8:(8,24,32,16):16}・face_hist/ach（K2415規約）{1,2,4,5,8}。
m∈{3..13}はK2415出版pin（K2423 PINS_ALL経由）と全項目一致・
m∈{15..25}はK2423 census出版値と全項目一致（相互検証）。
per-m直接面列挙（tight maskから独立に面格子・affineDimを再構成）が
universal面格子・f-vector・次元と全12値で一致。

## 検証・実行

- 純JS・依存なし・決定論的・BigInt Frac（float不使用）・自己sha256。
- **311 checks failures=0**。3回実行でstdout byte-identical
  （sha256 5354eb8e…）・log.jsonも決定論的（sha256 b6c85e18…・4回目で
  cmp検証）。stderrは環境由来のnode [UNDICI-EHPA]警告のみ（PIDはrun間
  で異なるためerrファイルのsha256はrunごとに異なる・内容は警告のみ）。
- per-m window on-set（独立経路: windowDK完全走査）がuniversal
  always-set（原点含む）と全56頂点×12値で一致・面重心on-setは
  m∈{3,25}で全340面について集合単位で一致。

## スコープの区別（エピステミック）

- **全称機械証明**: 頂点集合の完全性（==方向・U1 sweep・K2423(b)決着）・
  tight/incidence構造のm独立性（U2）・面格子・f-vector・Delaunay胞
  （U3・K2423(c)決着）・relint on-setスペクトラム {1,2,3,4,5,8} と
  次元別サイズ（U4・K2423(a)/K2415(c)決着）。
- **有限census**: m∈{3..25}奇数12値のper-m完全列挙（9値は既存pin一致・
  m∈{21,23,25}はK2423出版値一致）。**真射影統計
  {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26} はper-m census**
  （12値でbyte同一だが射影足のon-set全称解析は今後課題）。
- **帰結として従属**: Delaunayタイル分割の被覆性（標準Delaunay理論）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## ファイル

- scripts/d4d_face.js: 検証kit本体（49,530 bytes・sha256 628b2a97…）
- scripts/pins.json: m∈{3..25}正規化pin（K2415/K2423出版値・source属性付き）
- output/log.json: run1正本（32,678 bytes）+ run{1,2,3}.{log,err}
- MANIFEST-sha256: sha256 manifest
