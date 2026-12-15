---
id: K2380
title: "ランク3以上の一般格子のexact r-tie主要分類 LAT3-RTIE-GENERAL: NONNEG-PAIRS（空球on集合の任意のpに対し(q1−p)·(q2−p) ≥ 0・全ランク全格子・q1+q2−p∈Lの空性から数行）・FACE-REDUCTION（codim-k面のon集合はランク≤k部分格子cosetの空内接配置・系: codim-2面はr≤4でr=4⟺矩形・r=3⟺非鈍角三角形・任意Delaunay胞の面は非鈍角三角形か矩形のみ）・PARITY-BOUND-ALL-LAT（任意ランクn格子でr ≤ 2^n・on点はmod 2Lでpairwise distinct）・MONOTONE（ach(k)⊆ach(n)・¼シフト直和埋め込み）・PRODUCT-DOUBLING（ach(L⊕Z^m) ⊇ 2^m·ach(L)・½シフト）・RECT-POWERS（矩形格子rank-nのach={2^j}・K2377のZ^n版の一般化）・PYRAMID-5（L(a,b,h)=Za⊕Zb⊕Z(a/2,b/2,h)でh²>(a²+b²)/4なら5点空球・k-level証明）・ach(3)⊇{2,3,4,5,6,8}（3=BCC/FCC edge・4=disphenoid・5=PYRAMID-5・6=FCC八面体・hex2×Z三角柱・8=Z³立方体）⊆{2,…,8}でr=7のみopen・ach(4)∋10（5·2・PRODUCT-DOUBLING）・D4={2,3,4,8}で16不達成・2D/3D/4D完全census（Voronoi面列挙・認証済み箱・21格子）"
kind: proposition
status: proved
topics: [geometry, multiplayer, variants, verification]
aliases: [LAT3-RTIE-GENERAL, NONNEG-PAIRS, FACE-REDUCTION, CODIM2-CLASSIFY, PARITY-BOUND-ALL-LAT, MONOTONE-ACH, PRODUCT-DOUBLING, RECT-POWERS, PYRAMID-5, R3-ACH-WITNESS, R4-ACH-10, D4-CENSUS, PYR-OFFCENTER]
relations:
  - {type: extends, target: K2379, note: "次課題(b) rank≥3一般格子側の主要部を決着: FACE-REDUCTION・PARITY-BOUND-ALL-LAT・PYRAMID-5・ach(3)⊇{2,3,4,5,6,8}・r=7はopen・ach(4)∋10・D4 census"}
  - {type: extends, target: K2377, note: "次課題(b) rank-3+側・備考7の厳密化: on集合の層=Voronoi面の一般格子版をFACE-REDUCTIONとして証明・RECT-POWERSで矩形格子一般へ拡張"}
  - {type: generalizes, target: K2376, note: "PARITY-BOUND-ALL-LATはK2376 PARITY-BOUND（Z^nでr≤2^n）を任意格子に一般化（K2379がrank-2で観察した弦中点+L/2L類数論法の全ランク版）"}
  - {type: generalizes, target: K2377, note: "RECT-POWERS: R-TIE-ZN-ALLNの{2^k}分類がZ^nでなく直交基底格子全般で成立（Voronoi箱面のon集合=部分箱頂点）"}
  - {type: verifies, target: K2379, note: "RANK2-DICHOTOMYの値を独立実装（Voronoi面完全列挙ルート vs 丸め積・円辞書ルート）で再現: 矩形{2,4}・非矩形{2,3}・4-tie矩形構造・3-tie非鈍角構造"}
  - {type: verifies, target: K2377, note: "Z^nの値を独立実装で再現: Z²{2,4}・Z³{2,4,8}・Z⁴{2,4,8,16}（Voronoi面ルート・別実装）"}
  - {type: related, target: K2391, note: "ASCENT (SHIFT-APEX): MONOTONE・PRODUCTと独立の第3の成長機構 r∈ach(n−1)⟹r+1∈ach(n) が発見され、7∈ach(4)（rank-4 open {7,11,13,14,15}の初決着）・11,13,17∈ach(5)・14,19,21,33∈ach(6) が新規決着・rank-4 openは{11,13,14,15}へ"}
  - {type: related, target: K2393, note: "rank-4代表12格子census LAT4-ACH-CENSUS: D4={2,3,4,8}を再現しD4*も同値（Voronoi 24-cell）・新格子D4G=D4+Z(¼⁴)で11,14,15∈ach(4)が決着しrank-4 openは{13}のみ・ach(4)⊇{2,…,12,14,15,16}【K2395訂正: D4Gのachとwitness 3,7,11,14,15はon-set窓バグのtruncation artifactで撤回・真のach(D4G)={2,4,8,16}・rank-4 openは{11,13,14,15}に戻る】"}
artifacts:
  - {path: research/experiments/lat3-rtie-general-0412z-20261215/scripts/lat3_rtie.py, role: verifier, note: "認証済み候補箱+Voronoi胞反復成長+面完全列挙のcensus検証器・stdlibのみ・float不使用・決定論的"}
  - {path: research/experiments/lat3-rtie-general-0412z-20261215/output/lat3-rtie-log.json, role: data, note: "LAT3RTIE_OK checks=16241 failures=0・21格子のach・codim別r・3回byte-identical"}
  - {path: research/experiments/lat3-rtie-general-0412z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# ランク3以上の一般格子の exact r-tie 主要分類 (LAT3-RTIE-GENERAL)

K2379(b)/K2377(b)のrank≥3側を決着する主要部を確立する。定義は
K2376/K2377/K2379と同じ: exact r-tie = 境界にちょうどr個の格子点を持ち
内部に1つも格子点を含まない球。格子L（任意ランク）の ach(L) = Lで
達成可能なr（≥2）の集合。on集合 = 球の境界上の格子点全体。

## 命題（手証明）

1. **NONNEG-PAIRS（全ランク・全格子）**: 空球（中心c・半径²R²）の
   on集合Sの任意のp,q1,q2 ∈ Sに対し **(q1−p)·(q2−p) ≥ 0**。
   証明: q1+q2−p ∈ L。a=q1−p, b=q2−p, d=c−pとすると
   |a−d|²=|b−d|²=|d|²=R²より|a|²=2a·d・|b|²=2b·dなので
   |a+b−d|² = |d|²+2a·b = R²+2a·b。空性より ≥ R² ⟹ a·b ≥ 0。∎
   （kit part Aが恒等式を認証、全census on集合で非負性を検査。）
2. **FACE-REDUCTION（全ランク・全格子）**: cがVoronoi分解の
   codim-k面Fの相対内部にあるとき、S=V(c)の差ベクトル
   {q−p}は次元δ ≤ kの部分空間Dを張り、S ⊆ p+D（アフィン次元δ）、
   Dは格子ベクトルで張られるのでL'=D∩Lはランクδ部分格子で
   S ⊆ p+L'（coset）。よってSはランク≤kのcoset断面での空内接
   球面配置に帰着する。証明: 等距離条件
   (q−p)·x = (|q|²−|p|²)/2（∀p,q∈S）の解集合は次元n−δの
   アフィン部分空間でrelint(F)を含む。dim relint(F) = n−kより
   δ ≤ k。∎
   **系 CODIM2-CLASSIFY（全ランク）**: codim-2面では断面は
   ランク2 cosetの空円配置: **r ≤ 4・r=4 ⟺ 矩形・r=3 ⟺ 非鈍角
   三角形**。証明: 断面円上の5点は凸位置で内角和540°、ある頂点の
   内角>90°となりNONNEG-PAIRSに矛盾。4点は全頂点で隣接辺ベクトルの
   内積≥0（NONNEG）より全内角≤90°、和360°で全て90°→矩形。
   3点は同様に非鈍角。∎（K2379 RANK2-DICHOTOMYの計量に依存しない
   NONNEGルートによる独立再導出。全census codim-2面で構造検査済み。）
   **系（Delaunay胞の面構造）**: 任意格子の任意Delaunay胞の各面は
   球面∩面平面の円上の空配置なので、**頂点数≤4で3角形（非鈍角）
   か矩形のみ**。六角柱Delaunay胞（六角形の面）は任意ランクで不可能。
3. **PARITY-BOUND-ALL-LAT（全ランク・全格子）**: on点は
   **mod 2Lでpairwise distinct**、よって **r ≤ 2^n**。
   証明: p ≡ q (mod 2L), p≠qならm=(p+q)/2 ∈ Lで弦中点恒等式
   |m−c|² = R²−|p−q|²/4 < R²で厳格内部、矛盾。∎
   （K2376 PARITY-BOUNDのZ^n版・K2379のrank-2観察の全ランク化。
   全census on集合でmod 2L distinctnessを検査。）
4. **MONOTONE（手証明）**: k ≤ nなら **ach(k) ⊆ ach(n)**
   （rank-kの達成rはrank-nでも達成される）。証明: L = L'⊕Z^m
   （直交直和・m=n−k）でc=(c', (¼,…,¼))とすると
   |p−c|² = |p'−c'|²+Σ(sᵢ−¼)²で第2項はs=0で一意に最小（1/16·m）
   なのでon集合 = V_{L'}(c')×{0}・サイズ保存・空性保存。∎
5. **PRODUCT-DOUBLING（手証明）**: **ach(L⊕Z^m) ⊇ {r·2^m: r ∈ ach(L)}**
   （直交直和）。証明: c=(c', (½,…,½))なら第2項Σ(sᵢ−½)²は
   {0,1}^m全体で最小値m/4を取るのでon集合 = V_{L'}(c')×{0,1}^m
   （サイズr·2^m）・空性保存。∎
   **censusによる完全一致**: PYR(1,1,1)⊕Zで
   ach = {2,3,4,5}∪{4,6,8,10} = {2,3,4,5,6,8,10}が予測通り厳密に
   再現（MONOTONE+PRODUCT-DOUBLINGで過不足なし）。
   【→ K2383: 任意因子の直和で等号が成立（PRODUCT-ACH
   ach(L1⊕L2)={r1·r2}完全決定）・MONOTONE(r·1)と
   PRODUCT-DOUBLING(r·2^m)はその特殊例】
6. **RECT-POWERS（手証明）**: 直交基底のrank-n格子（矩形格子）の
   ach = **{2^j: 1 ≤ j ≤ n}**。証明: Voronoi胞は箱で、codim-j面の
   on集合=対応するj次元箱の頂点（2^j個）。K2377のDECOMPと同論法。
   ∎（census: Z²・L_e・L_d・unimodular shear・rect(2,1,3)・Z³・Z⁴
   でassert一致。Z^nの{2^k}性は矩形性によることが確定。）
7. **PYRAMID-5（手証明）**: 整数a,b≥1・有理数h>0でh² > (a²+b²)/4
   のとき L(a,b,h) = Z(a,0,0)⊕Z(0,b,0)⊕Z(a/2,b/2,h) は空球
   **S = {(0,0,0),(a,0,0),(0,b,0),(a,b,0),(a/2,b/2,h)}**
   （中心c=(a/2,b/2,c_z)・c_z=(h²−(a²+b²)/4)/(2h) > 0・
   R²=(a²+b²)/4+c_z²=(h−c_z)²）を持つ。**よってr=5はランク3で
   達成され、MONOTONEより全ランクn≥3で達成**。
   証明（k-level）: Lの点は(ma+ka/2, nb+kb/2, kh)。k=0:
   (ma−a/2)²+(nb−b/2)²+c_z² ≥ R²で等号は(m,n)∈{0,1}²（底面4点）。
   k=1: (ma)²+(nb)²+(h−c_z)² ≥ R²で等号はm=n=0（apex）。
   k=−1: (h+c_z)² > (h−c_z)²（4hc_z > 0）。k≥2: (kh−c_z)²−(h−c_z)²
   = ((k+1)h−2c_z)((k−1)h) > 0（c_z < h/2）。k≤−2: (kh−c_z)² ≥
   (2h+c_z)² > (h−c_z)²。∎
   （kit: 6パラメータ例の認証済み空性検証+3格子のcensusで頂点上の
   r=5を確認。PYR(1,1,1)のach={2,3,4,5}。）
8. **R3-ACH-WITNESS（手証明+witness検証）**: **ach(3) ⊇ {2,3,4,5,6,8}**。
   r=2: relevant vectorのfacet。r=3: BCC edge c=(½,⅛,⅛)→
   {(0,0,0),(1,0,0),(½,½,½)}・FCC c=(¾,¼,¼)→{(0,0,0),(1,1,0),(1,0,1)}。
   r=4: BCC disphenoid（Voronoi頂点）・FCC四面体穴c=(½,½,½)。
   r=5: PYRAMID-5。r=6: FCC八面体穴c=(1,0,0)→{(0,0,0),(2,0,0),
   (1,±1,0),(1,0,±1)}・hex2×Z三角柱（2D Delaunay三角形×{0,h}・
   c=(½,3/8,5/2)）・generic格子gen2の不整八面体（3対の対称対）。
   r=8: Z³立方体c=(½,½,½)。
   **上界**: PARITY-BOUND-ALL-LATで **ach(3) ⊆ {2,…,8}**。
   **残る唯一の値はr=7（open）**。11格子の3D census（Z³・矩形・
   BCC・FCC・PYR×3・hex2×Z・parity2・generic×2）で7は不発見。
   **予想: ach(3) = {2,3,4,5,6,8}**。決着ルート: Voronoiの5 L-type
   （古典的分類）×FACE-REDUCTION（各L-typeのDelaunay胞の面は
   三角形/矩形のみというCODIM2-CLASSIFY制約）。
9. **R4-ACH-10 / D4-CENSUS（computed・完全census）**:
   **ach(4) ∋ 10**: PYR(1,1,1)⊕ZのVoronoi頂点c=(½,½,¼,½)で
   on集合=ピラミッド5点×{0,1}（R²=13/16）・PRODUCT-DOUBLING(5,1)。
   より一般にach(4) ⊇ {2,3,4,5,6,8,10,16}（16=Z⁴・他はMONOTONE/
   PRODUCT-DOUBLING/census）。**D4のach={2,3,4,8}で16 ∉ ach**:
   パリティ上界2^nに届かない最初のrank-4実例（Z⁴=16と対照）。
   D4のcodim-2面は3-tieのみ（24-cellの2面が三角形）・codim-3面は4・
   頂点（Delaunay胞）は両ホール型とも16-cell（8点）。
   rank-4のopen値: 7,9,12,14,15（12=6·2はFCC⊕Z系censusで判定可・
   14=7·2はr=7依存）。【→ K2383: 9=3·3・12=6·2で決着】【→ K2391:
   7決着（ascent）】【→ K2393: 11,14,15決着（D4G）→rank-4 openは
   {13}のみ【K2395訂正: 撤回・rank-4 openは{11,13,14,15}に戻る】】
10. **PYR-OFFCENTER（census観察）**: generic有理格子
    L = Z(1,0,0)+Z(0,1,0)+Z(1/3,1/5,1)（apexが単位正方形の中心から
    外れている）でもach ∋ 5（on集合: 底面単位正方形4点+apex
    (−2/3,−4/5,1)・中心(−½,−½,139/450)・R²=120571/202500）。
    PYRAMID-5の中心対称族は必要条件でなく、**r=5の達成は
    genericにも起こる**。一般のoff-center十分条件は次課題。

## census方法の完全性（kit）

relevant vectorの認証済み上界|v| ≤ 2ρ ≤ Σ|bᵢ| ≤ √(n·Σ|bᵢ|²)
（被覆半径の初等上界+Cauchy-Schwarz）から全候補を双対基底の
認証済み係数箱で有限列挙。F₀=±基底∪最小ベクトルからVoronoi胞を
反復成長（頂点がどの候補半空間にも違反しなくなったらP=胞が厳密）。
頂点はFのn部分集合の厳密解+実行可能性、面はm部分集合（m=1..n−1）
の超平面上の胞頂点の平均（=相対内部点）のon集合、重複は
(codim, sorted on集合)で除去。on集合列挙は認証済み箱
|cᵢ|² ≤ 2(|c|²+R²)·n2(b*ᵢ)。**胞の全ての面がこの経路で尽くされ、
latticeのon集合は全て面の並進として現れるので、各latticeのachは
完全（有限・厳密・認証済み）**。各面で: 格子所属・等距離・空性・
NONNEG・mod 2L distinct・r ≤ 2^n・アフィンスパン≤codim・
codim-2構造（矩形/非鈍角）を検査（計16241検査・failures=0）。

census結果（ach・全て完全決定）:
- 2D: Z²{2,4}・L_e{2,4}・L_d{2,4}・unimod shear{2,4}・非矩形×3{2,3}
- 3D: Z³{2,4,8}・rect(2,1,3){2,4,8}・BCC{2,3,4}・FCC{2,3,4,6}・
  PYR(1,1,1){2,3,4,5}・PYR(2,1,3/2){2,3,4,5}・PYR(1,2,5/4){2,3,4,5}・
  hex2×Z{2,3,4,6}・parity2{2,3,4}・gen1{2,3,4,5}・gen2{2,3,4,6}
- 4D: Z⁴{2,4,8,16}・D4{2,3,4,8}・PYR(1,1,1)⊕Z{2,3,4,5,6,8,10}

## grade と次課題

- grade: 命題1〜7は手証明（NONNEG恒等式・等距離条件のランク評価・
  弦中点・直和の座標分解・箱面構造・k-level評価。外部依存なし。
  命題2の系はNONNEGからの初等幾何）。命題8の下界は手証明witness
  （kitが認証済み箱で直接検証）・上界は手証明。**r=7の不在は
  有限censusの観察であり証明ではない**（予想として明示）。命題9・10
  はcomputed（3+1格子の完全census・方法の完全性は上記のとおり
  認証済みだが「Voronoiの5 L-typeで全rank-3格子を尽くす」古典結果へ
  の依存はしていない）。float不使用・Fractionのみ・決定論的。
- エピステミック状態: 11×11空盤の勝敗はUNKNOWN（不変）・verdicts
  不消費・check.py/build.py未実行（repo checkoutなし・fast-lane慣例・
  開示）・パソコン到達不可（scheduled task実行）。
- kit: research/experiments/lat3-rtie-general-0412z-20261215/
  （MANIFEST-sha256付き・run{1,2,3}.{log,err}+lat3-rtie-log.json+
  scripts/lat3_rtie.py+README.md）。LAT3RTIE_OK checks=16241
  failures=0・3回byte-identical（log sha256 f94981be…・stderr空）・
  ~2分/run。開発中バグ6件を開示（最大のものはPYRAMID-5のc_z計算で
  (a²+b²)/4がPythonのfloat除算となりFraction比較に漏出——kitの
  equidist/onset/R²恒等式検査が即検出・誤PASSなし。他はwitnessの
  手計算誤り4件（FCC八面体の成分・D4 16-cell点数・D4 edge内積・
  hex2×Z外心）と合成球面のオフセット誤り。いずれもkit自身の
  checkが検出）。
- 意義: K2377（Z^n）・K2379（凸定義域+ランク2）に続き、**一般格子
  側のrank-3+の主要部が閉じた**。全ランク・全格子で成立する
  NONNEG-PAIRSとFACE-REDUCTIONは、K2377備考7の「on集合の層=
  Voronoi面」観察を厳密化したもので、以後のr-tie解析の基本武器に
  なる。PARITY-BOUND-ALL-LATはK2376のZ^n上界を任意格子へ一般化し、
  rank-3ではr ∈ {2,…,8}に、残る真の未解決をr=7の一値に局所化した。
  PRODUCT-DOUBLINGはachの積構造（r·2^m）を与え、ach(4)∋10という
  新しい達成値を直接予言・censusで厳密確認された。D4={2,3,4,8}
  （16不達成）は「パリティ上界は格子依存で必ずしも満たされない」
  最初のrank-4実例で、ach(n)の完全決定が非自明であることを示す。
- 次課題:
  (a) **rank-3のr=7の決着**: 予想ach(3)={2,3,4,5,6,8}の証明または
      7点空球の構成。ルート: Voronoiの5 L-type分類（各typeの
      Delaunay胞頂点数は古典的に既知）×CODIM2-CLASSIFY制約
      （Delaunay胞の面は三角形/矩形のみ）で7頂点胞を各typeで
      厳密に排除または発見。7点が実在すればach(4) ∋ 14も開く。
      【→ K2382: Euler場合分け(F3,F4)∈{(10,0),(8,1),(6,2),(4,3),
      (2,4)}に整理し、(2,4)縮退立方体型と(4,3)box-minus-corner型を
      厳密排除（残り型はopen・予想は不変）】
      【→ K2386: 条件付き決着。Voronoi第二分類（5 L-type）の外部前提で
      5代表censusによりach(3)={2,3,4,5,6,8}が完全決定（r=7∉ach(3)・
      文献依存・kit lat3-ltype-ach3-0644z）】
  (b) **PYR-OFFCENTERの一般条件**: apexが底面矩形の中心から
      外れていてもr=5が達成される一般十分条件（censusのgen1例の
      特徴付け。底面格子・apex高さ・水平オフセットの不等式系）。
      r=5の達成集合の測度論的評価（generic性）への入口。
  (c) **rank-4の残り値**: 12=6·2（FCC⊕Z等のcensus）・9,15の
      可能性。ach(4)の完全決定にはD4・A4・A4*等の代表格子censusを
      L-type理論で束ねる必要がある。
      【→ K2383: PRODUCT-ACHで9=3·3（A2⊕A2）・12=6·2（FCC⊕Z）=
      3·4（A2⊕L_e）を決着。15=3·5は因子rank和2+3=5でrank-4では
      分解経由不達成（rank-5で達成）。rank-4残りopenは
      {7,11,13,14,15}で全て非分解経由】
  (d) r人対戦側（K2376(c)/K2377(c)/K2379(c)）: witness構造が
      「矩形/非鈍角三角形（codim-2）・四面体/ピラミッド/八面体/
      立方体（rank-3）」に確定したので、r人同着witnessの十分条件を
      格子幾何の条件として定式化。
