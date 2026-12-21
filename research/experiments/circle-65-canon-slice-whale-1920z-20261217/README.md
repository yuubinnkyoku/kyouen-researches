# circle-65-canon-slice-whale-1920z-20261217 — whale攻略第七レーン（96599完走・whale帯46軌道で初）+ K2596 whale帯全域機械検証

1920z長期レーンセッション。19:24Z時点の最新main（HEAD d6fcdef5）で主張状況を確認し、
**whale rep 96599（k=3・size=2・h=4・e=1,343,013,188,128・cluster 0）のresumeを本セッションが取得**した。
1840z監査（whale-record-audit kit）で「96599の最良出版状態は1430z record 34.65%・次のresume最良候補」
と特定された軌道で、1500zの完走主張はrepo上検証不能（truncate prefixのみ）のため本レーンが
1430z公刊recordからresumeして完走させた。whale帯46軌道の完走は開始時点で0/46。
他レーン（1800z=band3+tier4x・1840z=269412/269414セッション締め済み・1645z=19/269410）と重ならない。

## 着手時点の再構築（1430z〜1840zと同一手順・すべて公刊blobから・検証済み・リセット後2回実施）

- エンジン: canon65par.js（1840z kit C・sha256 df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc・
  公刊canon65.js+--only 2hunk・--onlyなしの挙動は公刊エンジンと同一〔kit Cでper-record byte一致検証済み〕）。
- census65on65再生成: 565,278行・sha256 8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44
  （K2564公刊値一致・2分割並列）。
- canon-plan65再生成: 71,571軌道・sha256 08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3
  ・sumRepE 2,109,423,046,364,023（K2565公刊値完全一致）。
- 検証ゲート: **rep 273223** canon-slice65 --thresh 1e8 完走が公刊gate recordとbyte-identical
  （sha256 8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b・
  リセット前後で2回再現〔第8・第9レーン〕）。
- resume: 1430z kit output/whale-96599.jsonl（957,251B・2,018 record・末尾LFなし→LF付与）。
  progress65: doneCfrac 34.65%・796 done・doneC=465,478,892,757・pendC=877,534,295,371・
  **cyclic 0**・不変式OK（1840z監査値完全一致）。

## 公刊record末尾LF監査（運用上の重要発見）

1430z kitの公刊record blob 3件（whale-96599.jsonl・whale-269443.jsonl・whale-96603.jsonl）は
**末尾LFなし**（odで機械確認・blobサイズ=内容長なのでfetch欠落でなく出版時のLF喪失）。
1840z/1645z出版の4件（269412・269414・269410・19）は末尾LFあり。
**末尾LFなしのrecordをそのまま --out seed にすると engine の追記が末尾recordと連結して1行化し、
末尾done recordと追記recordの両方がparse失敗で失われる**（本セッションが実被害で確認・own-bug①）。
resume手順の標準化: 「公刊record取得 → 末尾LF確認 → なければ付与 → phase A → resume」。

## 実行構成

- 1430z recordはthresh 1e9作成のため **--thresh 1000000000** でresume。
- 1840z kit Cのproduction recipeをresume-seedに拡張:
  phase A（seed=1430z record+LF・3秒・split木3,872・作業葉2,877〔c==0葉996〕）→
  `slice_partition.js partition` 2分割 → 2 worker（`scripts/driver-worker.sh`・--only・
  budget-ms 270000・1呼び出し1起動）→ `scripts/merge-dedup.js`（本kit拡張・後述）でmerge。
- **merge-dedup.js（本kit拡張）**: kit Cの `slice_partition.js merge` は新規開始（seedにdoneなし）を
  仮定しdone重複でthrowする。resume-seed並列ではworker recordがseedのdoneを必ず含むため
  重複が必然的に発生する。merge-dedup.js は (a) split重複はbyte一致を検証して1行採用・
  不一致はthrow (b) done重複はbyte一致を検証して1行採用・不一致（実二重計算の疑い）はthrow、
  する集合和merge。会計はprogress65（doneC+pendC==e・pendC==0で完走）で検証。

## 完走: whale 96599 COMPLETE — whale帯46軌道で初の完走

- **doneC == e（1,343,013,188,128・100%）・pendC == 0・不変式OK**。
  証明値（完了時のみ証明値として扱う）: **leaves=25,376,138,524・closed=305,646,564・
  closedMultSum=1,222,586,186・cyclic=0・nodes=93,788,540,983**（done record 3,673件の総和・
  progress65と独立Python総和が完全一致）。
- 1回目のgrind（19:31Z起動→20:14Z完了・sandbox時計・2 worker・43分・合計~3.7e8 c/s・k3h4は
  k2h1の約4.6倍）で完走済みだったが、**完走直後の~20:19Zに環境リセット（本日8回目）が発生し
  完走recordが出版前に喪失**。進捗push 2出版分（51.46%地点・increment 1,405 done）は無事で
  証明値の永続損失はゼロ。公刊部品（1430z seed+LF・increment）+phase A（決定的）から
  **51.46%地点を全桁一致で再構成**（progress65: doneC=691,186,233,523・pendC=651,826,954,605・
  不変式OK）し、残り48.53%を2 workerで再grind（20:29Z〜・bounded re-work ~30分）して完走。
  **再grindはsliceがprefixの純関数であるため同一証明値を再生する**（実際、最終集計は
  1回目と全フィールド一致）。
- merge: merge-dedup.js で conflict 0・splitMismatch 0（seedDones 2,201・newDones 1,472・
  dedupIdentical 4,402〔すべてbyte一致〕・mergedRecords 7,545）。
- 交叉検証（`output/completion-verification.json`）:
  (a) 完走recordから無作為16 slice（新規12+1430z seed由来4）をfresh再実行し
  `slice_partition.js verify` で per-record byte比較 — **16/16 byte-identical・不一致0**。
  (b) 独立Python総和がprogress65集計と全フィールド一致。
  (c) 着手前ゲート rep 273223 が公刊recordとbyte-identical（リセット前後2回）。
  (d) 全3,872 splitで c0+c1==c のengine内assert違反0。
  (e) 51.46%再構成がpush 2出版snapshotと全桁一致（fetch可能部品からの再構成手順の実証）。
- 出版: フルrecordは**4分割part**（`output/whale-96599-complete.part1of4.jsonl`〜`part4of4.jsonl`・
  行境界分割・各~943KB〔1MB表示上限内でsandboxレーンもfetch可能〕・
  `cat part1of4 part2of4 part3of4 part4of4 > whale-96599-complete.jsonl` で
  3,772,027B・sha256 5a939da17f49211a0f302eb0d62d4f11a8ecbe080ccba771caa799d43b815293 の
  完全recordを再現〔REASSEMBLE-IDENTICAL検証済み〕）。パートのgit blob SHAは
  `output/MANIFEST-sha256.md`（fetch-back 5/5一致）。加えて
  `output/whale-96599-increment2.jsonl`（48.53%分のincrement・1,472 done・782,452B・
  git blob 64968f8a…）と `output/completion-verification.json`（検証battery）を出版。
  再構成はfetch可能部品（1430z seed 957,251B〔+LF〕+ increment 741,125B + increment2 782,452B）から
  done集合を復元し、phase A（数秒・決定的）でsplit木を再生成すればprogress65の証明値再現で
  検証できる（completion-verification.jsonのrebuildProcedure）。
  **単一ファイルでのフルrecord出版は試みたがread_fileの64KB truncateでtruncate版となり
  同セッション内で削除した（own-bug③・log参照）**。
- 1500z kitのtruncate分（whale-96599.jsonl 63,935B prefix）は本完走で完全supersede。
  追検証: 1500zファイルの先頭63,935Bは本完走recordと**cmp完全一致**（byte-prefix確定）。
  1500zのtruncateは本セッションown-bug③と同一のread_file ~64KB行境界上限と診断
  （63,935Bという同じサイズで切れている）。
- **whaleキャンペーン: 1/46完走**（開始時点0/46・1840z監査whale-campaign-status.tsvの
  96599行は本完走で更新対象）。

## 構造成果: K2596のwhale帯全域機械検証（same-e ⟹ 同一DP分割木・マルチメンバ11/11クラスタ）

- **cluster 0（96597/96599・同一e=1,343,013,188,128・混成プロファイル s4h2/s2h4・k3）**:
  96597 fresh-start phase A（0 done）と96599 resume-seed phase A（34.65%）の分割木が
  **3,872/3,872 split で c0/c1 すべて一致**（thresh 1e9・
  `output/xcheck-96597-96599-split-tree.json`・`output/phaseA-cluster0-summary.json`）。
- 完走後、未検証だった8マルチメンバクラスタ18軌道（cluster 1,6,9,11,13,17,19,23）を
  fresh-start phase A（thresh 1e10・kit C追記2と同一手順）で展開しpairwise比較
  （`scripts/sweep-phaseA.sh`・`scripts/sweep-compare.py`・`output/whale-band-split-tree-sweep.json`）。
  **全8クラスタ・全13 pairが完全一致**:

| cluster | members | pair | splits一致 |
|---|---|---|---|
| 1 | 269442/269443/269445/269450 | 6 pair すべて | 890/890 ×6 |
| 6 | 9/11 | 1 pair | 1,251/1,251 |
| 9 | 96581/96583 | 1 pair | 1,970/1,970 |
| 11 | 269386/269388 | 1 pair | 1,970/1,970 |
| 13 | 269372/269374 | 1 pair | 2,220/2,220 |
| 17 | 96563/96565 | 1 pair | 2,795/2,795 |
| 19 | 269356/269358 | 1 pair | 4,236/4,236 |
| 23 | 269338/269340 | 1 pair | 7,425/7,425 |

- 既存証拠（cluster 2=461/461〔1840z kit B〕・cluster 5=1,203/1,203×6 pair〔1840z kit C〕）と
  合わせて**whale帯のsame-eクラスタは11/11すべてで同一性を機械検証**
  （26軌道・全19 pair・合計~35,000 split node比較・不一致0）。
  単独クラスタ（20個）は比較相手がいないためe不変性（canon-plan65構築時assert）のみが担保。
- 運用含意: same-eクラスタの分割木は代表1回のphase Aで全軌道に流用可能（K2565の軌道圧縮と
  直交する削減）。269442（1500z主張放棄）もfresh-startで分割木確定・即grind可能。
- 同一e⟹同一t-structureの形式的証明はopenのまま（K2566...ではなくK2596の未解決節・有限観察の強化）。

## 環境リセットと復旧の記録（実験的事実）

- **~20:19Zに環境リセット（本日8回目）**: 1回目grind完走（20:14Z）から5分以内・
  完走record出版前に発生。喪失: 完走record・increment2・sweep出力・README/log草稿。
  永続損失ゼロ（push 2出版分+1430z seedで51.46%まで再構成可能だったため）。
- 復旧: 公刊blobから再fetch（全SHA一致）→census/plan再生成（SHA一致）→gate byte-identical→
  seed+LF+increment+phase Aで**51.46%地点を全桁一致で再構成**→残り48.53%を再grindして完走。
  この復旧経路自体が「fetch可能部品+phase A」再構成手順の実証になっている。
- 教訓（1645z〜1840zの「完成次第ただちにpush」教訓の再確認）:
  完走はworker完了直後に優先でpushする（検証・整文はその後でよい）。

## own-bug 3件（開示）

1. **公刊record末尾LF欠損でのappend連結**（phase A初回）:
   1430z seed（末尾LFなし）をそのまま --out に指定したところ、engineの追記が末尾done record
   （c=636,448,184）と連結して1行化し両recordがparse失敗。progress65の不変式
   （doneSlices 796→795・pendC +636,448,184＝失われたdoneのc）で即検出。
   seedにLF付与してphase Aやり直しで完全復旧（appendは冪等・損失なし）。
   1840zパート6crash安全性検証の残余リスク（連結1行化）の別経路実例。
2. **kit C mergeのresume-seed非対応**（判明時点で修正）:
   `slice_partition.js merge` はseedにdoneがない新規開始を仮定しており、resume-seed並列では
   worker recordがseedのdoneを含むため必然的にduplicate throwする。byte一致検証つき
   集合和merge（`scripts/merge-dedup.js`）として拡張し、conflict 0・不変式OKで使用。
3. **read_fileの64KB行境界truncateによるtruncate出版**（完走push内・2件）:
   run_typescriptの `tools.file_system.read_file` は1呼び出しあたり~64KBで行境界truncateする。
   increment2（782,452B）とフルrecord（3,772,027B）を1回のreadで読んでpushした結果、
   63,526B/63,935Bのtruncate blobが出版された（コミットメッセージはフルrecordを主張）。
   **MANIFEST記載サイズとの不一致で即検出**し、同セッションでincrement2はフル再出版
   （git blob 64968f8a… fetch-back一致）、フルrecordは4分割part出版に切り替え、
   truncate単一ファイルは削除した。教訓: 64KB超の内容はoffset/limitでページ分割連結し、
   出版後に必ずサイズとblob SHAをfetch-backで検証する（パート4件+increment2の5/5一致済み）。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。96599の証明値は
  m=65-on-65 grindの1軌道ぶんの確定値であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない（本キットの96599は完走済みのため証明値扱い）。
  resume記録（whale-*.jsonl）は生のままでpushする（1530z規約）。

## 追加軌道着手: 269416（cluster 5・k2h1・e=1,961,960,668,680・fresh-start）

- 96599完走・検証・出版後の同一セッション後半で着手。K2596の含意どおり
  **fresh-start phase A（thresh 1e10・空record）で分割木1,203/1,203を即時生成**
  （cluster 5の検証済み分割木と同数・e一致・`output/progress-269416.json`）。
- 実行構成: phase A → partition 2分割（1,028作業葉・514/514）→ 2 worker
  （`scripts/driver-269416.sh`・budget-ms 270000・1起動1呼び出し）。
- 本キットのresume checkpoint出版規約どおり、経過に応じてrecord（<1MBなら全体・
  超えるならdone increment）をpushする。threshは1840z系k2 whaleと同じ **1e10**。
- 11×11空盤UNKNOWN不変・verdicts不消費。
