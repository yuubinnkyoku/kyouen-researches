# circle-65-canon-slice-whale-1920z-20261217 — whale攻略第七レーン（96599 resume・最良進捗軌道の完走目標）

1920z長期レーンセッション。19:24Z時点の最新main（HEAD d6fcdef5）で主張状況を確認し、
**whale rep 96599（k=3・size=2・h=4・e=1,343,013,188,128・cluster 0）のresumeを本セッションが取得する**。
1840z監査（whale-record-audit kit）で「96599の最良出版状態は1430z record 34.65%・次のresume最良候補」
と特定された軌道で、1500zの完走主張はrepo上検証不能（truncate prefixのみ）のため本レーンが
1430z公刊recordからresumeして完走を目指す。whale帯46軌道の完走は開始時点で0/46。
他レーン（1800z=band3+tier4x・1840z=269412/269414セッション締め済み・1645z=19/269410）と重ならない。

## 着手時点の再構築（1430z〜1840zと同一手順・すべて公刊blobから・検証済み）

- エンジン: canon65par.js（1840z kit C・sha256 df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc・
  公刊canon65.js+--only 2hunk・--onlyなしの挙動は公刊エンジンと同一〔kit Cでper-record byte一致検証済み〕）。
- census65on65再生成: 565,278行・sha256 8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44
  （K2564公刊値一致・2分割並列 0-282639 / 282639-565278）。
- canon-plan65再生成: 71,571軌道・sha256 08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3
  ・sumRepE 2,109,423,046,364,023（K2565公刊値完全一致）。
- 検証ゲート: **rep 273223（k2h1・e=1,221,596,464）** canon-slice65 --thresh 1e8 完走が
  公刊gate recordとbyte-identical（sha256 8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b・
  第8レーン再現）。
- resume取得: 1430z kit output/whale-96599.jsonl（957,251B・2,018 record）を取得し
  progress65.jsで検査: **doneCfrac 34.65%**（796 done・doneC=465,478,892,757・
  pendSlices 1,223・pendC=877,534,295,371・**cyclic 0**・leaves=4,112,815,666・
  closed=56,396,839・closedMultSum=225,587,300・不変式OK）。1840z監査値と完全一致。

## 公刊record末尾LF監査（運用上の重要発見・本セッションの成果のひとつ）

1430z kitの公刊record blob 3件（whale-96599.jsonl・whale-269443.jsonl・whale-96603.jsonl）は
**末尾LFなしで終わっている**（odで機械確認・blobサイズ=内容長なのでfetch欠落でなく出版時のLF喪失）。
1840z/1645z出版の4件（269412・269414・269410・19）は末尾LFあり。
**末尾LFなしのrecordをそのまま --out seed にすると engine の追記が末尾recordと連結して1行化し、
末尾done recordと追記recordの両方がparse失敗で失われる**（本セッションが実被害で確認・後述own-bug）。
resume手順として「公刊record取得 → 末尾LF確認 → なければ付与 → phase A → resume」を標準とする。

## 実行構成

- 1430z recordはthresh 1e9で作成されているため **--thresh 1000000000** でresume
  （1500zのthresh 1e10境界と非互換・1840z監査どおり）。
- 1840z kit Cのproduction recipeをresume-seedに拡張して適用:
  phase A（seed=1430z record+LF・3.0秒・split木3,872・作業葉2,877）→
  `slice_partition.js partition` 2分割（1,439/1,438）→ 2 worker（`driver-worker.sh`・
  `--only`・budget-ms 270000・1呼び出し1起動）→ `merge-dedup.js`（後述）でmerge。
- **merge-dedup.js（本kit拡張）**: kit Cの `slice_partition.js merge` は新規開始（seedにdoneなし）
  を仮定しdone重複でthrowする。resume-seed並列ではworker recordがseedのdoneをすべて含むため
  重複が必然的に発生する。merge-dedup.js は (a) split重複はbyte一致を検証して1行採用・
  不一致はthrow (b) done重複はbyte一致を検証して1行採用・不一致（実二重計算の疑い）はthrow、
  する集合和mergeで、会計はprogress65（doneC+pendC==e・pendC==0で完走）で検証する。
  今回のmerge実績: seedDones 796・newDones 1,405・dedupIdentical 1,592（すべてbyte一致）・
  newSplits 0・splitMismatch 0。
- 進捗pushは done-only increment（`output/whale-96599-increment.jsonl`・1430z seed以降の新規done・
  サイズ<1MBでfetch可能）を出版する。**フルrecord（~3MB）はget_file_contents表示上限(~1MB)を超え
  sandboxレーンはfetchできない**ため、resume手順は
  「1430z seed（+LF）→ phase A → incrementを追記 → resume」
  とする（phase Aは数秒・increment追記はdone集合の和で冪等）。

## 成果（進捗push時点で確定しているもの）

- **cluster 0 DP分割木同一性（96597 vs 96599・同一e=1,343,013,188,128・混成プロファイル s4h2/s2h4・k3）**:
  96597 fresh-start phase A（0 done・3,873 pendSlices・数秒）と 96599 resume-seed phase A
  （34.65%・3,873 pendSlices）の分割木が **3,872/3,872 split で c0/c1 すべて一致（不一致0・
  片側のみ0）**（`output/xcheck-96597-96599-split-tree.json`・`output/phaseA-cluster0-summary.json`）。
  K2596（same-e ⟹ 同一DP分割木）の第5クラスタ確定例。96597の全作業量は96599と同一
  （e同一・分割木共有）のため、96599完走recordは96597の正確な残作業c値表として機能する
  （96597の1430z record 1.1MBはfetch不能のため進捗状態は主張値35.98%のまま）。

## 進捗（このセクションはprogress pushごとに更新）

- 第1回push（claim・19:26Z）: grind起動直前。
- 第2回push（19:43Z）: **96599 doneCfrac 51.46%**（2,201 done slices〔796 seed+1,405新規〕・
  doneC=691,186,233,523・pendC=651,826,954,605〔48.53%〕・**cyclic 0**・
  leaves=9,071,715,287・closed=112,526,376・closedMultSum=450,105,448・nodes=32,737,081,712・
  不変式OK・merge-dedupで0矛盾）。実測レート: 2 worker合計約4.9e8 c/s（k3h4はk2h1の約4.6倍）。
  resume起点（34.65%）から+16.81pp（12分・2 worker）。完走見積り~20:01Z。
  snapshot: increment 1,405 done・741,125B・sha256 e2059a1a802da37191cca073a3c4283acefe037ceb48c516018089965a31398b。

## own-bug（開示）

1. **公刊record末尾LF欠損でのappend連結**（進捗push 1後・phase A初回）:
   1430z seed（末尾LFなし）をそのまま --out に指定してphase Aを実行したところ、
   engineの追記が末尾done record（c=636,448,184）と連結して1行化し両recordがparse失敗。
   progress65の不変式（doneSlices 796→795・pendC +636,448,184＝失われたdoneのc）で即検出。
   seedにLF付与してphase Aやり直しで完全復旧（appendは冪等・損失なし）。
   1840zパート6のcrash安全性検証で挙げられた残余リスク（連結1行化）の別経路実例。
   以後「seed取得→末尾LF確認→付与」を手順化（上記監査節）。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは証明基盤の
  grind進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。resume記録（whale-*.jsonl）は生のままでpushする（1530z規約）。
