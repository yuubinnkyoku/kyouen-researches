# 2026-12-12 長期レーン 1545z: 1520z strip embed キット第三者検証

## 実施内容

出版キット `2d-strip-embed-1520z-20261212`（K2202・83面下限一斉更新）を
第三者検証し `2d-strip-embed-1520z-thirdparty-xcheck-1545z-20261212`
として出版。

### 検証軸（X1-X6 all PASS・所見2件）

- **X1 PASS**（fix後 9/9）: 初期状態で scripts/embed_gen.py の sha256
  （20058af8…）が MANIFEST pin（bbb99818…）と不一致を検出。1520zレーン
  自身も同時検出し 3f0ba36f（15:32:23Z）で修正済み。再取得後 9/9 一致。
- **X2 PASS**: verify_witness.py が 1415z キットと byte-exact
  （sha256 9c1346e3…・cmp 一致）。
- **X3 PASS**: ソース証人36個（chain a=8..17・extras/extras2 a=15..40）を
  repo から再取得し、独立第3述語（Fraction 外接円・垂直二等分線公式・
  出版エンジン/検証器とコード共有ゼロ）で再検証: **36/36 違反0**。
  extras の witnessXY フィールドとも座標一致。
- **X4 PASS**: 36証人の dihedral タイトボックスを独立再計算:
  boxes.json と全件一致（chain a=10..17 → 9×10..13×16・extras a=16 →
  15×16・extras2 a=32 → 31×32・他は正方形）。
- **X5 PASS**: フロンティア8面の埋め込み証人を独立検証: 8/8 違反0。
- **X6 PASS**: 改善面閉包を独立実装で再計算: **83面が面集合・
  newLower・baseline とも出版 improved_faces.json と完全一致**
  （pub_only/indep_only とも空・値不一致0）。

### 所見2: 出版 embed_gen.py は83面を再現しない（再現性ギャップ）

出版版 embed_gen.py（pin bbb99818…・fix後）をソース証人36個で実行すると
**21面**しか出力しない（output/embed_gen_published_rerun.txt）。原因は
「new」伝播ループがターゲット面をソース盤面範囲内（ww≤a・bb≤max(a,srcb)）
に制限していることで、83面リストに含まれる (9,13)..(9,24) 等の
**従属面**（タイトボックスは翻訳自由なのでソース盤面より大きい面にも
嵌まる）が導出されない。83面リストの側が数学的に正しい（X6 で完全
再現）ため主張に誤りはないが、キット収録スクリプトが主張の導出
コードとして不完全。全量導出は本キット scripts/indep_closure_check.py
が補完する。1520zレーンの次回でのスクリプト置換を推奨。

## その他の状況

- (8,14)@24 colfull6 sym ジョブ（15:11:09Z 起動・~18:11Z 期限）は
  稼働中。結果は次回回収。
- K2201 は1530zレーンの第二第三者検証（Bareiss 第4述語族）amend も
  反映済み（当方 1528z セクションと共存）。
- owner completion kit群（20417・19299・20423・第11版census）は
  まだrepoに未出版・poll継続。

## エピステミック状態

- **11×11 空盤は UNKNOWN のまま**。本キットは K2202 既出版主張の
  第三者検証であり新規容量値なし。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・
  慣例開示）。

## 次回候補

1. (8,14)@24 colfull6 結果回収（UNSAT なら position(8) ≥ 14 で
   生結果キット出版・K2163系は係の高速レーンと調整）。
2. X5: (8,8)@16 UNSAT 再実行（決定性二重確認・colfull6 完了後に
   フルコアで）。
3. owner completion kit群の出版監視（検出時は第三者検証が最優先）。
4. K2202 未解決の (9,13)@20・(11,17)@24 プローブは係レーンの予定を
   確認してから重複回避で実施可。
