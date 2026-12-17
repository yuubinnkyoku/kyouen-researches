# 2026-12-17 1200z 長期レーン — tier-3 low完走×2（環境リセット越え）とK2581への第三者交叉検証

## セッション概要

1130z公刊resume証書（compact2 + donerows=70,541）からm=65-on-65 canon grindの
tier-3 low（1e9<e≤2e9・246軌道）を独立に完走（第一実行・12:47Z・10窓+中断1）。
2e9-5e9バンド先頭39軌道まで進めた時点（13:03Z）で**実行環境リセット**により
`/home/user/work` 全喪失。公刊blobのみから全再構築して再実行（13:40Z完走・9窓）。
出版前の最新main再取得で、並走1215zセッションが同一のtier-3 low完走を
K2581・kit circle-65-canon-grind-tier3low-1215z-20261217として出版済み（13:12Z・
HEAD 09fb6a63）と判明。全値が完全一致したため、0315z/1100z慣例に従い本セッションの
成果は**第三者交叉検証**として出版（xcheck kit + K2581追記 + 本log）。
新規K item草案は破棄（採番取り消し・次回はK2582から要確認）。

## タイムライン（実験事実）

- 12:02Z セッション開始。最新main HEAD a838f8bf（1100z xcheck出版）を確認。
  1130z kit README/REGENERABLEから再現手順を取得。
- 12:03-12:20Z エンジン再構築（canon65.js sha256 451556e1…一致）・census再生成
  （8df102ba…一致・170秒）・plan再生成（08ae539a…一致・71,571軌道）・
  resume再構築（70,541行・`--emax 1e9` attempted=0・集計一致）・回帰ゲート
  （canon-validate66on65 1009/1009・allMatch true）。
- 12:20-12:47Z 第一実行: tier-3 low 246軌道を275秒窓×10（試行33/27/27/26/27/
  32/26/23/17/2軌道・うち1窓はbash 300秒上限で中断も完了分は永続化・ABORT 0・
  CYCLIC 0）で完走。`--emax 2e9` attempted=0・budgetStop=false。
  **集計値を記録**: sumClosed=386,683,887・sumClosedMultSum=400,762,310・
  cyclic=0・sumLeaves=33,902,015,291・byK{2:138,3:79,4:29}・byH{1:228,2:16,4:1,8:1}・
  zeroClosed=0・snapshot合計 1,010,357,032/1,052,322,777/0・prefix性OK。
- 12:47-13:03Z 2e9-5e9バンドに着手（21+18軌道=39軌道完了・70,826行）。
- **13:03Z 環境リセット**。`/home/user/work` 全喪失（第一実行の生record・
  39軌道分の未記録進捗・エンジン・窓ログ）。39軌道分は集計記録前に失われ
  証拠価値なし（損失として記録・再実行対象）。
- 13:05-13:15Z 公刊blobから再取得・再構築（全sha256一致: canon65.js 451556e1…・
  run66on65.jsonl 2337d182…・compact2 4 part・census 8df102ba…・plan 08ae539a…）。
  resume再構築70,541行・attempted=0再確認。
- 13:15-13:40Z 再実行: tier-3 low 246軌道を280秒窓×9（38/32/32/31/30/27/23/21/12
  軌道・ABORT 0・CYCLIC 0）で完走。**第一実行の記録済み集計と全値一致**。
- 13:41Z 最新main再取得 → 1215zのK2581出版（13:12Z）を検出。全値一致を確認し
  第三者交叉検証に位置づけ直し。

## 交叉検証の結果（K2581正本との照合・すべて一致）

1. run65-out.jsonl（70,787行）sha256 `7a261ffa…` が1215z REGENERABLE記載値と
   完全一致（byte-identical・246新規recordの全フィールド同一）。
2. 公刊grindcompact3（36,986行）との行レベル照合 36,986/36,986完全一致
   （valueDiffs 0・missing 0・extra 0）。
3. 集計三方一致（第一実行・再実行・K2581公刊値）: 上記タイムラインの全値。
   sumNodes=114,131,338,230も一致（K2581 README記載値）。
4. 独立選択スポット電池 canon-spot65t3x（新規・10ケース）: band両端・h>1 strata
   （hFirst 98822 h8・hMedian 273285 h2・hLast 876 h2）・k4両端・LCG4件。
   リプレイ全フィールド一致10/10・直接runCasePruned一致5/5（e≤1.3e9）・allPass。
5. 決定性スポット canon-det65t3x: rep 1000/98822/272591 ×2回 byte-identical
   （1215z det選択 1000/98300/272591 と別repを含む）。
6. resume証書実働検証: 公刊compact3 + donerows=70,787 → 再構築70,787行 →
   `--emax 2e9` attempted=0・集計完全一致（rebuild-test-t3x.json）。
7. 回帰ゲート: canon-validate66on65 1009/1009・allMatch true。

## 実装・運用の事実

- **maxNodes引き上げ**: tier-3 lowは最大軌道 e=1.99e9 で nodes≈4e9 が見込まれ
  デフォルト2.5e9ではABORTする可能性があるため、`--maxnodes 1e10` で実行
  （結果: 全窓ABORT 0・nodes最大は bandLast rep 272591 の記録値どおり）。
  完了recordの証明値（closed/closedMultSum/cyclic）には影響しない
  （complete=trueは全DFS終了時のみ書かれる）。
- 窓サイズ: 第一実行275秒（bash 300秒上限内）・再実行280秒。中断1回
  （bash上限到達）もrecordのappendFileSync永続化とrep|prefixキーのresumeで
  無被害（1215zも同一事実を観測）。
- 実行速度: 再実行の窓あたり完了数は第一実行より大きい（38/32/… vs 33/27/…）。
  e昇順で同一frontierを処理しているため、環境負荷差とみなされる
  （決定性には影響しない・recordはbyte-identical）。

## 技術lesson

- **環境リセットはgrind中に起こる**: 本セッションは1回目のリセットで
  未出版の生recordを失った。喪失を防ぐには「バンド完走ごとに即出版」が
  最善（1215zはまさにその運用で先に出版し、本セッションはxcheck側に回った）。
  集計値の事前記録（本セッションが12:47Zに実施）はリセット後の再実行を
  「再現性検証」に変換できるため、バンド完走時点で必ず記録する価値がある。
- **窓境界非依存の決定性**: 2実行は窓分割・中断パターンが異なるにもかかわらず
  byte-identical。resume機構（rep|prefixキー）とappend-only出力の設計が
  窓運用に完全に依存しないことを2例目として実証（1例目は1215zの中断窓）。
- rebuild+append構成の再現性: 「compact2再構築70,541行 + 246新規record」が
  1215zの生grind出力とbyte-identicalになったことは、REGENERABLE記載の
  再生成手順（compact3からの再構築）と生ファイルが同じsha256を持つ理由の
  機械的説明にもなった（compact3は生ファイルから {i,c,m,l} を抽出したもので、
  再構築ファイルはnodes=0で異なるsha256 4648d374…。REGENERABLEの記載は
  生ファイルのsha256を指す）。

## エピステミック状態

- tier-3 low（246軌道）の閉包は全て非円循環（cyclic 0）。累積70,787/71,571軌道
  = 98.91%（割当 558,082/565,278 = 98.72%）。3実行（第一実行・再実行・1215z）で
  全値一致・run65-out.jsonl byte-identical。
- tier-3 mid（2e9-5e9・231軌道・sumE 7.397e11）は未着手（本セッションの39軌道分
  はリセットで喪失・無効）。次frontier rep 98118 (k3, h2, e=2,091,459,040)。
- m=65-on-65全体は未完（残784軌道）。**maxCircle(65)≤64 は open**。
- **11×11空盤は UNKNOWN 不変**・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）・PC到達不可（scheduled task）。

## 次回レジューム

1. **tier-3 mid（2e9-5e9・231軌道）のgrind**: 正本は1215z kitのresume手順
   （grindcompact3 part-00..03 + doneRows 70,787）から
   `--emax 5000000000 --budget-ms 275000 --maxnodes 10000000000` の窓反復
   （1軌道あたり推定20-40秒・全体約2時間）。1215zが並走して進めている
   可能性が高いため、必ず最新mainのresume証書から再開し、出版済みなら
   その時点までのdeltaでxcheck/延長を判断する。
2. tier-3 mid以降（5e9-1e10・125軌道）も単窓で完了可能（1軌道≤60秒）。
   1e10-1e11（287軌道）は1軌道60-600秒で窓実行の限界に近く、
   canon-slice65（DP計数駆動適応スライス・resumable）の本格適用が先決。
3. h>1軌道の優先度: tier-3 mid以降にh2/h4/h8軌道が増える場合、
   Σe/h削減の観点で先行処理の価値がある（canon-run65はe昇順のため
   --rep指定で個別先行可）。
4. 次回の新規K採番はK2582から要確認（K2579/K2580は高速レーン1200zが、
   K2581は1215zが使用済み）。
