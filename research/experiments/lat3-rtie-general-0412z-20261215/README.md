# lat3-rtie-general-0412z-20261215 (K2380 kit)

ランク 3 以上の一般格子での exact r-tie（空球の on 集合サイズ r）の理論と
census。手証明 6 本（NONNEG-PAIRS / FACE-REDUCTION / PARITY-BOUND-ALL-LAT /
MONOTONE / PRODUCT-DOUBLING / RECT-POWERS / PYRAMID-5、item K2380 に記載）の
各構造・系・witness の機械検証と、2D 7 格子・3D 11 格子・4D 3 格子の
Voronoi 面完全 census（lattice ごとの達成 r 集合の厳密決定）で構成する。
stdlib のみ・float 不使用・Fraction のみ・決定論的・乱数不使用。

## 実行方法

```
python3 scripts/lat3_rtie.py
```

約 2 分/回。JSON 1 行 → `LAT3RTIE_OK checks=16241 failures=0` を stdout。
3 回実行して byte-identical（log sha256 f94981be…）・stderr 空
（`output/run{1,2,3}.{log,err}`・`output/lat3-rtie-log.json`）。

## 方法（census の完全性）

各格子について:

1. **認証済み候補箱**: relevant vector は |v| ≤ 2ρ ≤ Σ|b_i| ≤
   √(n·Σ|b_i|²)（被覆半径の初等上界+Cauchy-Schwarz）。係数は双対基底で
   |c_i|² ≤ (n·Σn2(b_i))·n2(b*_i)。全候補（短ベクトル）を有限列挙。
2. **Voronoi 胞の反復成長**: F₀ = (±基底) ∪ (最小ベクトル) から半空間交わり
   P(F) を作り、頂点がどの候補半空間にも違反しなくなるまで違反 vector を
   F に追加。候補が全 relevant vector を含むので、終了時 P = Voronoi 胞が
   厳密に成立（非拘束半空間は交わりを変えない）。
3. **頂点**: F の n 部分集合を厳密解法（Fraction ガウス消去）で解き、
   全 F 半空間で実行可能なもの。
4. **面**: m = 1..n−1 の各 m 部分集合（法線独立）について、全 m 超平面上の
   胞頂点を集め、アフィンスパン次元が n−m なら面の頂点平均=相対内部点と
   して on 集合を計算（認証済み箱で全格子点を列挙）。重複は
   (codim, sorted on-set) で除去。胞の全ての面はこの経路で尽くされるので、
   **lattice の on 集合は全て胞の面の並進として現れ、ach は完全**。
5. **各面の検査**: on 点の格子所属・等距離・空性（認証済み箱）・
   NONNEG-PAIRS・mod 2L で pairwise distinct・r ≤ 2^n・
   アフィンスパン次元 ≤ codim（FACE-REDUCTION）・codim 2 では
   r ≤ 4・r=4 は矩形・r=3 は非鈍角三角形。

on 集合列挙の認証済み箱: |p−c| ≤ |c|+R ⟹ |p|² ≤ 2(|c|²+R²)、
係数は |c_i|² ≤ 2(|c|²+R²)·n2(b*_i)。

## Parts

- **A: NONNEG 恒等式**。|q1+q2−p−c|² = R²+2(q1−p)·(q2−p)（代数恒等式）を
  固定有理球面配置（単位球+非原点中心）で全 triple 検証。
- **B〜E: census**（2D: Z²・L_e・L_d・unimodular shear・非矩形 3 格子 /
  3D: Z³・rect(2,1,3)・BCC・FCC・PYR(1,1,1)・PYR(2,1,3/2)・PYR(1,2,5/4)・
  hex2×Z・parity2・generic 2 格子 / 4D: Z⁴・D4・PYR(1,1,1)⊕Z）。
  結果（ach = その格子で達成可能な r ≥ 2 の集合）:
  Z² {2,4}・L_e {2,4}・L_d {2,4}・unimod {2,4}・R2_gen×3 {2,3}
  （K2376/K2379 と独立実装で一致）;
  Z³ {2,4,8}・rect213 {2,4,8}・BCC {2,3,4}・FCC {2,3,4,6}・
  PYR×3 {2,3,4,5}・hex2×Z {2,3,4,6}・parity2 {2,3,4}・
  gen1 {2,3,4,5}・gen2 {2,3,4,6};
  Z⁴ {2,4,8,16}・D4 {2,3,4,8}・PYR111xZ {2,3,4,5,6,8,10}。
- **F: 明示 witness の認証済み検証**（census と独立の直接検査）:
  BCC r=3（c=(½,⅛,⅛)）・FCC r=3（c=(¾,¼,¼)）・r=4（c=(½,½,½)）・
  r=6（c=(1,0,0) 八面体 {(0,0,0),(2,0,0),(1,±1,0),(1,0,±1)}）・
  Z³ r=8（立方体）・PYRAMID-5 パラメトリック 6 例（(a,b,h) =
  (1,1,1),(2,1,3/2),(1,2,5/4),(3,1,2),(1,3,2),(2,3,2)・R² 恒等式両方）・
  hex2×Z r=6（2D Delaunay 三角形×{0,h} の三角柱・c=(½,3/8,5/2)）・
  D4 r=8 両ホール型（16-cell）・D4 codim-3 edge r=4・
  MONOTONE 埋め込み（PYR(1,1,1)⊕Z で r=5・c=(½,½,¼,¼)）。

## 主結果（詳細は K2380 item）

- **ach(3) ⊇ {2,3,4,5,6,8}**（2=facet・3=BCC/FCC edge・4=disphenoid/四面体・
  5=PYRAMID-5・6=FCC 八面体・hex2×Z 三角柱・8=Z³ 立方体）と
  **ach(3) ⊆ {2,…,8}**（PARITY-BOUND-ALL-LAT）。**r=7 は open**
  （11 格子の census で不発見。予想: ach(3) = {2,3,4,5,6,8}）。
- **ach(4) ∋ 10**（PYRAMID-5 の PRODUCT-DOUBLING 5·2: PYR⊕Z の
  頂点 c=(½,½,¼,½) で on 集合 = ピラミッド 5 点×{0,1}）。
  予想通り ach(PYR111xZ) = {2,3,4,5}∪{4,6,8,10} = {2,3,4,5,6,8,10}
  が census で厳密確認（MONOTONE+PRODUCT-DOUBLING の完全一致）。
- **D4 = {2,3,4,8}**: パリティ上界 16 に届かない最初の rank-4 実例
  （Z⁴ は 16 を達成）。D4 の codim-2 面は 3-tie のみ（24-cell の 2 面は
  三角形）。
- **RECT-POWERS**: 矩形格子 rank-n の ach = {2^j}（Z²/L_e/L_d/unimod/
  rect213/Z³/Z⁴ で assert）。
- **FACE-REDUCTION**: codim-k 面の on 集合はランク ≤ k の coset 断面の
  空内接配置（全 census 面でアフィンスパン検査）。codim-2 では
  r ≤ 4・r=4 ⟺ 矩形・r=3 ⟺ 非鈍角三角形（全 census 面で構造検査）。
- **PYRAMID-5 は対称族に限らない**: generic 格子
  L = Z(1,0,0)+Z(0,1,0)+Z(1/3,1/5,1) も ach ∋ 5（単位正方形の真上で
  中心から外れた apex。on 集合 {(0,0,0),(±1,0/−1…) 底面正方形+apex
  (−2/3,−4/5,1)・中心 (−½,−½,139/450)）。一般の off-center 条件は次課題。

## 開発中バグの開示（いずれも kit 自身の check が検出、誤 PASS なし）

1. **float 混入**: PYRAMID-5 の c_z 計算で `(a*a+b*b)/4` が Python の
   float 除算になり (a,b)=(2,1) で float が Fraction 比較に漏出
   （equidist/onset/R² 恒等式が FAIL）。`F(a*a+b*b,4)` に修正。
   R² 恒等式検査でも同様の float 除算が残っており別箇所で FAIL→修正。
2. FCC r=6 witness の手計算誤り: (1,±1,±1) 型は奇和で FCC に非所属。
   正しくは {(0,0,0),(2,0,0),(1,±1,0),(1,0,±1)}。in-L 検査が検出。
3. D4 第 2 ホールの witness を 12 点と誤記（距離計算誤り）。正しくは
   8 点の 16-cell。equidist/parity が検出。
4. D4 の「hole 間 edge で r=5」は手解析の内積計算誤り（(1,1,1,1)·d = −1
   ≠ 0）。真の on 集合は 4 点。equidist が検出。
5. hex2×Z の 2D 外心を (½,¾) と誤記（正しくは (½,3/8)）。equidist が検出。
6. Part A の非原点中心球面の合成点に +½ を使ってしまい球面から外れて
   いた（正しくは +3/2）。恒等式検査自体が検出。

## 決定論性

乱数不使用。列挙順は itertools.product/combinations で固定、出力は
sort_keys JSON。float 全面禁止（Fraction と整数のみ）。3 回実行で
byte-identical・stderr 空。
