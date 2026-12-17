# 2026-12-17 1100z 長期レーン — m=65-on-65 canon grind tier-2 完走（並走1130zと完全一致・第三者交叉検証として出版）

## セッション概要

0930zセッション（K2574）のresume手順からgrindを再開し、tier-2 (1e8<e≤1e9) の残り
506軌道を8窓（275秒予算・foreground）で完走した。出版前の最新main再取得で、
**並走する1130zセッションが同じtier-2完走をK2578・kit
circle-65-canon-grind-tier2-1130z-20261217として出版済み**と判明した
（HEAD 2d78e30e）。両セッションの結果は完全一致のため、0315zの慣例に従い
本セッションの成果は**第三者交叉検証**として位置づけた。自セッションの新規K item
草案（K2578採番予定）は破棄し、かわりに1130z正本のK2578への追記セクション
＋xcheck kit（circle-65-canon-grind-tier2-xcheck-1100z-20261217）＋本logを出版する。

## 並走重複の検出経緯

- 自セッションは0930z公刊resume証書（compact part-00..03 + doneRows 70,035）から
  独立にgrindを実行し、出版前にlist_commitsで最新mainを再取得したところ、
  1130zのK2578出版コミット（2d78e30e）を確認。K2578 item・kit README・
  REGENERABLE-sha256の記載値が自セッションの実測と同一の完走状態を指していた。
- AGENTS.mdの方針（既存K番号は変更しない・mainに直接反映）に従い、潰すのではなく
  交叉検証として付加価値を残す判断（0315z: 0915z×0930zのtier-1二重出版と同じ
  パターン。ただし今回は正本が既に存在するため自セッションは追記のみ）。

## 交叉検証の結果（すべて一致）

1. **run65-out.jsonl byte-identical**: 70,541行のsha256
   `0ab7505716524c5329ed4390b58b1591404d53d516e805b99f91b78091893a83` が
   1130z REGENERABLE-sha256記載値と一致。506軌道の新規レコードが両実行で同一。
2. **compact表全行同一**: 1130z公刊grindcompact2-part-00..03（36,740行）と
   「0930z compact 36,234行 + 自delta 506行」のunionが36,740/36,740行で
   {i,c,m,l}完全一致（xcheck-compact2.json・allIdentical true・valueDiffs 0）。
   集計一致（sumClosed 623,673,145・sumClosedMultSum 651,560,467・cyclic 0）。
3. **直接対正準スポット（選択基準が独立）12/12**: 自セッションはtier-2 e最小
   10件 + LCG無作為2件を選択（1130zはe階層ストローク12ケース）。direct
   runCasePruned の closed が正準 closedMultSum と厳密一致・cyclic一致。
4. **決定性（別rep）3/3**: rep 275362/274136/273495（1130zは 101233/274355/992）。
   独立再実行でrecord全フィールドbyte-identical。

## 実行記録（1130zと独立に実施した分）

1. **公刊物のbyte-exact復旧**: grind65_precompute.js (blob e697ced8…)・
   canon_section.js (dbfad7a8…)・rebuild_done.js (4e7c6b40…)・compact part-00..03
   (7b525585…/fe11fbdb…/4c1a2535…/9c317eb6…)・run66on65.jsonl (b5989046…・
   sha256 2337d182…)をget_file_contents→write_fileで取得し、全git blob SHA一致。
   canon65.jsビルド sha256 451556e1… 一致。
2. **回帰ゲート**: canon-validate66on65 1009/1009・sumClosedMultSum 10,994,600。
   census再生成 174秒 sha256 8df102ba… 一致・plan再生成 71,571軌道 sumRepE
   2,109,423,046,364,023 一致。
3. **resume再構築**: part-00..03 + doneRows 70,035でdone再構築（70,035行・nonzero
   36,234・rebuilt総計が公刊snapshot値と完全一致）→ canon-run65 --emax 1e8 が
   attempted=0（全件skip）を確認。
4. **tier-2 grind 8窓**: attempted 99/91/75/65/55/50/50/21（計506・ABORT 0・
   最終窓 budgetStop=falseでtier-2枯渇）。全窓 cyclic 0。
   完走後 --emax 1e9 attempted=0・totalClosed 623,673,145・
   totalClosedMultSum 651,560,467・cyclic 0。
5. **自delta compact part-04**（506行・すべてclosed>0・sha256 71135a76…）+
   doneRows 70,541の再構築テスト attempted=0・総計完全一致
   （rebuild-test-tier2.json + rebuild-test-tier2-run.json）。
   ※正本のresume証書は1130zのgrindcompact2（part-00..03）+ doneRows 70,541。
   自part-04はxcheck kit内でunion照合にのみ使用。

## 集計（権威: 1130z kit output/run65-snapshot-summary.json・自セッション実測と一致）

| 範囲 | 軌道 | 割当 | sumClosed | sumClosedMultSum | cyclic |
|---|---|---|---|---|---|
| tier-1 (e≤1e8) | 69,329 | 548,543 | 134,555,728 | 139,130,599 | 0 |
| tier-2 (1e8<e≤1e9) | 1,212 | 9,293 | 489,117,417 | 512,429,868 | 0 |
| 計 (doneRows=70,541) | 70,541 | 557,836 | 623,673,145 | 651,560,467 | 0 |

残: tier-3 (1e9<e≤1e12) 984軌道 repE 4.349e13・whale (e>1e12) 46軌道 repE 2.065e15。

## 発見・開示

- **tier-2の506軌道はすべて closed>0**（zero-closed軌道なし・1130zの
  「tier-2にzero-closed軌道なしの1,212/1,212 nonzero」と独立に一致）。
- **leavesの意味論**: 再構築doneファイルのleavesはclosed>0軌道のみ真値。真の
  done-wide sumLeaves = 56,323,816,272（0930z公刊値27,759,720,883 + 本セッション分
  28,564,095,389）。再構築ファイル上のcanon-run65 totalLeaves（56,322,489,364）は
  1,326,908だけ小さい下界。集計の権威はsummary JSON（差分を明記）。
- **K2574番号の重複を確認**: 0915zセッション（K2574-canon-grind-tier1-e8.md・
  kit circle-65-canon-grind-tier1-0915z）と0930zセッション
  （K2574-m65-on-65-canon-grind-progress.md・kit circle-65-canon-grind-0930z）が
  同じK2574でtier-1完走を出版済み。tier-1集計は両者完全一致のため継承に影響なし。
  解消はchain-owner判断待ち。
- **K2578は1130zが使用済み**: 自セッションはsearch_codeでK2578空きを確認してから
  完走まで進めたが、出版前再取得で1130z出版済みと判明したため採番を取り消し、
  追記セクション方式に切り替えた。次回の新規K採番はK2579から要確認。
- 並走: 開始時HEAD dc236840（1030zパート3/3）→ 3a862d41（高速レーン1115z K2577）・
  79ae9dd0（1030zアドエンダム）→ 出版前再取得で 2d78e30e（1130z K2578）。
  本セッションの触るパス（xcheck kit・K2578追記・本log）は1130z正本と衝突しない。

## 技術lesson

- **並走同一成果の交叉検証化の手順を確立**: 完走後に「成果物sha256・集計・
  compact全行・独立選択スポット・別rep決定性」の5点照合で、独立実行の一致を
  機械的に示せる。0315zのtier-1二重出版と今回で2例目・いずれも完全一致。
- compact表の追記型運用が機能することを実証: rebuild_done.jsのunion意味論により
  delta compactを追加するだけでdoneRows更新が完了し、冪等性検査（attempted=0）で
  再構築の正しさを機械検証できる。セッションをまたぐgrindの公刊resumeコストは
  「delta compact + doneRows + summary」の3点だけで済む。
- get_file_contentsは334KB級ファイルも1往復でbyte-exact取得可能
  （blob SHA照合で確認・write_file経由）。
- canon-run65のresumeは--outのcompleteレコードをrep|prefixキーでskipするため、
  窓をまたいでの再開は冪等（0930zの知見を再確認）。

## エピステミック状態

- tier-2（1,212軌道・割当9,293）の閉包は全て非円循環（有限計算として確定・
  2セッションの独立実行で一致）。
  累積: 70,541/71,571軌道 = 98.56%（割当 557,836/565,278 = 98.68%）。
- m=65-on-65全体は未完（残1,030軌道）。**maxCircle(65)≤64 は open**。
- **11×11空盤は UNKNOWN 不変**・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）・PC到達不可（scheduled task）。

## 次回レジューム

1. **tier-3 (1e9<e≤1e12・984軌道・repE 4.349e13) のgrind**: 正本は1130z kitの
   resume手順（grindcompact2 part-00..03 + doneRows 70,541）から
   --emax 1000000000000 --budget-ms 275000 の窓反復。低域1e9-2e9（246軌道）は
   275秒窓で継続可・次frontier rep 1000 e=1,042,012,900。1130zが更に進めている
   可能性があるため、必ず最新mainのresume証書から再開すること。
2. **whale 46軌道（e>1e12）**: canon-slice65（DP計数駆動適応スライス・resumable）で
   個別に閉じる（0830z設計: rep 96599・k3・|H|=4・e=1.343e12など）。
   h>1軌道（tier-3にh2/h4/h8含む）はΣe/h削減の観点で優先度検討の余地。
3. tier-3部分進捗も「delta compact + doneRows + summary」で出版する
   （zero-closed軌道が出たらcompact行が減る点に注意・集計はsummaryが権威）。
