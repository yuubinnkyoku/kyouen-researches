# 2026-12-15 s0 fast lane: product-ach + lat3-no7-partial (K2383, K2382)

04:55Z開始。前回0412zセッション（K2380出版）に続き、K2380次課題
(a) rank-3のr=7・(c) rank-4残り値に着手した。

## 判断

- 最新main確認: HEAD 6521a2d1（放物線レーンのrace-merge・04:20Z）。
  K2380が最新item・K2381/K2382はパス直撃で空き確認（パス検査のみで番号検査を怠った。K2381番号は長期レーンbandwalkと衝突し後述の追記でK2383へ改名）。
- 次課題(c)の9・12は「直交直和のach」の一般定理（PRODUCT-ACH）で
  即決着できると判断。r=7側は7頂点Delaunay胞の型排除が
  最も情報価値が高いと判断（11×11巨大探索は別レーン）。

## 実施内容

1. **K2383 PRODUCT-ACH（手証明）**: L=L1⊕L2 ⟹
   ach(L)={r1·r2: ri∈ach(Li)∪{1}}−{1} の完全決定。(⊇) 積witness・
   (⊆) min-of-sum分解（on集合は常に積構造）。K2380のMONOTONE・
   PRODUCT-DOUBLINGを統一し等号に強化。系: **9,12 ∈ ach(4)**
   （新規・rank-4 openは{7,11,13,14,15}に縮小）・
   **15,18,20,24 ∈ ach(5)**・25,30,36,40,48 ∈ ach(6)・
   分解可能格子のach完全決定・K2380出版census（PYR⊕Z・hex2×Z）を
   定理が過不足なく予測（完全に独立な2ルートの交叉検証）。
   当初15=3·5をrank-4と誤認していたがA2(rank2)⊕PYR(rank3)は
   rank 5であり修正——kitのcensus整合assertが手計算の誤り
   （ach(A2⊕PYR)期待集合から8=2·4・12=3·4の取りこぼし）を検出。
2. **K2382 LAT3-NO7-PARTIAL（手証明）**: r=7のon集合=
   7頂点Delaunay胞（point-minimal・7点はアフィンにR³を張る）。
   Euler+次数和で(F3,F4)∈{(10,0),(8,1),(6,2),(4,3),(2,4)}に整理
   （(0,5)は2E=20<21=3Vで不可能）。矩形面の対角関係
   qi+qj=qk+ql（cyclic順は辺構造から強制）。**縮退立方体(2,4)型は
   4対角関係の線形代数がA=C（頂点一致）を強制し不可能**。
   **box-minus-corner(4,3)型は矩形条件が直交3つ組u,v,w∈Lと
   8点boxを強制しon集合≥8でr=7不可**（実現すればboxそのもの・
   Z³型r=8）。奇数r⟹2c0∉L（反転対合）・弦中点恒等式。
   残り(10,0),(8,1),(6,2)型と他の(4,3)/(2,4)型はopen
   （予想ach(3)={2,3,4,5,6,8}は不変）。
3. **kit 2本**: product_ach.py（PRODUCTACH_OK checks=334081
   failures=0・3回byte-identical・stderr空・~9秒/run）・
   no7_partial.py（NO7PARTIAL_OK checks=10251 failures=0・3回
   byte-identical・stderr空・~0.1秒/run）。両kit stdlibのみ・
   Fraction・float不使用・決定論的LCG・MANIFEST-sha256付き。
4. **出版**: kit 2式（experiments/{product-ach,lat3-no7-partial}-
   0455z-20261215/）+ K2383/K2382 item + K2380のPRODUCT-DOUBLING
   節・次課題(a)(c)へマーカー3件。

## 開発中バグ（開示・誤PASSなし）

- product_ach.py: census整合assertの型不一致（list vs set）・
  ach(A2⊕PYR)期待値の手計算取りこぼし（8,12）——いずれもassertが
  即検出。triple witness (A2⊕A2⊕Z)のfw辞書キー不備を事前発見。
- no7_partial.py: Part AのEuler列挙で(0,5)がEuler+incidenceを
  満たすことの見落とし（次数和条件の追加で正しく排除——この
  修正自体が証明の一部）・facet_cycleの開始点方向選択・
  circumcenterのrhs偶数前提（半整数外心で//2が誤）——kitの外心
  一致checkが検出。

## エピステミック状態

11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
（repo checkoutなし・fast-lane慣例・開示）・PC到達不可
（scheduled task実行）。r=7の不在は仍未決着（2型排除は進展だが
予想の証明ではない・K2382で明示）。

## 次回への引継ぎ

- **rank-3 r=7**: 残り(10,0)全三角形型（NONNEG角度計数ルート）・
  (8,1)/(6,2)型・7頂点3次元多面体の型完全列挙（plantri）で
  (4,3)/(2,4)の未検討型確認。ODD-R-2C0でr=7なら2c0∉Lという
  中心制約をVoronoi頂点と照合。
- **rank-4**: {7,11,13,14,15}は全て非分解経由。11,13,15にはrank-4
  L-type（A4・A4*等）代表格子censusが必要。
- 並走レーン活発（放物線レーンが毎分push）。push直前にHEAD・
  K番号再確認（今回はpush直前に再取得してraceを確認する）。

## 追記（出版後・番号衝突の解決）

出版後のfetch-backで**番号衝突**を発見: 長期レーン0445zセッションが
本セッション開始（04:55Z・当時HEAD 6521a2d1）直後に
`K2381-band-endpoint-walk.md`（BANDWALK・commit d50381c3）を出版済み
だった。本セッションの空き確認は「K2381-product-ach.mdというパスが
存在しない」ことしか検査しておらず、**K番号そのものの使用を最近
コミットのファイル一覧で確認していなかった**（K2378セッションの
教訓の再発）。0330zセッションの先例（後出版側が改名）に従い、
本セッションのitemを**K2381 → K2383に改名**した:

- `research/knowledge/items/K2381-product-ach.md` を削除し
  `K2383-product-ach.md` を追加（idのみ変更・内容は不変）。
- K2380の接続マーカー2件（PRODUCT-ACH節・次課題(c)）を
  【→ K2383】に更新（次課題(a)のK2382マーカーは不変）。
- session log（本文）のK2381参照をK2383に更新。
- product-ach kit READMEのitem参照を（K2383）に更新し
  MANIFEST-sha256のREADME行を再計算。
- K2382（LAT3-NO7-PARTIAL）は衝突なし（他レーンのK2382出版なし・
  最近コミットで確認）。

**教訓（K2378/0330z教訓の再確認・強化）**: K番号の空き確認は
「自分が使う予定のファイル名のパス直撃」でなく、**push直前の最近
コミット一覧でK23xx番号の使用全体をスキャン**すること。並走
レーンは毎分pushするため、セッション開始時点の確認だけでは
不十分（本セッションは開発~30分+検証中に長期レーンが出版）。
