# 2026-12-15 s0 fast lane: lat4-ach-census (K2393)

0833Z開始。前回0755zセッション（K2391 ACH-ASCENT出版）が回した
次課題(a)「rank-4代表census（Gram実装）」・(b)「{11,13,14,15}の
rank-4直接構成」を実施した。

## 判断

- 最新main確認: HEAD 8a7f806c（08:44Z・K2392 GAPFEATURES）。
  K2391（ACH-ASCENT）・K2392は使用済みのため、本セッションの
  itemは**K2393**（push直前に再スキャン）。
- 本セッションはPython/Node利用不可（upgrade失敗・軽量環境）の
  ため、kitを**純JS**（Voronoi成長+全face列挙+on-set census・
  全積2^52ガード・決定論的LCG・sha256自己検査）で実装し、
  サンドボックスのnew Functionローダでバイト忠実に実行した。
  実装言語の違いは厳密性に影響しない。
- 候補比較: (i) 13の直接構成探索（open値だが手がかりなし）・
  (ii) 代表census（K2386/K2391が指名・A4の超単体胞という
  古典との接続点も期待できる）・(iii) D4G型superlatticeの
  拡張。まず(ii)を実施し、その過程でD4Gを発見して(iii)が
  前倒しで決着した。

## 実施内容

1. **kit 1式**: lat4-ach-census-0833z-20261215
   （scripts/lat4_ach_census.js）。認証L1-L4:
   L1 ONSET-FACE（K2386再利用）・L2 適応候補箱
   （|v|²≤4max|x|²・Pを切る半空間は頂点で違反し|w|<2|x|・
   成長停止時にP=true cell・rank-4では固定箱が巨大になり
   実行可能性に本質的）・L3 on-set窓・L4 face完全列挙
   （Euler・2面はちょうど2facet・辺は≥3facet・facet Euler
   で認証）。A4/A4*はR⁵整数座標（Gram実装・K2391の指摘どおり
   有理4次元では実現不可能）。
2. **12格子のach(L)完全決定**: Z4={2,4,8,16}・A2A2={2,3,4,6,9}・
   Z2A2=ZA3={2,3,4,6,8,12}・ZPYR={2,3,4,5,6,8,10}・
   A4={2,3,4,5,6,10}・D4=D4*={2,3,4,8}・A4*={2,3,4,5}・
   RND1={2,3,4,5,6,8}・RND2={2,3,4,5,6,7}・
   **D4G={2,3,4,7,8,11,14,15,16}**。
3. **11・14・15 ∈ ach(4)の決着（主成果）**: 新格子
   D4G=D4+Z(¼,¼,¼,¼)（index 4・共積1/2・Voronoi胞=平行六面体・
   ρ²=13/16）のDelaunay細分が15頂点胞×6・14頂点胞×2・
   11頂点胞×2を持つ。witness: r=11 c=(3,3,3,−5)/8・
   r=14 c=(−1,−1,−1,7)/8・r=15 c=(7,−1,−1,−1)/8
   （いずれもR²=13/16・深穴・on-setはJSON）。
   **rank-4 open {11,13,14,15}→{13}のみ**。
   7の独立第2witnessも同格子上の8本のVoronoi辺
   （c=(5/8,1/8,1/8,−3/8)・R²=9/16）。
4. **A4の超単体胞**: Delaunay胞=Δ(2,5)（rectified 5-cell）×20+
   正単体×10で、A_nのDelaunay胞=超単体という古典的記述と
   整合（機械検証の初例）。10∈ach(4)の直接非積witness確定
   （従来は10=5·2のみ）。A4*は全120胞が単体でach={2,3,4,5}。
5. **PRODUCT-ACHの独立機械検証**: 5分解可能格子のachが
   K2383の積予測と過不足なく一致（ハードチェック）。
6. **観察**: (i) C*=relevantが全12格子で一致（relevant vector
   の古典的特徴付けの機械的裏付け）。(ii) generic rank-4
   Delaunayは非単体（RND1 8頂点胞・RND2 7頂点胞で
   「genericならach={2,3,4,5}」予想を反証）。(iii) Z⁴とD4Gは
   Voronoi胞の組合せ型が同一（平行六面体）でもDelaunay細分が
   全く異なる（L-typeはVoronoi胞の型より細かい情報を保持）。
7. **検証**: checks=52645 failures=0・3回byte-identical
   （JSON sha256 0a701aa8…・stdout同一・stderr空）・
   ~5.5秒/run。冒頭コメントのitem番号修正（K2391→K2393）後に
   3回再実行してbyte-identicalを確認し直した。
8. **出版**: kit + K2393 item + K2380/K2383/K2386/K2391への
   接続マーカー・relation追加。

## エピステミック状態

- 11×11空盤はUNKNOWN（不変）・verdicts不消費。
- check.py/build.py未実行（repo checkoutなし・fast-lane慣例）。
- per-latticeのachは完全決定（その格子上で全称）だが、
  rank-4全体では有限census（13のみwitness未発見・open）。
- PC到達不可（scheduled task実行）。

## 次回への引継ぎ

- (a) 13∈ach(4)の直接構成 or 不可能性（唯一のrank-4 open値）。
  D4・Z⁴のsuperlattice族（index 2〜4・coset型系統掃引）が
  第一候補（D4Gの実績からコスト対効果が高い）。
- (b) rank-4のL-type 2226型分類との接続（長期レーン候補）。
- (c) 7頂点4次元胞の組合せ論（RND2の(7,15,14,6)×28起点）。
