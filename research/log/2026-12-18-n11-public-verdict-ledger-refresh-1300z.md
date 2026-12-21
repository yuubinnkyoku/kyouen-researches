# 2026-12-18 長期レーン 1300z: 公開verdict台帳第4回refresh（16513 third組立を68番目のソースとして消費・two_impl 2,413→2,415・conflicts全0）

## 経緯と着手判断

1200zセッション（第1〜4弾・HEAD a78c8cc8）のレジューム①を実行した。
1200z refresh（67ソース・rows 3,224）の後に出版された未消費ソースは、同セッション第4弾の
16513 third組立キット（commit a78c8cc8・`n11-16513-third-assembly-1200z-20261218/output/results-gate-16513.csv`・2行）のみ。
同キットのpreverify（`output/preverify.txt`）がtwo_impl 2,413→2,415（+2）・他全項目不変を投影済みであり、
本セッションはその投影を本番の全量再統合（X0再検証つき）で機械実現して台帳の正本を更新した。

並走確認: 作業前とpush直前に最新mainを再取得。並走0900zセッション（failure-q012-gap・commits f8da6d98..0120d70f・09:07-09:08Z）は
failure censusのJSON出力とK2616/K2615 addendumのみでverdict CSVの出版なし。`refresh-1300z`のsearch_code 0-hitでキット名の衝突もなし。

## 手法

1. **ソース完全性監査（再確認）**: GitHub code search `results-gate in:path extension:csv` = 69ファイル
   = 消費68 + dryrun 1本（185th midflight audit2・43行は185th harvest 14102の厳密部分集合・1200z監査と同一判定で除外）。
2. **入力取得**: 130ファイル（68 CSV + 60 MANIFEST + 160th baseline 2）をGitHub APIで取得し
   `/`→`__`命名でstaging（in4）。取得はラッパー行（"successfully downloaded text file (SHA: ...)"）剥離のうえwrite、
   16513 third CSVはkit MANIFEST pin（61ab521b...）とsha256一致で抽出正确性を事前検証。
3. **スクリプト**: 1200z出版の`public_ledger_refresh.py`（sha256 f9edee55...をfetchしてMANIFEST pinと一致確認）の
   1300z版（差分はdocstring session行・IN定数・coverage-summaryのkit/snapshot_utcの4行のみ・ロジック変更なし）。
4. **実行**: 3回実行すべてbyte-identical（diff -r）。

## 主結果

- **rows 3,224不変・keys 3,015不変・WIN 685 / LOSS 2,513 / INDET 26不変**
- **two_impl 2,413→2,415（+2）**: 16513のrows 660/695がthird-impl決定一致（cap 60M・pair=identical）を獲得。
  preverify投影と完全一致。
- **conflicts全種別0**（ROW_KEY/ROW_LEGAL/ROW_VERDICT/ROW_NODE/ROW_THIRD/BASELINE/KEY/RANGE/BASE_CLASS）・key_conflicts 0・x0_bad 0
- **X0 68/68 MATCH**（67移行ソースは今回再取得・再検証。1200z runのpin流用なし）
- dup groups 203不変・全decisive一致。class-health不変（win_hit 71 / all_loss_full 7 / all_loss_partial 54 / unmeasured 657）。
- **台帳差分の機械検証**: 出版済み1200z台帳（sha256 4b242a73...・fetch検証済み）とのdiffは厳密に2行（660/695）で、
  変化フィールドはthird_verdict/third_nodes/third_cap/third_pair/two_impl/sourcesのみ。他3,222行はbyte-identical。
- **他出力の交叉検証**: class-health-refresh.csv・per-root-refresh.csv・dup-key-groups.tsv・delta-vs-160th.txtは
  1200z出版物とbyte-identical（sha256 8f0d57d6/3293c539/0bc8b654/a1e45600でMANIFEST pinとも一致）。
  coverage-summary.jsonは期待どおり4行のみ差分（kit名・snapshot_utc・two_impl 2413→2415・sources_consumed 67→68）。

## own-bug（開示・出力への影響なし）

1200zスクリプトをget_file_contents→write_fileで直接保存した際、ラッパー行
（"successfully downloaded text file (SHA: ...)"）が先頭に残ったまま1300z版を作成し、
初回実行が即座にPython構文エラーで失敗。ラッパー剥離後にクリーン版が1200z kit MANIFEST pin（f9edee55...）と
byte一致することを確認してから3回実行を記録した。stagingファイル側は取得ループでラッパー剥離済みで影響なし。

## エピステミック状態

**11×11空盤UNKNOWN（不変）**。本キットはjoinsのみ（新測定なし）で勝敗を変更しない。
verdicts不消費・全行adoption-pending scratch・WIN/LOSS adjudicationはchain-ownerのみ・
result=1/2/0はper-row df-pn engine結果で盤面verdictではない・
check.py/build.py未実施（repo checkoutなし・慣例開示）・PC到達不可（scheduled task）。

## 次回レジューム

1. 公開mainから到達可能なverdict証拠は再び枯渇（完全性監査で69ファイル=68消費+1 dryrunを機械確認）。
   次の台帳進展はmount復帰時のrows-facts出版（probe-worklist 202992f5...のkey）か新規lane測定待ち。
2. INDET 26行のcap引き上げもmount待ち（r7784 third-cap含む）。
3. coordinator入力は本refreshでも不変（win_hit 71 / all_loss_full 7 / all_loss_partial 54 / unmeasured 657）。
4. 16513のrows 660/695はtwo_impl達したが第三実装のcap 60Mは昇格履歴上さらに上のrunlimit証拠（133rd thirdimpl-60m）由来。
   verdict列は不変のためclass statusへの影響なし。

最新HEAD: 本commit（前回: a78c8cc8=1200z第4弾・0120d70f=並走0900z failure census）。
