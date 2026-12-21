# 2026-12-14 n11 cohort C v2 監査 addendum 16（0700z・長期レーン）

- 実行者: Vibe長期レーン（scheduled task・毎時運行・並走可能性あり）
- 前回: addendum 15（commit 634d3e2c・idx 196クローズ・done 164/309）+ 0510z xcheckセッション（aa160953）
- 今回: idx 197-219の23スコープクローズ・done 187/309・heavy 33不変・resume idx 220
- 出版: addendum 16キット commit 19f4b21d（fetch-back 8/8 sha256一致）+ 本ログ

## エピステミック状態（慣例開示）

- **11×11空盤はUNKNOWNのまま**。verdicts不消費。監査はkit輸送整合の検証であり探索の再実行ではない。WIN/LOSS裁定はchain-owner専限。nodesはdf-pn ledger counts（距離ではない）。全行adoption-pending scratch。check.py/build.py未実行（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。

## セッション概要

- サンドボックスリセット6回目以上（n11audit6消滅）→ published stateから再構築（worklist 309行・done 164・heavyはdone gap 33個から事前復元し再fetchゼロ）。
- idx 197（e15-outofscope-judgment・385行大型スコープ）: 129 OK（data/* 14行含む直接fetch）+ 8外部入力（転写解決: idx 185/187/189/196と同一pin）+ 245 UNPARSED（244良性prose + 1 malformed pin）+ 3重複テキスト行 → **RUNNER-EDGE-3により手動クローズ**。
- idx 198-219: 残り22スコープ。うち3スコープがキット全体MISMATCH（C8級#2/#3/#4→修復）、1スコープがVARIANT-E全行UNPARSED（再検証で解決）、1スコープがC8級#5（末尾切断）→修復。

## FINDINGS

1. **FINDING C12（新規・idx 197）**: e15-outofscope-judgment manifestのe3_search-4.log行のpinが**65文字**（9文字目の後ろに余分な"e"挿入）: manifest `afe250a64ea5e3104...` vs 真pin `afe250a64a5e3104...`（idx 187 inputs監査の直接fetchで実証済み・idx 196でも転写済み）。wrong-at-publish。owner action: 両manifestの当該行をrepin。
2. **FINDING C8-class #2（idx 205・修復済み）**: e2-collision-census-20261209の6行全MISMATCH、全行 sha256(fetched+"\n")==pin（出版時末尾改行輸送損失・commits 00d231af/b16cea3d）。修復commit **38df1227**（6ファイル改行復元・pre-push hash gate 6/6）→ 再監査6/6 OK。
3. **FINDING C8-class #3 + C9-class #13（idx 207・修復済み+owner action残）**: e2-master-equation-branches-20261209の13行MISMATCH。12行はPLUS-NEWLINE（修復commit **cbcf910a**・再監査12/12 OK）。README.md pin 536ee5fdは出版バイトのいかなる変換とも不一致=wrong-at-publish（C9級#13）。改行復元後のREADME確定sha256は`4f3032d970a4cd72a2b236414edf1345e1db7eefaf0e9948a377c5157d4760af`。owner action: manifestのREADME行を4f3032d9...にrepin。
4. **FINDING C8-class #4（idx 211・修復済み）**: e2-partner-spectrum-20261209の5行全MISMATCH、全行PLUS-NEWLINE。修復commit **7bbd7174**→再監査5/5 OK。
5. **FINDING C8-class #5・末尾切断変種（idx 216・修復済み）**: e2-quartet-partner-orbits-second-host-reexecのrun1/run2が、pin対象（72,618B・sha 69acc224）の**63,943B行境界切断prefix**として出版されていた（出版輸送での末尾損失）。キット自身のpin検証済みdeterminism-check.txtが「run1==run2==published・72,618B・69acc224」を文書化しており、本来内容はオリジナルキットのpin検証済み完全ログに一意確定。修復commit **16a972f1**（原キットの完全ログをbyte-exactで復元）→再監査2/2 OK。**reexec証跡の捏造ではない**: 復元内容はキットが文書化した決定論的出力そのもの。
6. **VARIANT-E（新規manifest形式変異・idx 215/216）**: `<path> sha256=<pin>` 形式（path-first + リテラル`sha256=`接頭辞）。標準parserは全行UNPARSED。variant再検証: idx 215は4/4 OK（欠陥なし）・idx 216は4 OK+2 MISMATCH（→C8級#5）。C6変異族の拡張（A: path-first列順・B: repoルート・C: literal-prefix・D: `*./`接頭辞・E: `sha256=`付きpath-first）。
7. **RUNNER-EDGE-3（新規・idx 197）**: manifest内のリテラル重複テキスト行（"unchanged."×3・"amendments are unchanged."×2）により、key重複排除設計の記録行数が382で頭打ちになり385に到達不能→自動finalize不能。idx 153（RUNNER-EDGE-1）と同じ手動クローズ条項で対処。将来のrunnerはdistinct-key数で判定するか重複マーカー行をpushすべき。

## RUNNER-EDGE-4の根特定とrunner6/7（最重要の実装修正）

- **観測**: idx 197監査中に2回、cc-rows/0197.jsonが~285行（~72KB）と~350行（~89KB）でリセット（~270行と~350行の検証済み行が喪失・全て冪等refetchで復旧）。
- **根原因**: 単一ファイルのper-row stateが**read_fileの~64KB黙って切断**を跨ぐと、runner5の`JSON.parse(sraw)`が失敗→`st`が黙って再初期化される（`if (sraw) { try { parse } catch {} }`のフォールスルー）。過去セッションの「read_file不安定」という解釈の一部はこれだった可能性が高い（小ファイルは本当に過渡的failもある: 今セッションも4連続fail→リトライ成功を複数回観測）。
- **runner6.js**: rd()を4回リトライ・永続fail時は`RUNNER6-RD-UNREADABLE`をthrowしてバッチ中断（状態ファイルを黙ってリセットしない）。オプションファイル（mcache/cc-rows初回）はallowMissing=true。
- **runner7.js**: runner6に加え、per-row stateを**80行チャンク分割**（cc-rows/<id>.json + <id>-c2.json, -c3.json, ...・各チャンク<64KB保証）で保存。64KB切断リセット級を構造的に排除。
- **supervisor.js/supervisor2.js**: バッチ前後のstate完全性検査・リセット検出時のunion-merge復元・doneリスト保護。supervisor2はrunner7のチャンク対応版。
- 両runnerともrunner4/5からの差分はrd()とstate読み書きのみ（fetch/parse/finalizeロジック0変更・diffはキットscripts/に出版済み）。

## 教訓

1. **64KB read_file切断は「読める」**: エラーにならず黙って切れる。単一JSONのstateは64KB超で必ず壊れる。大きいstateは行分割（チャンク/JSONL）+ read_fileのoffset/limitページングが正解。
2. **`seq -f "%04g"`はゼロ埋めされない**（bash）: `%04g`は幅4だが0フラグが機能せず、`printf "%04d"`を使わないとforループが黙って空回りする（今セッションで実際に発生・idx 198-219の集計が0行になって発覚）。
3. **kit全体MISMATCHの最初の検査はやはり sha256(fetched+"\n")==pin の全行一括**（C8ルーチン）: 今セッションのC8級#2/#3/#4はすべてこれで即確定。ただし**行境界で切れたprefixの場合はPLUS-NEWLINEでは拾えない**（C8級#5）: 「pin検証済みの同kit内検証文書（determinism-check等）が本来内容を一意に確定する」場合のみ修復可能。
4. **外部入力行の転写はworklist上の後続スコープでも再利用可能**: idx 196で検証済みのe3/e10/e12/branches_110のpin集合はidx 197の入力セクションと完全一致し、pin照合による転写で~45 fetchを省略した。
5. **manifestのpin長は64であると確認してから扱う**: 65文字pin（C12）はUNPARSEDに分類されるが、variant再検証で「形式変異」と誤認しないこと（hex長チェックで欠陥と確定できる）。

## 並走状況

- push前にlist_commitsで最新main確認: n11レーンの並走出版はなし（前回0510zのaa160953が最後・s0高速レーンはK2311-K2314を04:46-05:59Zに出版・監査領域と無衝突）。修復4コミット（38df1227/cbcf910a/7bbd7174/16a972f1）とaddendum 16キット（19f4b21d）は本セッションの単独出版。
- 2035z外部pinログclobber監視: 本セッションでは新規ファイルのみ作成（共有ログへの追記なし・FINDING C4プロトコル遵守）。

## owner actions蓄積（未実施・次回確認）

1. FINDING C12: e15-outofscope-judgment両manifestのe3_search-4.log行repin（65文字→64文字正pin）。
2. C9-class #13: e2-master-equation-branches manifestのREADME行repin（536ee5fd→4f3032d9...）。
3. （前回からの継続）sidon witness 5行両manifest repin・idx 184 README行repin・verifier改訂時にBAD行persist追加・C7級自己pin（idx 100/150/152/153/161/162/168）・C10（idx 166）・C2（23 MISSING）・idx 170 README2.md・FINDING-1/3。

## 次回レジューム

1. `state-cohortc-v2-0700z.txt`（addendum 16キット）からidx 220を再開。sandbox `/home/user/n11audit6/`が生きていればそこから（runner7+supervisor2が利用可能・cc-resultsにidx 197-219のfinal recordあり）。
2. **runner7+supervisor2を標準使用**（64KBリセット級は構造的に閉じ済み）。RUNNER-EDGE-3（重複テキスト行で382<385停滞）に遭遇したら手動クローズ。
3. 100% UNPARSEDスコープはvariant再検証（A/B/C/D/E: variant-verify.js族+d3・Eは`sha256=`付きpath-first parse）。キット全体MISMATCHはC8ルーチン（全行一括PLUS-NEWLINE→修復）→prefix切断は検証文書による内容確定→修復。
4. heavy 33はlight完走後。owner actionsの実施確認。
