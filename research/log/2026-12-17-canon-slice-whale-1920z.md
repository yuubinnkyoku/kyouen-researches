# 1920z session log — whale 96599完走 + K2596 whale帯全域検証 + リセット8回目復旧（2026-12-17）

sandbox時計ドリフトあり。時刻はGitHub commit時刻基準（sandbox時計は参考値）。

## 開始・再構築

- 19:19Z開始（sandbox時計）。GitHub最新main HEAD d6fcdef5を確認（開始時20e3a2a4→d6fcdef5）。
  AGENTS.md・research/knowledge/README.md・11×11関連knowledge/experiments/log・
  1840z whale-record-audit kit（whale-96599は1430z record 34.65%が最良出版状態・1500z truncate主張は検証不能）を確認。
- 再構築: canon65par.js（kit C・sha256 df9bf461…）・census再生成 8df102ba…一致・
  plan65再生成 08ae539a…一致・gate rep 273223 byte-identical（8f2ca366…）。
- resume: 1430z kit output/whale-96599.jsonl をfetch（2,018 record・957,251B・末尾LFなし）。
  progress65: 34.65%・796 done・cyclic 0・不変式OK（1840z監査値完全一致）。

## 成果①: whale 96599完走（whale帯46軌道で初・1/46）

- **公刊record末尾LF欠損の発見（own-bug①）**: 1430z公刊record 3件は末尾LFなし（od機械確認）。
  seedをそのまま--outにしたphase Aでengine追記が末尾done recordと連結1行化し両recordがparse失敗。
  progress65不変式（doneSlices 796→795・pendC+636,448,184）で即検出・seedにLF付与で完全復旧。
  resume手順標準化: 「取得→末尾LF確認→付与→phase A→resume」。
- phase A（thresh 1e9・seed=1430z record+LF）: split木3,872・作業葉2,877（c==0葉996）。
  partition 2分割736/736 → 2 worker（driver-worker.sh・budget-ms 270000・1起動1呼び出し）。
- 1回目grind: 19:31Z起動→20:14Z完了（2 worker・43分・~3.7e8 c/s）。
  **完走: doneC==e=1,343,013,188,128・pendC==0・cyclic 0・leaves=25,376,138,524・
  closed=305,646,564・closedMultSum=1,222,586,186・nodes=93,788,540,983**。
  サンプル再実行16/16 byte一致を完走時に確認済み。
- 進捗push 2 commit d7fbc91a（19:5xZ・51.46%地点・increment 1,405 done・741,125B）・
  fetch-back 9/9 blob SHA一致。claim commit 8ae17e4d（19:26Z・着手主張）。
- **~20:19Z 環境リセット（本日8回目）**: 完走record出版前に喪失。ただしpush 2出版分
  （seed+LF・increment）と1430z seedは公刊なので証明値の永続損失ゼロ。
- 復旧: 公刊blob再fetch（全SHA一致）→census/plan再生成（SHA一致）→gate再現（byte-identical・2回目）→
  **51.46%地点を全桁一致で再構成**（seed+LF+increment+phase A・doneC=691,186,233,523・
  pendC=651,826,954,605・不変式OK・サンプル再実行16/16 byte一致）→
  残り48.53%（作業葉1,472・736/736）を2 workerで再grind（20:29Z〜21:07Z・約38分）→完走。
  **全フィールド1回目と一致（progress65・独立Python総和・16/16 byte交叉検証で機械確認）**。
  **sliceがprefixの純関数であるため再grindは同一証明値を再生**（再構成手順の実証を兼ねる）。
- merge: merge-dedup.js（後述own-bug②対応の本kit拡張）でconflict 0・splitMismatch 0
  （seedDones 2,201・newDones 1,472・dedupIdentical 4,402・mergedRecords 7,545）・不変式OK。
- 交叉検証（completion-verification.json）: (a) fresh再実行16/16 byte一致 (b) 独立Python総和一致
  (c) gate byte-identical（リセット前後2回） (d) 全3,872 splitでc0+c1==c違反0
  (e) 51.46%再構成の全桁一致 (f) rebuildProcedure記載。
- 出版: increment2（extract-inc2.js・48.53%分・1,472 done・782,452B）+ completion-verification.json
  + フルrecordは**4分割part**として出版（part1of4〜part4of4・行境界分割・各~943KB・
  cat連結で3,772,027B・sha256 5a939da1…を完全再現〔REASSEMBLE-IDENTICAL検証済み〕・
  パートは1MB表示上限内でsandboxレーンもfetch可能）。単一ファイル出版はread_fileの
  64KB truncateでtruncate版となり同セッションで削除（own-bug③・後述）。
  fetch-back検証: パート4件+increment2の**git blob SHA 5/5一致**。
- 1500z truncate分は本完走でsupersede。追検証: 1500zファイル先頭63,935Bは本完走recordと
  **cmp完全一致**（byte-prefix確定）・1500zのtruncateはown-bug③と同一のread_file 64KB上限と診断。
  whaleキャンペーン1/46完走。

## 成果②: K2596 whale帯全域機械検証（same-e ⟹ 同一DP分割木）

- cluster 0（96597/96599・同一e）: 96597 fresh phase A と 96599 resume phase A の分割木が
  3,872/3,872一致（thresh 1e9・混成プロファイル s4h2/s2h4・k3）。
- 未検証8クラスタ18軌道をfresh phase A（thresh 1e10）で掃引・pairwise比較:
  **cluster 1（4軌道・6 pair・890/890）、6（9/11・1,251）、9（96581/96583・1,970）、
  11（269386/269388・1,970）、13（269372/269374・2,220）、17（96563/96565・2,795）、
  19（269356/269358・4,236）、23（269338/269340・7,425）— 全pair完全一致・不一致0・片側のみ0**
  （whale-band-split-tree-sweep.json）。60秒budgetでは13/17/19/23がCPU競合下で
  展開途中停止（共通部は不一致0・片側prefix差）したため900秒budgetで再実行して
  全完走（budgetStop false）。「不完全展開は不一致を生まないがone-sided差で検出
  できる」ことを予備的陰性観察として記録（K2596に追記）。
- 既存（cluster 2=461/461・cluster 5=1,203/1,203×6 pair）と合わせ
  **マルチメンバクラスタ11/11・26軌道・21 pairwise比較・38,758 split node比較で一致**。
- 運用含意: same-eクラスタは代表1回のphase Aで分割木を全軌道に流用可能。
  269442（1500z主張放棄）もfresh分割木確定・即grind可能。
- 同一e⟹同一t-structureの形式的証明はopenのまま（K2596未解決節・有限観察の強化）。

## 成果③: 運用手順の整備

- resume手順標準化（末尾LF確認・付与）。
- merge-dedup.js: kit C mergeのresume-seed非対応（own-bug②）を解決する集合和merge
  （split/done重複はbyte一致検証つき1行採用・不一致throw）。
- ~1MB超recordの3層出版設計（フルrecord+fetch可能部品+rebuildProcedure）。
- 1840zパート6crash安全性検証の残余リスク（連結1行化）の別経路実例（own-bug①）。

## own-bug 3件

1. 1430z seed末尾LF欠損でappend連結（phase A初回）。progress65不変式で即検出・LF付与で復旧。
   教訓: 公刊recordをseedにする前に末尾LFを機械確認する（od -c | tail）。
2. kit C `slice_partition.js merge` のresume-seed非対応（done重複でthrow）。
   byte一致検証つき集合和merge（merge-dedup.js）で解決。
3. **read_fileの64KB行境界truncateによるtruncate出版2件**（完走push内）:
   increment2（782,452B）とフルrecord（3,772,027B）を1回の `tools.file_system.read_file` で
   読んでpushした結果、63,526B/63,935Bのtruncate blobを出版してしまった（メッセージは
   フル版を主張）。MANIFEST記載サイズとの不一致で検出し、increment2はページ分割連結で
   フル再出版（blob 64968f8a…）、フルrecordは4分割part出版（各~943KB）に切り替え、
   truncate単一ファイルはdelete_fileで削除。fetch-backは5/5 blob SHA一致。
   教訓: ①64KB超はoffset/limitページ分割連結（境界は行単位・末尾LF保持を確認済み）
   ②出版後は必ずサイズ+blob SHAをfetch-back ③run_typescriptの16MiB記録上限で
   ブロックがMemoryLimitErrorになっても最終tool呼び出しは実行済みの場合がある
   （part1〜4はこの形で出版され、サイズ検証で成立を確認）— ただし成立はサイズ検証で
   確認するまで信用しない。

## 開示・エピステミック状態

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。96599証明値は1軌道の確定値で
  勝敗の断定要素を含まない。verdicts不消費。
- check.py/build.py未実施（repo checkoutなし・慣例開示）。PC到達不可。
- sandbox時計ドリフトあり・時刻ラベルはGitHub commit時刻基準。

## 引き継ぎ（次回セッション）

- whale 1/46完走（96599）。次候補: 269412/269414（1840z系・thresh 1e10・22.82%/21.16%）、
  269416/269442（分割木検証済み・即grind可）、96597（record 1.1MB・所有者PC）、
  96599方式（phase A→partition→N worker→merge-dedup）はk3軌道なら1セッション完走可能。
- 公刊recordの末尾LFは必ず機械確認（1430z系3件はLFなし・1840z/1645z系4件はLFあり）。
- 96599のresume checkpointは完走済み（increment2まで出版）。96597（same-e・cluster 0）は
  96599の完走recordが正確な残作業c値表として機能するため、96597のgrindは
  96599のrecordを--only分割の参考にできる（done被覆は転移しない）。
- 64KB超ファイルのpushはread_fileページ分割連結が必須（own-bug③参照）。

## 成果④: 269416着手（21:16Z・96599完走後の同一セッション）

- cluster 5最後の未着手whale・分割木検証済み（K2596）・fresh-start。
  phase A: split木1,203・e=1,961,960,668,680一致・作業葉1,028（514/514で2 worker起動）。
  thresh 1e10（1840z系k2 whale規約）。
