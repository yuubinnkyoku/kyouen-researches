---
id: K2386
title: "rank-3のach(3)の条件付き完全決定 L-TYPE-ACH3: 外部前提=Voronoi第二分類（rank-3のDelaunay細分のL-typeは5型A〜E・型内でDelaunay細分の組合せ型は定数）のもとでach(3)={2,3,4,5,6,8}が完全決定・特にr=7∉ach(3)（K2380予想の文献依存決着・K2385次課題(d)ルートの実施）・ONSET-FACE簡約（on集合S(c)=cを含むVoronoiセルのowner集合・tiling面の相対内部で一定・全tiling面はP(0)の面の並進⟹P全面の相対内部点のon-set censusがach(L)の完全列挙）・CANDIDATE-BOX（relevant |v|≤2ρ≤Σ|bᵢ|≤√(3Σ|bᵢ|²)で候補箱|v|²≤3Σ|bᵢ|²がrelevant全体を包含・成長停止時にP=∩候補=true cellと認証）・LTYPE5-CENSUS（型A cube={2,4,8}・型B hex-prism={2,3,4,6}・型C FCC={2,3,4,6}・型D PYR={2,3,4,5}・型E BCC={2,3,4}・16格子で型表を独立クロスチェック）・出現Delaunay胞は(8,0,6),(6,2,3),(4,4,0),(6,8,0),(5,4,1)の5種のみで7頂点胞なし（K2385の28型はrank-3では1型も出現しない・条件付き）・系: r=5⟺型D・r=8⟺型A・r=6⟺型B/C・rank-4の14=7·2のPRODUCT-DOUBLING経由は閉鎖"
kind: proposition
status: proved
topics: [geometry, multiplayer, variants, verification]
aliases: [L-TYPE-ACH3, ONSET-FACE, CANDIDATE-BOX, LTYPE5-CENSUS, ACH3-CONDITIONAL]
relations:
  - {type: depends_on, target: K2380, note: "PARITY-BOUND-ALL-LAT（r≤8・on点はmod 2Lでpairwise distinct）・NONNEG-PAIRS・CODIM2-CLASSIFY（面=非鈍角三角形/矩形）を前提として使用・census方法論（relevant候補箱・成長認証）はK2380 kitの手法のrank-3特化再実装"}
  - {type: extends, target: K2380, note: "次課題(a) rank-3のr=7の決着（条件付き・文献依存）: 5 L-type前提でach(3)={2,3,4,5,6,8}・r=7∉ach(3)・rank-4の14=7·2のPRODUCT-DOUBLING経由も閉鎖（直接14点胞はopen）"}
  - {type: extends, target: K2385, note: "次課題(d) 文献依存決着ルートを実施: 5代表censusで出現胞は5種のみ・7頂点胞なし・open 21型はrank-3のDelaunay胞としては出現しない（条件付き）・自己完結ルート（21型の組合せ的排除）の意義はL-type前提の独立検証に変化"}
  - {type: verifies, target: K2380, note: "5代表（Z³・HEXR・FCC・PYR・BCC）のachを独立実装で再現: {2,4,8}/{2,3,4,6}/{2,3,4,6}/{2,3,4,5}/{2,3,4}・PYRAMID-5のr=5 witnessも独立再現"}
  - {type: related, target: K2382, note: "EULER-CASES-7Vの枠組み（7頂点胞→(F3,F4)場合分け）と整合: rank-3で実現する胞はそもそも7頂点を持たない"}
  - {type: related, target: K2391, note: "次課題(a) rank-4正方向テストの第一歩: ASCENT 6+1（FCC八面体基底）で7∈ach(4)が決着しrank-4 openは{11,13,14,15}へ縮小・残り4値は積/ascent/monotone不可でrank-4直接構成が必要・A4/A4*代表censusはGram行列実装が必要（det class 5が平方でないため有理座標実現不可能・K2391観察）"}
  - {type: related, target: K2393, note: "次課題(a) rank-4代表censusを実施: 12格子でach(L)を完全決定（A4={2,3,4,5,6,10}・A4*={2,3,4,5}・D4*=D4={2,3,4,8}・新格子D4G={2,3,4,7,8,11,14,15,16}）・rank-4 openは{13}のみに縮小・C*=relevant全12格子一致【K2395訂正: D4Gのach={2,3,4,7,8,11,14,15,16}とwitness 3,7,11,14,15は窓バグのartifactで撤回・真のach(D4G)={2,4,8,16}・rank-4 openは{11,13,14,15}に戻る】"}
artifacts:
  - {path: research/experiments/lat3-ltype-ach3-0644z-20261215/scripts/lat3_ltype_ach.py, role: verifier, note: "5代表+追加3+ランダム8=16格子のVoronoiセル完全成長・面完全列挙・on-set census・証明書類検証（Euler・中心対称・relint不変性・PARITY・NONNEG・mod 2L・7頂点胞なし・双対性）・stdlibのみ・float不使用・Fraction厳密・決定論的LCG"}
  - {path: research/experiments/lat3-ltype-ach3-0644z-20261215/output/ltype-ach3-log.json, role: data, note: "LATTYPEACH_OK checks=18695 failures=0・16格子のach・f-vector・facet sizes・cell types (F3,F4,F5)と胞数・face毎on-set・witness r∈{2,3,4,5,6,8}・3回byte-identical・stderr空"}
  - {path: research/experiments/lat3-ltype-ach3-0644z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# rank-3 の ach(3) の条件付き完全決定 (L-TYPE-ACH3)

K2380次課題(a)（rank-3のr=7の決着）を、K2385次課題(d)が指名した
文献依存ルート（Voronoi第二分類による外部照合）で実施した。
**外部前提(P1)を認めれば ach(3) = {2,3,4,5,6,8} が完全決定され、
r=7 ∉ ach(3)**。本itemの定理はすべて(P1)条件下の条件付き決定で
あり、(P1)自体は引用のみで再証明しない。

## 外部前提（引用のみ・再証明しない）

- **(P1) Voronoi第二分類（L-type）**: rank-3格子のDelaunay細分の
  組合せ型（L-type）はちょうど5型（本itemでは型A〜Eと呼ぶ）で、
  各L-type内でDelaunay細分の組合せ型（各胞の組合せ型のmultiset）
  は定数である。古典的参照: G. F. Voronoi (1908/09)・
  E. S. Fedorov (1885)（3次元parallelohedraは5種）。現代参照:
  Dutour Sikirić, Garber, Schürmann, Waldmann,
  "The complete classification of five-dimensional
  Dirichlet-Voronoi polyhedra of translational lattices",
  arXiv:1507.00238, Acta Cryst. A72 (2016) 673-683
  （L-type = Delaunay細分の組合せ型・次元3のDirichlet-Voronoi
  多面体の組合せ型は5種）。
- (P1)の帰結として、5型の代表格子を1個ずつ完全censusすれば
  全rank-3格子のach(L)が定まる（型内でachは不変）。

## 手証明（self-contained・外部依存なし）

1. **ONSET-FACE簡約**: 格子LのVoronoi分解（胞P_p = p+P・Pは0の
   セル）に対し、点cのon集合 S(c) = {p ∈ L : |c−p| = min_q |c−q|}
   は **cを含む全Voronoiセルのowner集合 p** に一致する。
   cがtiling面F（ある胞の面の並進）の相対内部にあるとき、
   各owner p ∈ S(c)に対し距離差 |c−p|²−|c−p'|² はcの仿射関数で
   あってF上で符号一定（pがownerであることはF内の開集合で
   不変・境界ではownerが増えうる）ので **S はrelint(F)上で一定**。
   全tiling面はPの面の並進（格子の並進対称性）なので、
   **ach(L) = { S(c) : c ∈ relint(F), F はPの面 } の像**。
   各面のon-setサイズはrelint点1個（kitは3サンプルで不変性も
   検証）で計算すればよい。∎
2. **CANDIDATE-BOX（relevantの有限性と成長認証）**: Pのfacetの
   法線v（relevant vector）はcovering半径ρに対し |v| ≤ 2ρ
   （facetの中心m=v/2はPの境界点なので|m| ≤ ρ・|v|=2|m|）。
   ρ ≤ (1/2)Σ|bᵢ|（任意のxはある胞p+Pに含まれ|x−p| ≤
   max_i |bᵢ| ≤ Σ|bᵢ|）。よって **relevant |v| ≤ Σ|bᵢ| ≤
   √(3·Σ|bᵢ|²)** で、候補箱 |v|² ≤ 3·Σ|bᵢ|² がrelevant全体を
   包含する（K2380 census方法のrank-3特化）。双対基底表示で
   候補は有限列挙できる。成長手続き: 候補半空間
   H_v = {x : x·v ≤ |v|²/2} を頂点がどの候補にも違反しなく
   なった時点で止めると、P = ∩(active ∪ 違反なし候補) が
   true cell（違反候補は冗長・kitは全頂点×全候補の直接検査で
   認証）。∎
3. **ONSET-BOX（on集合の有限列挙）**: cから距離 ≤ |c| の格子点
   α = Σαᵢbᵢ は |αᵢ|² ≤ 4|c|²·(G⁻¹)ᵢᵢ（GはGram行列・
   αᵢ = b*ᵢ·α・|b*ᵢ·α| ≤ |b*ᵢ||α| ≤ 2|b*ᵢ||c|・
   |b*ᵢ|²=(G⁻¹)ᵢᵢ）。on集合はこの箱の有限探索で完全列挙され、
   空性（min距離 == R²・それ以外は厳格に大）は同一スイープで
   認証される。∎

## LTYPE5-CENSUS（機械検証・kit lat3-ltype-ach3-0644z）

5代表のcensus結果（f-vector・ach・Delaunay胞の(F3,F4,F5)と個数・
全てkit認証・K2380の21格子censusと一致）:

| 型 | 代表格子 | f(P) | ach | Delaunay胞 |
|---|---|---|---|---|
| A | Z³ | (8,12,6) | {2,4,8} | cube (8,0,6) ×8 |
| B | HEXR=Z(1,0,0)+Z(½,1,0)+Z(0,0,3) | (12,18,8) | {2,3,4,6} | 三角柱 (6,2,3) ×12 |
| C | FCC | (14,24,12) | {2,3,4,6} | 四面体 (4,4,0) ×8 + 八面体 (6,8,0) ×6 |
| D | PYR(1,1,1)=Z²+Z(½,½,1) | (18,28,12) | {2,3,4,5} | 四面体 ×8 + 四角錐 (5,4,1) ×10 |
| E | BCC | (24,36,14) | {2,3,4} | 不等四面体 (4,4,0) ×24 |

**定理（条件付き・(P1)のもとで）**: **ach(3) = {2,3,4,5,6,8}**。
特に **r=7 ∉ ach(3)**。
証明: (P1)より任意のrank-3格子は5型のいずれかで、achは型内で
定数。5代表のcensus（上表・kit機械検証）の和集合は
{2,3,4,5,6,8}で、7はどの型でもon-setサイズとして現れない
（kit: 16格子の全面のon-set census・7頂点胞なし検査）。
下界 ach(3) ⊇ {2,3,4,5,6,8} はK2380 R3-ACH-WITNESSと同じ
witness（kitが各r∈{2,3,4,5,6,8}の中心・on集合・空性を認証）。
上界 ach(3) ⊆ {2,…,8} はK2380 PARITY-BOUND-ALL-LAT。∎

**系（条件付き）**:
- **r=5 ∈ ach(3) ⟺ 型D**（PYR型）。他の4型では5は現れない。
- **r=8 ∈ ach(3) ⟺ 型A**（cube型）。
- **r=6 ∈ ach(3) ⟺ 型Bまたは型C**。
- **rank-4の14 = 7·2**: PRODUCT-DOUBLING（K2380）による
  14∈ach(4)の経由は閉じた（7∉ach(3)なので）。rank-4の直接の
  14点Delaunay胞の可能性はopenのまま（K2380次課題(c)の
  {7,11,13,14,15}非分解経由openと整合）。

## K2385の28型とのcross-walk（条件付き）

16格子に出現したDelaunay胞の(F3,F4,F5)は
**cube (8,0,6)・三角柱 (6,2,3)・四面体 (4,4,0)・八面体 (6,8,0)・
四角錐 (5,4,1) の5種のみ**で、7頂点胞は1つも出現しない。
K2385が完全列挙した7頂点tri/rect多面体の28型は、rank-3の
Delaunay胞としては（(P1)のもとで）**1型も実現しない**。
K2385のopen 21型への組合せ的フィルタ（(a)(b)(c)(e)）は、
その意義が「r=7の不在証明」から「**(P1)の独立検証・
前提を外した自己完結証明**」に変わった（型Dの(5,4,1)胞は
5頂点で7頂点胞の議論の外・四角錐faceは矩形1つでRECT-TAU等の
検証対象として残る）。

## 観察（定理には未使用・開示）

- **PYR型の四角錐胞は10個**: 型D代表の胞内訳は四面体×8+
  四角錐(5,4,1)×10=18胞。「各apex軸に2個ずつで6個」という直感
  は誤りで、実際は10個。ach={2,3,4,5}（K2380一致）には影響
  しないが、胞個数の理論的説明（型DのDelaunay細分の組合せ論）は
  今後課題。kitは胞Euler・one-sided hull・双対性でこの10を認証。
- ランダム8格子（LCG・ガード付き）は型A/D/E/Bに分類され、
  型表とachの予測が独立に一致（同型でない基底でも同じL-typeに
  なることの実証・RND4/RND6はZ³と組合せ型一致でach={2,4,8}）。

## grade と次課題

- grade: ONSET-FACE・CANDIDATE-BOX・ONSET-BOXは手証明（初等・
  外部依存なし）。censusはkit機械検証（Fraction厳密・
  checks=18695 failures=0・3回byte-identical・stderr空・~4秒/run）。
  **定理全体は外部前提(P1)付きの条件付き決定**であり、(P1)の
  検証（5型の完全性・型内不変性）はしていない。K2382/K2385の
  組合せ的排除（7型・自己完結）と本item（条件付き・全型一括）は
  独立ルートで同じ結論に到達（相互整合）。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・
  PC到達不可（scheduled task実行）。
- 意義: rank-3のachが（文献前提込みで）**完全決定**された最初の
  例。K2380の予想ach(3)={2,3,4,5,6,8}が確定し、r=7という最後の
  open値が（条件付きで）閉じた。K2385次課題(d)の指名ルートを
  実施したことで、fast-laneのr=7探索は「前提の独立検証」と
  「rank-4の残り値」に焦点移動できる。
- 次課題:
  (a) **rank-4の代表census**: A4・A4*・D4*等の代表格子で
      ach(4)の{7,9,11,13,14,15}の正方向テスト（K2380次課題(c)の
      続き・14は本決着でPRODUCT経由が閉じたので直接胞のみ）。
      rank-4のL-type分類（2226型・arXiv:1507.00238）は重いので
      代表censusから。【→ K2393: 実施済み（12格子・A4/A4*の
      高次元整数座標実装込み）・11,14,15∈ach(4)が決着し
      rank-4 openは{13}のみ【K2395訂正: 撤回・rank-4 openは{11,13,14,15}に戻る】】
  (b) **(P1)の軽い独立検証**: 5型の代表間の遷移（二次形式の
      還元論法）をrank-3パラメータ空間の分解として再実装する
      長期レーン候補。K2385 open 21型の組合せ的排除（自己完結
      ルート）も並行。
  (c) **PYR型の胞数10の説明**: 型DのDelaunay細分の組合せ構造の
      導出（四角錐10個の配置の対称性解析）。
  (d) **ach(3)のr人対戦側への接続**: K2380次課題(d)のwitness
      構造（四面体/ピラミッド/八面体/立方体/三角柱）がrank-3で
      過不足なく確定したので、r人同着witnessの十分条件を型
      ごとに定式化。
