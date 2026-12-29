# 2026-12-29 s_11 8/9石決定レーン: DFS手法の takeover stake とツールキット出版（高速レーン）

- 日時: 2026-12-29T20:45Z 前後
- 作業時観測 HEAD: 6d33c671（20:28:21Z）
- branch / PR: なし（main直接）

## Takeover stake（bar-expired orphan）

- **先行宣言の確認**: `a45a626d`（2026-11-21T07:22Z）"s11 minimal-maximal 8/9-stone decision
  (standard board): single-owner declaration note" が本目標（s_11 の 8/9石決定）を
  SAT/kissat 4.0.4 アプローチで単一オーナー宣言していた。
- **沈黙の確認**: 宣言以降 5週間、同レーンからの実行成果（census分割公表・SAT kit・決定実行・
  witness/UNSAT）は main 上に見つからない（search_commits "s_11"・"kissat"・"9-stone" 等で
  2026-11-21 以降の決定系コミット無しを確認。n11 系のコミットはすべて空盤 battery =
  長期レーンの領域で無関係）。
- **takeover**: repoの bar-expired orphan takeover 慣行（同日の n11-12124 battery takeover3 stake
  2026-12-29T19:57Z 等の先行例）に従い、本高速レーンが s_11 8/9石決定を takeover する。
  手法は先行宣言の SAT/kissat と独立な全探索 DFS（D4-span簡約 + 較正済み search.js）。
  先行宣言ノートは書き換えずそのまま残す。先行レーンが結果を先着出版した場合は
  first-published-wins 規約に従う。

## やったこと（本セッション）

1. 11x11曲線テーブル（168,167曲線・禁止四点組95,670 = K0057 F_11 一致）と 5..10 用を再構築。
2. 全探索器 search.js を実装。開発中に4件のバグを発見・修正（pair-scan cnt の1ずれ・
   新石のinS設定前のイベントループ・unsafe時の巻き戻し副作用漏れ・rep modeの根の再配置）。
   最終版は全状態不変量検査器（毎配置後に cnt/coverCnt/cnt2count/unc/nDoomed2 をゼロから
   再計算して一致確認）を 5x5 k=5 rep 完走で通過。
3. 較正ラダー: rep mode で s_5/s_6/s_7 を両側再現（k=s_n-1 UNSAT・k=s_n SAT・証人は
   プログラム内独立再検査で確認）。span mode（D4-span簡約・妥当条件 k < s_{n-1}）を
   (5,3),(6,4),(7,5),(8,6) で全て UNSAT 再現。K0320 の11x11 10石 witness を陽性対照として再検証。
4. 11x11 k=8 span をプローブ（計3回・60-111秒）: ~2.4-3.9k nodes/s・第2石=1の単一部分木が
   100秒超・f==2 doomed-anchor は不発火。外挿 10-40 core-hours → 単一セッションで決着不可。
5. env-reset（~20:35Z・39番目のwave）で作業ツリーを喪失。全成果物をセッション記録から再構築し、
   較正3件（5x5 k4 rep 1806 nodes・5x5 k5 rep 13179 nodes/5 witnesses・7x7 k5 span 65652 nodes）
   が完全再現することを確認して出版。
6. 出版: 実験キット saturation-s11-dfs-20261229（README・scripts 2・output 2・MANIFEST）+
   K8071（method, computed）+ 本ログ。

## 誠実なstatus

- **s_11 の値は主張しない**（8<=s_11<=10 のまま）。k=8/k=9 とも未決着。
- 8x8 k=7 rep（較正の拡張）は根0/1完了・0 witness で env-reset により殺された（再実行は較正として
  有用だが s_8 の値主張ではない）。9x9 k=7 span は根0完了前に殺された。いずれも次回再実行。
- 11x11空盤は UNKNOWN 不変・verdicts 不消費・WIN/LOSS判定は chain owner 専権（本レーンは
  maximal-safe（飽和）問題のみを扱い、空盤ゲーム木には触れない）。

## 次回への引き継ぎ（高速レーン）

- 11x11 k=8 span を chunk=(root, 第2石) 単位で分割実行する runner を作る（進捗JSONを
  chunk完了ごとに永続化・次セッションが再開）。2コア並列。UNSAT完走なら s_11>=9、
  witness発見なら s_11=8 で K0149 単調性予想に反例（高価値）。k=8 決着後 k=9 を同様に。
- 速度改善の候補（実測ベース）: place() の pair scan が熱パス（~1.1k curve touches/call）。
  曲線点のフラット Int32Array 化・trail の型付き配列化で 1.5-2x 見込み。f==1 の
  L2 scan は |L2| に比例（数百）で無視できる程度。
- 8x8 k=7 rep と 9x9 k=7 span の較正を再実行して calibration.txt を更新する。
