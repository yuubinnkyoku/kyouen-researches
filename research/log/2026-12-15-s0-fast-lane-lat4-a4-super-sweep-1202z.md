# 2026-12-15 s0 fast lane — LAT4-A4-SUPER-SWEEP (1202z session)

## 開始時の状況

- HEAD a9ef89c7b4（K2396 EXC-RULE訂正・10:59）。K2395（LAT4-SUPER-SWEEP,
  0911zセッション）は**半出版状態**: output/（CSV 2本・JSON 2本・receipts
  6本）のみ出版済みで、scripts・README・MANIFEST・K2395 item・session log
  は未出版（元セッションがscriptをpush前に失った可能性大）。K2393 itemは
  「詳細はK2395」と参照したまま。
- K2395の成果: Z4/D4親のsuperlattice全732格子を掃引し
  ach_union m234={2,3,4,5,6,7,8,9,12,16}・m5={2,3,4,5,6,8,9,12,16}、
  13（と10,11,14,15）は族内不実現。K2393のD4G行を撤回（窓バグ、真値
  ach={2,4,8,16}）→ rank-4 open は {11,13,14,15} に戻る。

## 本セッションの方針

open値 {11,13,14,15} への次の自然な一手として、残る2つの古典親
**A4・A4\*** のsuperlattice完全族掃引（各 m∈{2,3,4,5}、各親366格子、
計732新格子）を実施。同時に (A) K2393 12格子の窓修正済み再現
（D4G訂正行含む）、(F) K2395全732行の独立再実装によるper-lattice照合
（半出版kitの再現性ギャップを埋める独立検証）を同kitに含めた。

## 実行上の出来事（教訓）

1. **サンドボックスのbash制約**: 1呼び出し上限300秒・バックグラウンド
   プロセスは呼び出しをまたいで殺される（nohupでもzombieを確認）。
   → mainpartsを**resumable sweep/assemble driver**に再設計:
   格子単位でresults.jsonlへ追記、再呼び出しは完了済みnameをskip、
   SIGKILLされた追記は最大1行のtorn tailとして検出・破棄。
   assembleが全行再検証+集計ハードチェック+正準出力生成を行い、
   チャンク境界で認証が失われないようper-itemの
   item_check_failures記録を導入。run1〜run3とも4〜5チャンクで完走。
2. **K2395 CSVのパースバグ（本kit側）**: cell_types列のグループ区切りは
   「:count」+**スペース**（クォートなしカンマ混在フィールド）。
   最初の実装は「:」終端再グループ化で、多胞型を持つ106行が
   偽mismatchになった（例: "10:12 8" のスペース結合で
   キー"16,14"という化けcellが発生）。再結合→スペース分割に修正し
   全732行well-formed確認。
3. **cyclic番号付け規約の特定**: K2395の命名は「正準生成子の辞書順」
   （ subgroup key順ではない）。自分の列挙順をgens辞書順に変更し
   全732行でname一致を確認（m=4で位数4要素のlex-min正準化は
   K2395と同一・既存のバグ修正済み実装のまま）。
4. **インフラエラー**: run3掃引中に2回「Koyeb remote command失敗」
   （成果物同期失敗）。1回目は実行自体が失われ、2回目はチャンク再実行
   による**完全重複行442行**（内容衝突0）がresults.jsonlに残った。
   重複は全てbyte-identicalだった点は決定性の副次的証拠。run3は
   クリーン再実行（結果: run1/run2/run3のresults.jsonl完全一致）。
5. **K番号レース**: 他レーン（EXC-KCURVE 1115z・INTERLEAVE 1145z）が
   K2397で同窓衝突し後出版側がK2398へ改番するのを眺めた後、本kitは
   **K2399**を採番（出版前に最新mainを再取得して確認）。

## 結果（詳細はK2399 item・kit README）

- repro12: 全行一致（D4G訂正行含む）。cross: **732/732 per-lattice一致**
  （集計・witness例も一致）。A4/A4\*族: **{11,13,14,15}は両族で不実現**
  （4親1464格子の有限censusでopen値は全て不実現）。
- 両族union={2,…,10,12}で**16は族内不実現**（Z4/D4族との顕著な差異）。
- **10∈ach(4)の族内witness**（A4-m4の45格子+A4\*-m5の6格子・
  c=(17,−23,17,−3,−8)/40・R²=59/80）。
- **7∈ach(4)の族内witness 160格子**（A4-m3c-00・c=(14,−31,14,9,−6)/45・
  R²=98/135）。ascent・RND2に次ぐ第3ルート群。
- 新Delaunay胞型4種: (6,15,18,9)・(8,18,17,7)・(9,20,18,7)・(9,24,24,9)。
- アンカー: A4\*=A4-m5c-100（gens (1,2,3,4)）がK2393 A4s行と完全一致。
- 3回byte-identical（results.jsonl sha256 67c23ab5…・JSON 9cff4f55…）。
  checks=7485 failures=0（assemble時）+全行item_check_failures=0。

## エピステミック状態

- 各格子のachは全称（L1-L4）。族掃引は有限censusでrank-4全体の全称
  定理ではない。11×11空盤はUNKNOWN（不変）。verdicts不消費。
- check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）。
  PC到達不可（scheduled task実行）。

## 次回への引き継ぎ

1. **K2395半出版の完了はまだ**: script・README・MANIFEST・K2395 item・
   session logが未出版のまま（本セッションでは干渉を避け、本kitの
   cross-checkが出版outputの独立確認を提供したのみ）。次回ランが
   続行する場合は本kitのscripts/lat4_a4_super_sweep.jsの
   enumerateSubgroups/superLatDef/censusDefがK2395規約と
   全732行で一致することを利用できる。
2. open値探索の次候補: 非積親（ZPYR系）の族掃引、index m=6
   （(Z/6)^4の位数6部分群は全cyclic・600/親・コストはm=5の約4倍）、
   D4G型coset族の一般化（K2393次課題(a)）。
3. 10-witnessのon-set胞の組合せ型の解明（新胞型(9,24,24,9)との関係）。
4. A4/A4\*族のL-type分布（2226型分類）への接続（K2393次課題(b)）。
