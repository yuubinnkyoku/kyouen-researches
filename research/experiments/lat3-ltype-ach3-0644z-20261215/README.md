# lat3-ltype-ach3-0644z-20261215

rank-3のach(3)={2,3,4,5,6,8}の条件付き完全決定（L-TYPE-ACH3）の
検証kit。定理の主張と手証明は知識item本文（K2386）にある。
本kitはVoronoi第二分類（L-type）の外部前提を引用のみで使い、
その条件下で5代表格子のDelaunay細分のon-setサイズcensusを
完全に認証する。

## 内容

- `scripts/lat3_ltype_ach.py`: 検証器。stdlibのみ・float不使用・
  Fraction厳密・決定論的（乱数はLCG seed固定・タイムスタンプ
  なし）。
  - (L2) Voronoiセル成長: 候補箱 |v|²≤3·Σ|bᵢ|²（relevant全体を
    包含: relevant |v|≤2ρ≤Σ|bᵢ|≤√(3Σ|bᵢ|²)）から半空間成長し、
    全頂点が全候補を満たした時点でP=∩候補=true cellと認証。
  - 完全面列挙: facets（tight集合≥3点・affine rank 2）・edges
    （active半空間対で両tightな頂点対・端点正規化）・vertices
    （3独立tight制約のbasic解・全候補充足で認証）。
  - (L1) on-set census: S(c)=cを含むVoronoiセルのowner集合で、
    tiling面の相対内部で一定・全tiling面はP(0のセル)の面の並進
    ⟹ Pの全面（facet/edge/vertex）の相対内部点でのon-setの
    censusがach(L)の完全な列挙。各faceでon-setを厳密計算
    （on-set箱 |αᵢ|²≤4|x|²·G⁻¹ᵢᵢ・空性は同一スイープで認証）。
  - 証明書類の機械検証: Euler V−E+F=2・facet中心対称・
    on-setの空性（min==R²）・relint不変性（face毎3サンプル）・
    owner membership（x−p∈P）・PARITY（on点はmod 2Lでpairwise
    distinct・K2380）・r≤8（PARITY-BOUND-ALL-LAT）・NONNEG-PAIRS
    （(q1−p)·(q2−p)≥0・K2380）・4点2次面=平行四辺形・4頂点胞
    は3次元（退化排除）・hull facets（≤8点の全3点組平面で
    one-sided列挙）・(r,F3,F4)と胞Euler・7頂点胞なし・edge on-set
    が隣接胞の面である双対性・facet ownerが隣接胞on-set内。
  - 16格子: 5代表（Z³=型A・HEXR=Z(1,0,0)+Z(½,1,0)+Z(0,0,3)=型B
    ・FCC=型C・PYR(1,1,1)=Z⊕Z⊕Z(½,½,1)=型D・BCC=型E）+
    追加3（PYR(2,1,3/2)・PYR(1,2,5/4)・RECT(2,1,3)）+ ランダム8
    （LCG seed 202612150644・entries {−2..2}/{1,2}・ガード:
    G⁻¹対角≤16・候補箱積≤200000・skipはJSONのnotesに記録）。
    ランダム格子は型判定の独立クロスチェック（型表とach集合の
    一致・同型でない基底でも同じL-typeになることの実証）。
- `output/ltype-ach3-log.json`: 実行ログ（JSON・16格子のbasis・
  f-vector・facet sizes・ach・cell types (F3,F4,F5)と胞数・
  face毎on-setサイズ・relevant count・witness r∈{2,3,4,5,6,8}の
  中心とon-set）。
- `output/run{1,2,3}.{log,err}`: 3回実行のstdout/stderr。

## 結果

- `checks=18695 failures=0`・`LATTYPEACH_OK`。
- 3回byte-identical（stdout・JSONとも）・stderr空・~4秒/run。
- 型表（全16格子で型判定とach集合が一致）:
  - 型A（cube型）: Z³・RECT(2,1,3)・RND4・RND6 ⟹ ach={2,4,8}
  - 型B（hex prism型）: HEXR・RND3 ⟹ ach={2,3,4,6}
  - 型C（FCC型）: FCC ⟹ ach={2,3,4,6}
  - 型D（PYR型）: PYR×3・RND1・RND5 ⟹ ach={2,3,4,5}
  - 型E（BCC型）: BCC・RND2・RND7・RND8 ⟹ ach={2,3,4}
- 出現するDelaunay胞の(F3,F4,F5)は全16格子で
  (8,0,6)・(6,2,3)・(4,4,0)・(6,8,0)・(5,4,1)の5種のみ。
  **7頂点胞は1つも出現しない**（K2385の28型とのcross-walk:
  rank-3で実現するtri/rect胞はこの5型のみ・open 21型は
  rank-3のDelaunay胞としては出現しない、ただしL-type前提付き）。
- witness: r=2（Z³ facet）・r=3（HEXR edge）・r=4（Z³ edge）・
  r=5（PYR vertex・K2380 PYRAMID-5の独立再現）・r=6（HEXR
  vertex）・r=8（Z³ vertex）。
- PYR(1,1,1)の胞内訳の観察: (4,4,0)×8 + (5,4,1)×10 = 18胞。
  (5,4,1)胞（四角錐）は10個で、直感的な6個（各apex軸に2個ず�）
  ではない。胞数の合計はDehn-Sommerville系的関係
  （F2=2F3+F4−2…本kitではEulerとone-sided hullで認証のみ）と
  整合し、ach集合{2,3,4,5}はK2380 censusと一致するが、
  10個という個数の理論的説明は今後課題（README開示のみで
  定理には使っていない）。

## 外部前提（引用のみ・再証明しない）

- Voronoi第二分類（L-type）: rank-3のDelaunay細分の組合せ型は
  5型（型A〜E）。G. F. Voronoi (1908/09)・Fedorov (1885)の
  5 parallelohedra。現代参照: Dutour Sikirić, Garber,
  Schürmann, Waldmann, arXiv:1507.00238, Acta Cryst. A72 (2016)
  673-683（L-type=Delaunay細分の組合せ型・Dirichlet-Voronoi
  多面体の組合せ型と一致）。本kitは5代表のcensusが型表
  （A〜Eのach）を満たすことを認証するだけで、
  「全rank-3格子が5型のいずれかに入る」ことはこの文献前提
  （item本文で条件付きとして明示）。
- 各L-type内でDelaunay細分の組合せ型（胞の(F3,F4,F5)の
  multiset）が定数であることも同前提の一部（L-typeの定義に
  よる）。代表格子を1個ずつ検証すれば型全体のcensusが定まる。

## 開発中バグ（開示・誤PASSなし・全て修正済み）

- interior点(0,0,0)のR2>0検査がstrictで、R2=0の退化basisで
  誤FAIL（>=に修正）。
- 平行四辺形検査を3次面にも適用し、vertex胞（四面体等）で
  誤FAIL（edge（2次面）のみに限定しvertexはaffine_rank==3に
  修正）。
- **Eulerバグ（最後に発見）**: edgeの重複排除キー
  (both[0], both[-1]) がソート方向 d=cross(v1,v2) の符号に依存し、
  同一edgeが(u,w)と(w,u)の2キーで二重登録。RND3/RND4で
  V−E+F=0≠2として検出（Eが+2）。端点レxicographic正規化で
  修正。列挙自体は健全で、検出前にPASSした14格子の結果は
  全て不変（Eは重複のみで過大・V/Fは正しかった）。
- ランダム格子のガード（G⁻¹対角・候補箱積）は探索爆発防止で
  skipした試行をJSON notesに記録（11件・結果に影響なし）。

## 開示

- 本kitはL-type前提の**条件下で**ach(3)の完全決定を認証する。
  L-type分類そのもの（5型の完全性）は機械検証していない
  （文献依存・item本文で条件付きと明示）。
- 16格子はrank-3の「例外的に低い」代表+ランダムであって
  全rank-3格子の列挙ではない。定理はL-type前提経由でのみ
  全格子に及ぶ。
- kitのJSON/logに知識item番号は含めない（K2378の慣例）。
