---
id: K2393
title: "rank-4代表12格子のach(L)完全census LAT4-ACH-CENSUS: ONSET-FACE簡約（K2386 L1）+適応候補箱成長認証（L2: Pを切る半空間はある頂点xで違反し|w|<2|x|→|w|²≤4max|x|²の適応箱で掃引尽くし・成長停止時にP=true cell）+on-set窓（L3）+face完全列挙（L4）で各格子のach(L)を完全決定（有限censusだが各格子上では全称）・Z4={2,4,8,16}・A2A2={2,3,4,6,9}・Z2A2=ZA3={2,3,4,6,8,12}・ZPYR={2,3,4,5,6,8,10}の5分解可能格子がK2383 PRODUCT-ACH積予測と過不足なく一致（ハードチェック・独立機械検証）・A4={2,3,4,5,6,10}（Delaunay胞=超単体Δ(2,5)（rectified 5-cell・f=(10,30,30,10)）×20+正単体×10・10∈ach(4)の新規直接非積witness・A_nのDelaunay胞=超単体という古典的記述と整合）・A4*={2,3,4,5}（全120胞が正単体・5超えなし）・D4=D4*={2,3,4,8}（Voronoi 24-cell・Delaunay 16-cell・16不可）・新格子D4G=D4+Z(¼,¼,¼,¼)（index 4・共積1/2・最短ベクトル²=1/4・Voronoi胞=平行六面体f=(16,32,24,8)・ρ²=13/16）のach={2,3,4,7,8,11,14,15,16}で11・14・15∈ach(4)が決着（Delaunay胞は16-cell×6+15頂点(15,34,28,9)×6+14頂点(14,31,26,9)×2+11頂点(11,28,26,9)×2・witness c=(3,3,3,−5)/8等・R²=13/16・7は8本のVoronoi辺の7点on-set）・rank-4 open {11,13,14,15}→{13}のみ・ach(4)⊇{2,…,12,14,15,16}でwitness未発見は13のみ・7∈ach(4)は3独立ルート（K2391 ascent・D4G edge・RND2の7頂点胞(7,15,14,6)×28）・C*=relevant（coset極小ベクトルプール=facet法線集合）が全12格子で一致・generic rank-4 Delaunayは非単体（RND1に8頂点胞・RND2に7頂点胞・『genericならach={2,3,4,5}』予想の反証）・Z4とD4GはVoronoi胞の組合せ型が同一（平行六面体）でもDelaunay細分が全く異なる実例【K2395訂正: D4Gのach={2,4,8,16}・rank-4 open={11,13,14,15}】"
kind: computation
status: computed
topics: [geometry, multiplayer, variants, verification]
aliases: [LAT4-ACH-CENSUS, D4G, R4-ACH-11-14-15, A4-HYPERSIMPLEX-CELL, A4S-SIMPLICIAL, CSTAR-EQUALS-RELEVANT, GENERIC-RANK4-NON-SIMPLICIAL]
relations:
  - {type: extends, target: K2386, note: "次課題(a) rank-4代表censusを実施: ONSET-FACE・候補箱成長をrank-4へ一般化（固定箱|v|²≤3Σ|bᵢ|²から適応箱|v|²≤4max|x|²へ強化・rank-4では実行可能性に本質的）・A4/A4*は高次元整数座標（Gram実装）で実現"}
  - {type: extends, target: K2391, note: "次課題(a) rank-4代表census（Gram実装）を実施しach(A4)={2,3,4,5,6,10}・ach(A4*)={2,3,4,5}を決定・次課題(b)の{11,13,14,15}のうち11,14,15を新格子D4GのDelaunay胞で決着（残るは13のみ）・7∈ach(4)の独立第2witness（D4G edge on-set）"}
  - {type: verifies, target: K2383, note: "5分解可能格子（Z4・A2A2・Z2A2・ZA3・ZPYR）のach(L)がPRODUCT-ACHの積集合予測と過不足なく一致することを独立実装（Voronoi面列挙ルート）で機械検証・ハードチェックとしてkitに組込み"}
  - {type: related, target: K2380, note: "D4 census {2,3,4,8}を再現しD4*へ拡張（両者Voronoi 24-cell・Delaunay 16-cell）・rank-4 frontier {7,11,13,14,15}を{13}へ更新・PARITY-BOUND-ALL-LATのr≤16は全census値で再確認"}
  - {type: related, target: K2385, note: "rank-3では不実現だった7頂点Delaunay胞がrank-4では実現（RND2の(7,15,14,6)×28・D4Gの7点edge on-set【K2395訂正: D4G分は窓バグのartifactで撤回・RND2分は残存】）: 7頂点胞の組合せ論の舞台はrank-4に移る"}
  - {type: related, target: K2395, note: "訂正: D4Gのach={2,3,4,7,8,11,14,15,16}とwitness 3,7,11,14,15・『11,14,15∈ach(4)決着』・『rank-4 open={13}』はon-set窓の中心バグ（num/den=y/(2D)・skew基底でon点を黙って落とす）によるtruncation artifactで撤回。真のach(D4G)={2,4,8,16}・Delaunay細分は16頂点胞×16のみ・rank-4 openは{11,13,14,15}に戻る。残り11格子のach・witness・胞型は修正窓で完全再現（K2395 witness audit: 62 match・5 truncated・0 invalid）"}
artifacts:
  - {path: research/experiments/lat4-ach-census-0833z-20261215/scripts/lat4_ach_census.js, role: verifier, note: "12格子のVoronoi成長+全face列挙+per-face on-set census・純JS（本セッションはPython/Node利用不可のためサンドボックスのnew Functionローダで実行・実装言語の違いは厳密性に影響しない）・全積は2^52未満をassert付きガード（float乗算が厳密）・決定論的LCG・sha256既知値自己検査・L1-L4認証"}
  - {path: research/experiments/lat4-ach-census-0833z-20261215/output/lat4census-log.json, role: data, note: "LAT4CENSUS_OK checks=52645 failures=0・12格子のach・f-vector・胞型・on-setヒストグラム・open値{7,11,13,14,15}のwitness（中心は真座標xn/xd・on-setは整数基底のα係数・R2欄は(2D)²正規化のkit内部単位）・3回byte-identical（JSON sha256 0a701aa8d47cc5276020bd7b45fe511d3093a24a47038ec8fb33c9b4fb5f2be1）・stderr空・~5.5秒/run"}
  - {path: research/experiments/lat4-ach-census-0833z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# rank-4代表12格子の ach(L) 完全census (LAT4-ACH-CENSUS)

> **【K2395訂正 2026-12-15】D4G行の撤回。** K2393 kitのon-set窓の中心が
> num/den（正しくはy=2D·num/den）になっており、skewな基底でon点を
> 黙って落としていた（truncation artifact）。修正窓での再実行と出版
> witness全67件の独立監査（窓+2のbrute-force）により:
> **真のach(D4G)={2,4,8,16}**・Delaunay細分は16頂点胞(16,32,24,8)×16のみ
> （15/14/11頂点胞と7点edge on-setは全てartifact）。よって
> 「11・14・15∈ach(4)決着」「rank-4 open={13}」は撤回し、
> **rank-4 openは{11,13,14,15}に戻る**。7∈ach(4)はascent（K2391）と
> RND2の2ルートで残存。残り11格子のach・witness・胞型は修正窓で
> 完全再現（本itemの他の結果への影響なし）。詳細はK2395。

K2386次課題(a)・K2391次課題(a)が指名した **rank-4代表census** を実施
した。K2391が示したとおりA4・A4*は4次元有理座標では実現不可能
（det class 5）なため、A2⊂R³・A4⊂R⁵型の**高次元整数座標実現**
（内積が厳密に整数のまま保たれる・Gram行列実装と等価）を用いた。
12格子それぞれについて **ach(L) を完全決定**した（L1-L4認証により
その格子上では全称。rank-4全体については下記スコープ区別）。

## 方法論と認証（L1-L4・手証明は本item・実装はkit）

1. **(L1) ONSET-FACE**（K2386 L1の再利用）: on集合はtiling面の
   相対内部で一定・全tiling面はP(0)の面の並進。よってPの全
   proper faceのrelintサンプルのcensusがach(L)の完全列挙
   （内部は自明な{0}でr≥2からは除外）。kitは各面3サンプルで
   relint不変性も検証。
2. **(L2) 適応候補箱成長（本itemで強化）**: K2386の固定箱
   |v|²≤3Σ|bᵢ|²の代わりに**現在の頂点集合に対する適応箱**
   |v|²≤4·max|x|²を使う。Pを切る（Pの点で違反する）半空間H_wは
   Pの頂点xで違反するので |w·x| > |w|²/2 ⟹ |w| < 2|x|
   （線形関数のmaxはconv(P)の頂点で達成・Cauchy-Schwarz）。
   成長停止時（どの候補も違反なし）、箱外の格子ベクトルの
   半空間はPを切らない（冗長）なので **P_final = true cell**
   （kitは全頂点×全箱候補の直接検査で認証）。rank-4では
   固定箱が巨大になりすぎるため、適応箱が実行可能性に本質的。
3. **(L3) on-set窓**（K2386 L3のrank-4版）: on点pは
   |c−p| ≤ |c|（0は常にon点）なので基底座標で
   |αᵢ−c*ᵢ| ≤ |c|·√((G⁻¹)ᵢᵢ)。整数窓の掃引がon集合の完全
   列挙と空性（min == R²・他は厳格に大）を同時に認証。
4. **(L4) face完全列挙**: 頂点=4枚のfacet平面の実行可能交点・
   facet法線=4頂点以上（アフィンランク3）でtightなactive半空間
   （平行でない格子Voronoi平面2枚はfacetを共有できない）・
   2面=独立（法線ランク2）なactive半空間対のtight頂点集合・
   辺=3つ以上のtight半空間（法線ランク≥3）を共有する頂点対。
   完全性はkitのEuler恒等式（V−E+F2−F3=0・各2面はちょうど
   2facet・各辺は≥3facet・各facetのEuler V−E+F=2）と
   中心対称性・全次元性の検査で認証。

## census結果（12格子・kit機械検証・checks=52645 failures=0）

| 格子 | 実現 | det(Gram) | ach(L) | f(P) | ρ² | Delaunay胞 (V,E,F,C)×個数 |
|---|---|---|---|---|---|---|
| Z4 | Z⁴ | 1 | {2,4,8,16} | (16,32,24,8) | 1 | (16,32,24,8)×16 |
| A2A2 | A2⊕A2（R³⊕R³埋め込み） | 9 | {2,3,4,6,9} | (36,72,48,12) | 4/3 | (9,18,15,6)×36 |
| Z2A2 | Z²⊕A2 | 3 | {2,3,4,6,8,12} | (24,48,34,10) | 7/6 | (12,24,19,7)×24 |
| ZA3 | Z⊕A3（R⁴埋め込み） | 4 | {2,3,4,6,8,12} | (28,62,48,14) | 5/4 | (12,30,28,10)×12+(8,16,14,6)×16 |
| ZPYR | PYR(1,1,1)⊕Z | 1 | {2,3,4,5,6,8,10} | (36,74,52,14) | 13/16 | (10,21,18,7)×20+(8,16,14,6)×16 |
| A4 | A4（R⁵埋め込み） | 5 | {2,3,4,5,6,10} | (30,70,60,20) | 6/5 | **Δ(2,5)=(10,30,30,10)×20**+(5,10,10,5)×10 |
| D4 | D4根格子 | 4 | {2,3,4,8} | (24,96,96,24) | 1 | (8,24,32,16)×24 |
| D4s | D4*=Z⁴+Z(½⁴) | 1/4 | {2,3,4,8} | (24,96,96,24) | 1/2 | (8,24,32,16)×24 |
| A4s | 5·A4*（R⁵整数基底） | 78125 | {2,3,4,5} | (120,240,150,30) | 10 | (5,10,10,5)×120 |
| RND1 | ランダム（LCG・det≤4096ガード） | 1521 | {2,3,4,5,6,8} | (60,134,98,24) | 9605/1521 | (8,21,22,9)×16+(6,13,13,6)×24+(5,10,10,5)×20 |
| RND2 | ランダム | 576 | {2,3,4,5,6,7} | (72,150,102,24) | 151/36 | **(7,15,14,6)×28**+(6,13,13,6)×24+(5,10,10,5)×20 |
| D4G | **D4+Z(¼⁴)（本itemの新格子）** | 1/4 | ~~{2,3,4,7,8,11,14,15,16}~~→**{2,4,8,16}**（K2395訂正） | (16,32,24,8) | 13/16 | (16,32,24,8)×16（K2395訂正: 15/14/11頂点胞はartifact） |

全胞でEuler V−E+F−C=0を検査。ZPYR={2,3,4,5,6,8,10}はK2380の
出版censusとも一致。

## 主要結果

1. **【K2395撤回】11・14・15 ∈ ach(4)（新規決着）**: 新格子
   **D4G = D4 + Z·(¼,¼,¼,¼)**（D4のindex 4 superlattice・
   共積1/2・整数基底 (¼,¼,¼,¼), (1,−1,0,0), (0,1,−1,0),
   (0,0,1,1)・最短ベクトル²=1/4・Voronoi胞は平行六面体
   f=(16,32,24,8)・ρ²=13/16）のDelaunay細分が15頂点胞×6・
   14頂点胞×2・11頂点胞×2を持ち、**rank-4 open {11,13,14,15}
   が {13} に縮小**した。witness（真座標・0∈on-set・
   R²=|c|²・on-setのα係数はJSONに格納）:
   - r=11: c=(3,3,3,−5)/8・R²=13/16（=ρ²・深穴）・on-set 11点
   - r=14: c=(−1,−1,−1,7)/8・R²=13/16・on-set 14点
   - r=15: c=(7,−1,−1,−1)/8・R²=13/16・on-set 15点
   - r=7: c=(80,16,16,−48)/128=(5/8,1/8,1/8,−3/8)・
     R²=9/16・**8本のVoronoi辺が7点on-setを持つ**
     （K2391のascent witness・RND2の7頂点胞と独立な
     第2・第3 witnessで、7∈ach(4)は3独立ルートで安定）
   - r=16: c=(3,−5,3,3)/8・R²=13/16・16点（16-cell型・Z⁴と
     同値を別実現で達成）
   3つの頂点witness（11,14,15,16）はいずれも座標和=1/2の
   深穴で、D4Gのコセット構造（D4の偶数和条件の破れ方）を
   反映している（観察・定理には未使用）。
2. **ach(A4)={2,3,4,5,6,10}**: A4のDelaunay胞は**超単体
   Δ(2,5)（rectified 5-cell・f=(10,30,30,10)）×20と正単体×10**
   （A_nのDelaunay胞が超単体Δ(k,n+1)になるという古典的記述
   （Conway–Sloane第2章等）と整合する機械検証の初例）。
   Δ(2,5)の10頂点が空球on-setになる中心が存在し、
   **10∈ach(4)の直接非積witness**が確定した（従来は10=5·2の
   PRODUCT-DOUBLINGのみ・witness c=(2,−3,2,−3,2)/5・
   R²=6/5・on-set 10点）。6は30本のVoronoi辺のon-setから。
3. **ach(A4*)={2,3,4,5}**: 5·A4*のR⁵整数基底（detGram=5⁷）で
   census。**全120胞が正単体**で5を超える値は一切現れない。
   A4とA4*のachの差（10の有無）はDelaunay細分の非単体性の
   有無に正確に対応する。
4. **ach(D4)=ach(D4*)={2,3,4,8}**: K2380のD4 censusを再現し、
   双対D4*=Z⁴+Z(½⁴)（Voronoi 24-cell・Delaunay 16-cell）も
   同値と決定。D4系ではパリティ上界16に届かない
   （rank-4で16を達成するのはZ⁴型とD4G）。
5. **PRODUCT-ACHの独立機械検証**: 5分解可能格子
   Z4・A2A2・Z2A2・ZA3・ZPYRのach(L)がK2383の積集合予測と
   **過不足なく一致**（kit内ハードチェック・min-of-sum代数
   とは独立のVoronoi面列挙ルート）。
6. **C\*=relevant（全12格子）**: 成長加速用のcoset極小ベクトル
   プールC*が、最終的なfacet法線集合（relevant vectors）と
   **全12格子で完全一致**。relevant vectorの古典的特徴付け
   （自分のcosetの極小ベクトル）の機械的裏付けになった
   （成長の正確性はC*に依存しない・L2認証が独立に成立）。
7. **generic rank-4 Delaunayは非単体（予想の反証）**: 実験前の
   予想「generic格子は全胞が単体でach={2,3,4,5}」は反証。
   RND1は8頂点胞×16を持ちach={2,3,4,5,6,8}・RND2は
   **7頂点胞×28**を持ちach={2,3,4,5,6,7}。generic rank-4の
   Delaunay細分は非単体で、rank-3（5 L-type・最大8頂点胞）の
   ような単純なgeneric像はrank-4にはない。
8. **観察: Voronoi胞の組合せ型はDelaunay細分を決定しない**:
   Z⁴とD4GはどちらもVoronoi胞が平行六面体（f=(16,32,24,8)・
   relevant 8本）だが、Delaunay細分はZ⁴が16-cell×16（高対称）
   なのに対しD4Gは16/15/14/11頂点胞の混合。L-type（Delaunay
   細分の型）はVoronoi胞の組合せ型より細かい情報を保持する
   （定理には未使用・開示）。

## スコープの区別（重要）

- **各格子のach(L)は完全決定**（L1-L4によりその格子上で全称）。
- **rank-4全体のach(4)は有限censusであり全称定理ではない**:
  既知の下界は ach(4) ⊇ {2,…,12,14,15,16}（積・ascent・
  monotone・本censusの和）で、**witness未発見は13のみ**【K2395訂正: 撤回・openは{11,13,14,15}に戻る】
  （open）。13は非分解（素数）で積経由不可・ascentは
  12∈ach(3)が必要だがach(3)={2,3,4,5,6,8}（K2386条件付き）
  なので不可・**直接胞構成か不可能性証明のみが残る**。
  PARITY-BOUND-ALL-LATよりr≤16（上界は不変）。
- 7∈ach(4)は2ルート（K2391 ascent・RND2の7頂点胞）で安定。【K2395訂正: 第3ルートのD4G edge on-setは窓バグのartifactで撤回】

## grade と次課題

- grade: L1-L4は手証明（初等・外部依存なし・L2適応箱とL4 face
  完全性の明文化は本itemが初）。censusはkit機械検証
  （checks=52645 failures=0・3回byte-identical・stderr空・
  ~5.5秒/run・決定論的LCG・全積2^52ガード・sha256自己検査）。
  kitは純JS（本セッションはPython/Node利用不可のため
  サンドボックスのnew Functionローダでバイト忠実に実行・
  実装言語の違いは厳密性に影響せず・積ガードでfloat乗算を
  厳密化）。A4の超単体胞に関する古典との整合は参照ベースの
  観察であり、古典理論の再証明ではない（開示）。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・
  PC到達不可（scheduled task実行）。
- 意義: rank-4のopen値が13のみになった。【K2395訂正: 撤回・openは{11,13,14,15}に戻る】11・14・15が**単一の
  格子D4G**で一挙に決着した点が特筆される（D4の小さな
  superlatticeが非自明なDelaunay細分を持つ）。A4の超単体胞は
  古典的Delaunay理論（A_nの超単体）との接続を機械的に確認した
  初例でもある。
- 次課題:
  (a) **13∈ach(4)の直接構成 or 不可能性**: 残る唯一のopen値。【K2395訂正: openは{11,13,14,15}に戻る。D4・Z⁴のindex m∈{2,3,4,5} superlattice完全族732格子の掃引をK2395が実施し、13（と10,11,14,15）は族内不実現を確認】【K2399: A4/A4\*親の全732格子掃引でも{11,13,14,15}（と16）は族内不実現（4親1464格子で不実現）・10はA4-m4の45+A4\*-m5の6格子で族内実現・K2395全732行は独立再実装で732/732一致】
      D4Gが11・14・15を一挙に与えた実績から、D4・Z⁴の
      index 2〜4 superlattice族（coset型の系統掃引）のcensusが
      第一候補（コスト対効果が高い）。
  (b) **rank-4のL-type接続**: 2226型分類（arXiv:1507.00238）
      との接続。12代表のL-type同定（特にD4G: Voronoi胞は
      平行六面体だがDelaunay細分が非自明）とC*=relevantの
      継続検証（長期レーン候補）。
  (c) **7頂点4次元胞の組合せ論**: K2385の28型（7頂点3次元胞）
      はrank-3では不実現だったが、rank-4では(7,15,14,6)型が
      28個実現（RND2）。7頂点4次元Delaunay胞の組合せ型の
      列挙とFACE-REDUCTION制約（2面は三角形/矩形・facetは
      rank-3 Delaunay胞型のみ）への絞り込み。
  (d) **ach(4)の最終決定**: 13のwitness発見か不在証明か。
      PARITY-BOUND（r≤16）とFACE-REDUCTIONのrank-4版制約に
      よる13頂点胞の組合せ的排除の可能性検討。
