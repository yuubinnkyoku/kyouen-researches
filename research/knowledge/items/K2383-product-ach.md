---
id: K2383
title: "直交直和のach完全決定 PRODUCT-ACH: L=L1⊕L2なら ach(L)={r1·r2: ri∈ach(Li)∪{1}}\\{1}（⊇は積witness・⊆はmin-of-sum分解・MONOTONEとPRODUCT-DOUBLINGを統一し等号に強化）・系: 9=3·3・12=6·2=3·4 ∈ ach(4)（新規・rank-4のopenは{7,11,13,14,15}に縮小）・15=3·5 ∈ ach(5)（A2⊕PYR・新規・15はrank-4では分解経由で不達成）・18,20,24 ∈ ach(5)・25,30,36,40,48 ∈ ach(6)・分解可能格子のach完全決定（A2⊕A2={2,3,4,6,9}・FCC⊕Z={2,3,4,6,8,12}・A2⊕PYR={2,3,4,5,6,8,9,10,12,15}・PYR⊕Z={2,3,4,5,6,8,10}=K2380 censusと厳密一致）・定理がK2380出版censusを過不足なく予測（交叉検証）"
kind: proposition
status: proved
topics: [geometry, multiplayer, variants, verification]
aliases: [PRODUCT-ACH, PRODUCT-ACH-EXACT, R4-ACH-9-12, R5-ACH-15, DECOMP-ACH-EXACT, ACH-PRODUCT-CLOSURE]
relations:
  - {type: extends, target: K2380, note: "PRODUCT-DOUBLING（r·2^m）とMONOTONE（r·1）を任意因子の直和へ一般化し包含を等号に強化・次課題(c)の9・12を決着し15をrank-5に帰属"}
  - {type: verifies, target: K2380, note: "出版census（PYR(1,1,1)⊕Z={2,3,4,5,6,8,10}・hex2×Z={2,3,4,6}）が定理の集合算術予測と厳密一致（過不足なし）・逆にcensus+定理からach(PYR(1,1,1))={2,3,4,5}を再確認"}
  - {type: depends_on, target: K2379, note: "A2類（非矩形rank-2）ach={2,3}・矩形ach={2,4}の既知値を因子入力として使用"}
  - {type: depends_on, target: K2377, note: "Z^nのach={2^j}（RECT-POWERS素のZ^n版）を因子入力として使用"}
  - {type: related, target: K2391, note: "ASCENT (r→r+1) はPRODUCT (r→r1·r2)・MONOTONEと独立の成長機構: 9=3·3（積）と9=8+1（ascent）の二重導出が一致・rank-4 open {11,13,14,15}は積/ascent/monotoneいずれでも到達不能（11,13は非分解・14=2·7は7∉ach(3)・15=3·5はrank 5必須）でrank-4直接胞構成のみが残る"}
  - {type: related, target: K2393, note: "独立機械検証: rank-4分解可能格子5種（Z4・A2A2・Z2A2・ZA3・ZPYR）のVoronoi面censusが本定理の積予測と過不足なく一致（kit内ハードチェック）・11,14,15∈ach(4)は新格子D4Gの直接胞で決着しrank-4 openは{13}のみ【K2395訂正: 撤回・真のach(D4G)={2,4,8,16}・rank-4 openは{11,13,14,15}】"}
artifacts:
  - {path: research/experiments/product-ach-0455z-20261215/scripts/product_ach.py, role: verifier, note: "認証済み係数箱による完全空性+on集合検証・27 witness・6直和対×129〜136中心の積分解検証・census整合assert・stdlibのみ・float不使用・決定論的"}
  - {path: research/experiments/product-ach-0455z-20261215/output/product-ach-log.json, role: data, note: "PRODUCTACH_OK checks=334081 failures=0・3回byte-identical・stderr空"}
  - {path: research/experiments/product-ach-0455z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# 直交直和の ach 完全決定 (PRODUCT-ACH)

K2380のMONOTONE（ach(k)⊆ach(n)・r·1埋め込み）とPRODUCT-DOUBLING
（ach(L⊕Z^m) ⊇ r·2^m）を統一し、**等号**として完全決定する。
定義はK2376/K2377/K2379/K2380と同じ: exact r-tie = 境界にちょうど
r個の格子点を持ち内部に1つも格子点を含まない球・ach(L) = Lで
達成可能なr（≥2）の集合・on集合 = 球の境界上の格子点全体。

## 定理（手証明）

**PRODUCT-ACH-EXACT**: L = L1 ⊕ L2（直交直和・rank n1+n2）に対し

**ach(L) = {r1·r2 : ri ∈ ach(Li) ∪ {1}} \\ {1}**

（「1」は最近点が一意な自明球のon集合サイズ）。

証明。
(⊇) 因子のwitness (ci, Ri², Si)（|Si| = ri、trivial因子は
ri = 1・例えばc2 = (¼,…,¼)で最近点一意）に対し、積球
c = (c1,c2)・R² = R1²+R2² を取る。任意の (p,q) ∈ L に対し
|p−c1|² ≥ R1²（因子の空性）・|q−c2|² ≥ R2²（同）なので
|(p,q)−c|² = |p−c1|²+|q−c2|² ≥ R1²+R2² であり、等号は
p ∈ S1 かつ q ∈ S2 の場合のみ。よって積球は空で
on集合 = S1×S2（サイズ r1·r2）。∎
(⊆) L の任意の空球 (c, R²)・on集合 S（|S| ≥ 2）を
c = (c1,c2) と分解し、Ri² := dist²(ci, Li) = min_{p∈Li}|p−ci|²
と置く。距離²の和は独立に最小化できるので
R² = dist²(c, L) = R1²+R2²（min-of-sum分解）であり、
S = {(p,q) ∈ L : |p−c1|²+|q−c2|² = R²} = S1×S2
（Si := 因子のargmin集合）。各 (ci, Ri²) は定義より Li の空球で
|Si| ∈ ach(Li) ∪ {1}、|S| ≥ 2 より (r1,r2) ≠ (1,1)。∎

**注意（構造）**: ⊆方向により、**分解可能格子の空球のon集合は
常に積構造**（Delaunay胞は直積胞・面も直積）。分解可能格子は
積以外の新しいr値を一切生まない。

## 系

1. **MONOTONE・PRODUCT-DOUBLINGの統一**: K2380の2命題は
   r·1（¼シフト）・r·2^m（½シフト）の特殊例であり、しかも
   等号付きで従う（ach(L⊕Z^m) = ach(L)·{2^j: 0≤j≤m}）。
2. **rank-4の新規値**: **9 = 3·3 ∈ ach(4)**（A2⊕A2）・
   **12 = 6·2 ∈ ach(4)**（FCC⊕Z）・12 = 3·4（A2⊕L_e・別witness）。
   rank-4で積（+単調埋め込み）で達成できる値は
   {2,3,4,5,6,8,9,10,12,16} で、**残りopenは {7,11,13,14,15}**
   （K2380のopen列表{7,9,12,14,15}から9・12を除去。7と14=7·2は
   rank-3のr=7と同値・11,13,15はrank-4では非分解格子でのみ
   可能）。なお15 = 3·5 は因子のrank和が 2+3 = 5 なので
   **rank-4では分解経由で不達成**（K2380次課題(c)の「15の可能性」
   はrank-4では非分解に帰着）。
3. **rank-5の新規値**: **15 = 3·5 ∈ ach(5)**（A2⊕PYR(1,1,1)）・
   18 = 3·6 = 9·2・20 = 4·5・24 = 3·8 = 12·2。
4. **rank-6の新規値**: 25 = 5·5・30 = 5·6・36 = 6·6・40 = 5・8・
   48 = 6·8（64 = 8·8 はZ⁶で既知）。他に27 = 3³ ∈ ach(6)
   （A2⊕A2⊕A2）等、定理は任意の反復積を生成。
5. **分解可能格子のach完全決定**（因子値はK2379/K2377/K2380）:
   ach(A2⊕A2) = {2,3,4,6,9}・ach(FCC⊕Z) = {2,3,4,6,8,12}・
   ach(A2⊕PYR(1,1,1)) = {2,3,4,5,6,8,9,10,12,15}・
   ach(PYR(1,1,1)⊕Z) = {2,3,4,5,6,8,10}・ach(hex2×Z) = {2,3,4,6}・
   ach(A2⊕Z) = {2,3,4,6}・ach(L_e⊕PYR) = {2,3,4,5,6,8,10,12,16,20}。
6. **census交叉検証（定理の独立確認）**: K2380の出版census
   PYR(1,1,1)⊕Z = {2,3,4,5,6,8,10} は定理の予測
   ({1,2,3,4,5})·({1,2})−{1} と**厳密一致**（過不足なし）。
   hex2×Z = {2,3,4,6} も同様。逆に定理+censusから
   ach(PYR(1,1,1)) = {2,3,4,5} が再確認される（6,8があれば
   censusに12,16が現れるはず）。完全に独立なルート
   （Voronoi面列挙 vs min-of-sum代数）の一致は両者の強い検証。
   【→ K2393: rank-4分解可能格子5種（Z4・A2A2・Z2A2・ZA3・ZPYR）
   でもcensus==積予測が過不足なく一致（ハードチェック）】

## kit（product_ach.py）

- (⊇) 27 witness（因子6: Z・A2・L_e・Z³・FCC・PYR(1,1,1)、積18
  （rank 2〜6・上記系の全値をカバー）、r·1型3）を認証済み係数箱
  |αᵢ|² ≤ G⁻¹ᵢᵢ·2(|c|²+R²)（箱外の格子点は球と交差しないことの
  完全証明・AM-GM: (|c|+R)² ≤ 2|c|²+2R²）で完全な空性+on集合
  検証。mod 2L distinctness（PARITY-BOUND整合）・NONNEG-PAIRS
  （r>20は先頭12点をapexとする部分検査・開示）も検査。
- (⊆) 6直和対（A2⊕Z・A2⊕A2・FCC⊕Z・PYR⊕Z・L_e⊕A2・Z³⊕Z）×
  （深穴・近穴固定中心+決定論的乱数中心129〜136個）で、積球の
  on集合 == S1×S2 を認証済み箱で直接検証。観測r値は全て定理の
  積集合内（A2⊕A2で{2,3,4,6,9}・FCC⊕Zで12・Z³⊕Zで16等）。
- census整合assert 7件（上記系2・5・6の集合算術）。
- PRODUCTACH_OK checks=334081 failures=0・3回byte-identical
  （log sha256 88d2307b…）・stderr空・~9秒/run・stdlibのみ・
  Fraction・決定論的LCG。

## grade と次課題

- grade: 定理と系は手証明（外部依存なし・min-of-sum分解は初等）。
  kitは数値の認証済み検証であって証明の機械化ではない。系5の
  因子値はK2379/K2377/K2380の出版結果（censusは完全・認証済み）。
  float不使用・決定論的。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・
  PC到達不可（scheduled task実行）。
- 意義: achの**積閉包**（Πach(ni) ⊆ ach(Σni)）が等号付きで確定し、
  「新しいr値の探索」は**非分解格子**（rank-3のr=7、rank-4の
  11,13,15、一般にL-type既約代表）に完全に帰着した。
  K2380のcensusが定理を独立に検証し、逆に定理がcensusを説明する。
- 次課題:
  (a) rank-4残り {7,11,13,14,15} は全て非分解rank-4格子（または
      rank-3の7経由）に帰着。11,13,15の判定にはrank-4のL-type
      （A4・A4*等）代表格子censusが必要。PARITY上界16はこれらを
      排除しない。
  (b) 積構造のDelaunay版: L1⊕L2のDelaunay胞=直積胞（⊆方向の系）。
      CODIM2-CLASSIFYとの整合: 積の矩形面 = 2点因子×2点因子等の
      対応の明示化。
  (c) ach(3)={2,3,4,5,6,8}（K2380予想）と仮定したときのach(n)の
      積閉包の明示列表（r=7がrank-3で実在すれば14,21,28,35,42,49
      等も開く——rank-3 r=7の価値をさらに高める）。
