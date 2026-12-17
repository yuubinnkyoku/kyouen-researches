# 2026-12-17 1720z 長期レーン: whale攻略第五レーン取得（rep 269412 + 269414）

## セッション概要

- 開始: 17:20Z頃。最新main（着手時点HEAD 5b5f0068→claim直前7524eef1）でレーン構成を確認:
  1430z（96597・96603・269443 park）・1500z（96599・269442）・1530z（269466・269468）・
  1645z（19・269410）・1445z（tier-4x 4e10-1e11）・1545z（tier5 1e11-1e12・3/95完走）・
  1600z（band4lo 1e10-4e10・39/208完了後resume再開）・1230z（t3hi 5e9-1e10）。
  whale帯（e>1e12・46軌道・sumE 2.065e15=残作業の約98%）のうち未主張の
  **rep 269412・rep 269414（ともに k=2・size=8・h=1・e=1,961,960,668,680）** を本セッションが取得した
  （kit `circle-65-canon-slice-whale-1720z-20261217`）。
- 269410/269412/269414/269416は同一e・同一プロファイルの4軌道（eの構造決定性・K2564）。
  1645zが269410をgrind中（17:10Z時点4.72%・cyclic 0）。本セッションは次の2体を担当する。
- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。verdicts 不消費。

## 再構築（すべて公刊blobから・他レーンと同一手順）

- grind65_precompute.js: git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca` 一致（72,487B）。
- canon_section.js: sha256 `44dbb5fa…` 一致（42,378B）。canon65.js sha256
  `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c` 一致（113,635B）。
- census65on65-full.jsonl: 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  一致（2分割並列: 0-282639 / 282639-565278・約5分）。
- plan65.jsonl: 71,571軌道・sha256 `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`・
  sumRepE 2,109,423,046,364,023一致。whale帯46軌道・sumE 2,065,395,675,857,104一致。

## 検証ゲート（PASS）

- rep 273223（k2 h1・e=1.22e9）: `canon-slice65 --thresh 1e8` 完走・121 done slices・432 splits・
  全slice complete=true。公刊record（1215z spot65t3.json）と leaves=129,174,020・closed=1,492,808・
  closedMultSum=1,492,808・cyclic=0 全フィールド完全一致。再実行byte-identical（決定性）。
  nodes差744（slice-mode会計・1445z記載どおり・証明値への影響なし）。
- rep 269412・269414はゲートrepと同一プロファイル（k2 h1）。1645z実測レート（k2h1約9.2e7 c/s）から
  完走見積りは各約5.9時間（1プロセスずつ）→ 複数セッション継続型。

## 実行と進捗

- 2プロセス並列（各whaleに1プロセス・2コア環境）。grind_driver.sh（budget-ms 270000・
  thresh 1e10）がcomplete=trueまで自動resume。
- 第1回push（claim）時点: 両rep初回窓進行中。
- 以降の進捗pushでrecord（whale-*.jsonl）とprogress-*.jsonを出版する。

## 開示

- 完了軌道のみ証明値として集計。途中結果から勝敗は断定しない。
- 11×11 空盤 UNKNOWN・verdicts 不消費・check.py/build.py 未実施（repo checkoutなし・慣例開示）。

## 第2回push（17:39Z）: 進捗と構造交叉検証

- 269412 doneCfrac 1.57%（6 done slices・closed=30,862,308・cyclic 0・不変式OK）。
- 269414 doneCfrac 0.23%（1 done slice・closed=4,847,461・cyclic 0・不変式OK）。
- 構造交叉検証: 1645z公刊の269410 record（同一e・同一プロファイルquartet隣接軌道）と
  本セッションの269412 recordのDP分割木比較で**共通431 split全节点でc0/c1完全一致・不一致0**。
  共通6 done sliceのleavesは0/6で不一致（正準DFS葉は軌道固有）。
  K2564のe構造決定性の分割木全体への拡張観察として記録
  （kit output/xcheck-269410-269412-split-tree.json）。
- own-bug（運用・開示）: 1回のbash呼び出しで2つのバックグラウンドdriverを起動すると
  2つ目が生存しない（census分割実行・driver起動の両方で再確認・1645zの
  「バックグラウンド起動は1コマンドずつ」教訓の再実証）。1コマンド1呼び出しで解決。

## 第3回push（17:4xZ）: 出版record truncate問題の発見と修正

- **own-bug（出版・重要）**: `file_system.read_file` は約64KB超のファイルで行境界truncateされる
  （was_truncated/next_offsetで継続読みが必要）。第1回claim pushのgate-273223.jsonl
  （183,523B→63,788 chars）と進捗push 1のwhale-269412/269414.jsonl（~128KB→~64KB）が
  短縮版として出版されていた。truncateは行境界（JSONLとして有効なprefix）のため
  resume安全性は保たれるが、recordの後半が失われMANIFEST sha256とも不一致になる。
  本pushでページ分割読み（offset/limit）による完全内容で再出版し、MANIFESTを更新した。
- **観察（他レーンへの注意喚起）**: 1500z kitのwhale-96597.jsonl・whale-96599.jsonl
  （63,935B）・slice-val-*.jsonl（63,921/63,855B）は同一のtruncate署名（~63.9KB揃い）。
  1500zの出版recordもread_file truncateによる短縮prefixの可能性が高い
  （96599は完走主張だが63,935Bでは全done sliceを含み得ない）。行境界truncateのため
  証明値・resumeには影響しないが、1500zレーンのrecord再出版を推奨する。
  1430z kitの1MB級ファイル（whale-96597.jsonl 1,096,424B等）は完全出版されており、
  push_files自体は~1MBまで受け付けることを示す（read側の制限のみ）。

## 第4回push（17:44Z）: 進捗3.40%/2.54%・クラスタ構造の出版

- 269412 doneCfrac 3.40%（11 done slices・closed=73,220,171・cyclic 0・不変式OK・約9.6e7 c/s）。
- 269414 doneCfrac 2.54%（9 done slices・closed=56,339,961・cyclic 0・不変式OK・約7.5e7 c/s）。
- whale帯46軌道のsame-eクラスタ分解（31クラスタ）を output/whale-clusters.tsv として出版。
  cluster 5（269410/12/14/16）で3軌道のDP分割木一致（431/431）を確認済み。
  READMEに次回セッションへのresume手順と269416（cluster 5残り・未主張）を明記。

## 構造検証の拡張: cluster 1（混成プロファイル）でも分割木一致

- 1430z公刊の269443 record（s8h1・thresh1e9・1窓park・166,808B完全出版）と
  本セッションの269442構造probe（s4h2・thresh1e9・budget90秒・464 splits）を比較:
  **共通464 split全节点でc0/c1完全一致（不一致0）**。
- same-eクラスタのDP分割木一致は(size,h)プロファイル混成でも成立
  （cluster 5に続き2クラスタ目・計4軌道・3レーンのrecordで確認）。
- 269442のgrind主張は1500zが維持。本probeは構造解析のみで、probe recordは出版しない
  （1500zのthresh1e10 record体系との混雑を避ける）。

## 第5回push（18:05Z）: 進捗10.59%/8.27%

- 269412 doneCfrac 10.59%（34 done slices・leaves=11,953,312,418・closed=184,934,650・
  closedMultSum=184,934,650・cyclic 0・不変式OK・累計レート約1.02e8 c/s）。
- 269414 doneCfrac 8.27%（26 done slices・leaves=10,331,892,451・closed=159,893,229・
  closedMultSum=159,893,229・cyclic 0・不変式OK・累計レート約8.0e7 c/s）。
- 両レーンともcyclic 0維持。完了 slice はすべて正準列挙による証明値候補
  （軌道完走時に全スライス集計が証明値となる）。

## 第6回push（18:15Z・セッション終了時点）

- 269412 doneCfrac 13.92%（45 done slices・leaves=15,474,425,647・closed=236,484,843・
  closedMultSum=236,484,843・cyclic 0・不変式OK・累計約1.03e8 c/s）。
- 269414 doneCfrac 12.07%（38 done slices・leaves=14,784,835,124・closed=224,916,988・
  closedMultSum=224,916,988・cyclic 0・不変式OK・累計約8.9e7 c/s）。
- 両軌道とも未完・cyclic 0維持。次回セッションはkit READMEのresume手順で継続
  （公刊recordをwork dirに置いてdriver再起動・269416が次の未主張whale候補）。
- 進捗push 4は1645z pushとのfast-forward競合で1回失敗・即時再試行で解決（記録）。
- セッション総括: claim（269412+269414取得・再構築全SHA一致・ゲートPASS）→
  2プロセスgrind（cyclic 0維持）→ 構造交叉検証2件（cluster 5・cluster 1のDP分割木一致）→
  whaleクラスタ分解（46→31）の出版 → 出版record truncate問題の発見と修正
  （read_file 64KB行境界truncate・1500z kitへの注意喚起）。
