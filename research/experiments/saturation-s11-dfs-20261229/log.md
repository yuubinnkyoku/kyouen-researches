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

---

# 第2ワークブロック（同日 20:35Z-、env-reset後の再構築セッション）

- 20:45Z: 第1ブロックの成果8ファイルを main に push（commit e386514a、fetch-back全ファイル一致確認）。
  K8071 空きは push 直前に search_commits で再確認（0ヒット）。並走する新規コミットはなし
  （HEAD 6d33c671 のまま）。
- 20:42Z: 曲線テーブル再生成（F_5..F_11 全一致、11x11=168,167曲線）。
- 20:43-20:55Z: search.js v2 リファクタ（makeSearcher/runChunk・プレフィックスフィルタ
  s1..s5・--chunk CLI・module.exports）と run_chunks.js（適応チャンクgrindランナー:
  タイムアウットで1石深く分割、最深チャンクはTLE倍増再試行、進捗JSONLが唯一のセッション間状態、
  カバレージ判定 DONE自身/DONE祖先/全子完了、ルート範囲分割に対応）を作成。
- 検証: 較正ラダー v2 で node 数完全一致（1806/13179+5/41405/293256+6/1840411/76/1789/65652/2101710）。
  5x5 k5 rep 全144 (root,s1) チャンクの witness 合計が非制約実行と一致（プレフィックス完全性）。
  8x6 span（既知 UNSAT）をチャンクgrindで完走: 単発・予算切れ再開・ルート分割の全経路で
  ALL-ROOTS-DONE・witness 0。coverage 判定バグ（root TIMEOUT時に全子完了でも未カバーと
  みなす）は8x6テストで発見・修正済み。
- 20:52Z: 11x11 k=8 span grind を2プロセスで起動（roots 0-2: progress-11-8-span-r012.jsonl、
  roots 3-5: r345.jsonl、BASE_TLE=60s、MAX_DEPTH=5、budget 100000s、env-resetまで稼働）。
  並行して 8x8 k=7 rep 較正を再実行、完了後 r345 側がgrindに参加。
- 実測: このサンドボックス世代は ~46k dfs-nodes/s 単线程（8x6 span 2101710 nodes/45.1s）。
  probe環境の ~15倍。全6根 k=8 は数セッションで見通せる可能性。
- 運用メモ: bash の `A && B & C &` はチェイン全体をバックグラウンド化する（変数展開が
  壊れる）。バックグラウンド起動は1行1ジョブ・リテラルパスで。
- 誠実なstatus: s_11 の値は依然主張しない。grind進捗は進捗JSONL（repoにcommit）のみが
  永続状態。UNSAT確定時は進捗JSONLの全DONE記録の再検証（被覆の再計算）を経て初めて
  s_11>=9 を主張する。witness発見時は独立検証器で再検証の上 s_11=8（K0149反例）。

## 次回への引き継ぎ（更新）

- grind再開手順: 最新 main から output/progress-11-8-span-r012.jsonl と r345.jsonl を取得し、
  `node scripts/run_chunks.js 11 8 output/progress-11-8-span-r012.jsonl 100000 60 5 0-2`
  （r345 側は 3-5）を setsid nohup・絶対パスで起動。curves_11.json がなければ
  `python3 scripts/build_curves.py` で再生成（F_11=95670 ゲート）。
- セッション終了時（または定期的に）: 進捗JSONLを repo に commit する（重複レコードは
  無害、被覆判定は冪等）。並走セッションとの二重grindも無害（チャンクは決定的）だが
  CPUを食うので /proc で既存 run_chunks プロセスを確認してから起動すること。
- 8x8 k=7 rep が完了していたら calibration.txt に追記して commit。
- k=8 全根カバー後: k=9 (span, k=9 < s_10=10 で有効) を同様に grind する。
  k=8 UNSAT + k=9 UNSAT で s_11=10（K0320 witness と併せ s_11=10 確定）。
  k=8 witness なら即 s_11=8。

## 第2ワークブロック続（21:07Z〜, env-reset前の同一セッション継続）

- 21:07Z時点で env-reset は未発生・両grindプロセス生存（pid 1376: r012, pid 2129: r345）。
  前ブロック末尾のチェックポイントpush（21:07Z発）は r345 进捗ファイルが当時未作成だったため
  失敗していた（run_chunks は最初のレコード追記時にファイルを作る; r345は最初のチャンクが
  まだ走行中だった）。→ r012分のみで再push（commit a1cc17b6, sha256照合push手順）。
- **verify_progress.js を新規実装**（進捗JSONL独立検証器: UNSAT主張の前提条件ツール）。
  - 被覆意味論を run_chunks.js とは独立に再実装（厳密プレフィックス列挙方式）。
  - レコード構造検証・意味論的異常検出（WITNESS欠落・細分化済TIMEOUT再実行・DONE祖先下の
    無駄再実行）・WITNESSのcurves再検査・--sample N（最安N個のDONEチャンクをTLEなしで
    再実行し node数・witness数の完全一致を要求）。
  - 検証器自体の検証（すべてPASS）: 7x5 span 単発 grind → VERIFIED-ALL-ROOTS-COVERED,
    doneNodes=65652（ラダー完全一致）, --sample 3 完全一致。BASE_TLE=0.15s で細分化経路
    （99レコード・2 TIMEOUT細分化・異常0・全根カバー）。負対照: 切詰め→VERIFIED-PARTIAL,
    偽witness [0,1,2,3,4]→witness-recheck FAILED, 破損レコード(s2<s1)→INVALID+verdict降格。
  - 実運用 11x11 r012+r345（検証時49レコード）: badRecords=0, 異常0, witness 0,
    frontier は稼働中2プロセスの分割列 (0→1→2→s3進行中 / 3→4→5→s3進行中) と一致。
  - README（検証器セクション+reproduce行）・K8071（artifact+主張5）・MANIFEST 更新。
- 運用: UNSAT主張の手順は「run_chunks が ALL-ROOTS-DONE → verify_progress が
  VERIFIED-ALL-ROOTS-COVERED（--sample付き推奨）→ 初めて s_11>=9 を主張」に確定。
