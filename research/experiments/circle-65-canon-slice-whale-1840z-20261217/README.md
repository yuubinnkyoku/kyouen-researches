# circle-65-canon-slice-whale-1840z-20261217 — whale攻略第六レーン（269412+269414のresume継続）・進捗push

1840z長期レーンセッション。18:39Z時点の最新main（HEAD 3d4387b3）で主張状況を確認し、
**1720zセッション終了時に出版されたresume証書（whale 269412・269414・ともにk2・size8・h1・
e=1,961,960,668,680）を本セッションが引き継いでgrind継続する**。
並走中の1800z（band3+tier4x）・1645z（rep 19・269410）のいずれのレーンとも重ならない。
269412/269414はcluster 5（同一e・4軌道）で、1645zがgrind中の269410と同一クラスタ。

## 着手時点の再構築（1720z kit README「次回セッションへのresume手順」どおり・検証済み）

- エンジン: `grind65_precompute.js`（0635z kit・git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca`
  一致・72,487B）1-1421行 + `canon_section.js`（0830z kit・sha256 `44dbb5fa…`一致・42,378B）
  → `canon65.js` sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
  （公刊値完全一致・113,635B）。
- census65on65再生成: 565,278行・sha256
  `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`（K2564公刊値一致・
  2分割並列実行 0-282639 / 282639-565278）。
- canon-plan65再生成: 71,571軌道・sha256
  `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`（K2565公刊値一致）。
- 検証ゲート: **rep 273223（k2h1・e=1,221,596,464）** `canon-slice65 --thresh 1e8` 完走
  （121 done slices・leaves=129,174,020・closed=1,492,808・closedMultSum=1,492,808・cyclic=0・
  nodes=434,850,343）は1215z公刊recordと全フィールド完全一致。
  **再生成recordのsha256 `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b`
  が1720z公刊recordとbyte-identical（第7レーン再現・同一blobなので再出版せず）**。
- resume取得: 1720z kit `output/whale-269412.jsonl`（168,563B）・`whale-269414.jsonl`（161,575B）
  を取得（GitHub公刊サイズと一致・`progress65.js`で不変式OK・13.92%/12.07%を確認）。

## 実行構成

- 2コア環境で2プロセス並列（各whaleに1プロセス）。`grind_driver.sh`（1720z kit verbatim）が
  `canon-slice65 --thresh 1e10 --budget-ms 270000` をcomplete=trueまで自動resume。
  18:46Zに両driver起動（`setsid nohup`・1呼び出し1起動・1600z/1720z教訓どおり）。
- 進捗pushごとに `progress65.js` で不変式（doneC+pendC==e）を検査しrecordを出版する。
- 未完了軌道の生スライスrecordはkit外（1430z/1530z/1645z/1720z規約に同じ）。

## 進捗（このセクションはprogress pushごとに更新）

- 第1回push（claim・19:05Z）: **269412 doneCfrac 16.44%**（54 done slices・leaves=18,370,493,617・
  closed=277,732,968・closedMultSum=277,732,968・**cyclic 0**・不変式OK）・
  **269414 doneCfrac 14.70%**（49 done slices・leaves=17,668,281,600・closed=265,752,901・
  closedMultSum=265,752,901・**cyclic 0**・不変式OK）。
  resume起点からそれぞれ+2.52pp/+2.63pp（18:46Z起動から約19分・2プロセス）。
  実測レート: 269412約1.03e8 c/s・269414約8.9e7 c/s（1720z実績と整合・1プロセスずつ）。
  snapshot: whale-269412.jsonl 178,215B sha256 `9c6a3c0e45fbb306b36d18aaa24635410d3a76f6dc514cdb9ebec628d463b87b`・
  whale-269414.jsonl 174,365B sha256 `b7e9f9bf510daf5e5879fcef4f34ad27ca0e0843fd2a2da151934a8adf59f082`。
- 第2回push（19:20Z）: **269412 doneCfrac 18.48%**（63 done slices・leaves=20,827,217,998・
  closed=311,087,193・closedMultSum=311,087,193・**cyclic 0**・不変式OK）・
  **269414 doneCfrac 16.62%**（55 done slices・leaves=19,962,221,313・closed=296,944,321・
  closedMultSum=296,944,321・**cyclic 0**・不変式OK）。
  snapshot: whale-269412.jsonl 187,847B sha256 `08f83e4316bae093a881cb40c6a6b9952a7b045def73f87f9faf8c80875ea356`・
  whale-269414.jsonl 179,799B sha256 `7734fde355e56e2557bf79f72526979adfa621ac4d30c8eafe03424ba6576fab`。
  resume起点から+4.56pp/+4.55pp（34分・2プロセス・実測約1.06e8/9.0e7 c/s）。
  **時刻訂正: このラベルの19:20Zはsandbox壁時計で約16分進んでいた。GitHub commit時刻は
  19:04:05Z（commit 562f0e39）。以後のpushラベルはGitHub commit時刻基準。**
- 第3回push（sandbox時計リセット後・GitHub commit時刻はcommit参照）: **269412 doneCfrac 19.42%**（68 done slices・
  leaves=22,150,681,758・closed=330,047,355・closedMultSum=330,047,355・**cyclic 0**・不変式OK）・
  **269414 doneCfrac 17.97%**（61 done slices・leaves=21,589,914,163・closed=318,628,099・
  closedMultSum=318,628,099・**cyclic 0**・不変式OK）。
  snapshot: whale-269412.jsonl 194,704B sha256 `648c6cdeab9494875b239315dec8c908007317cd1319d45bdc316b8337fe74b9`・
  whale-269414.jsonl 184,719B sha256 `665236d0dffde3806d4881ed02195820b67a78d276095ea2800dd9b3006334d8`。
  resume起点から+5.50pp/+5.90pp。なお本snapshotの直前に両recordへphase A（純split展開・
  thresh 1e10）を適用し、**cluster 5 DP分割木同一性（269412 vs 269414・1203/1203 slice・
  c0/c1 byte一致・不一致0）を機械確定**した（詳細はkit C addendum・
  `circle-65-slice-parallel-1840z-20261217/output/phaseA-whale-summary.json`）。
- 第4回push（セッション締め・sandbox時計リセット後）: **269412 doneCfrac 22.82%**
  （81 done slices・leaves=27,098,667,291・closed=396,489,355・closedMultSum=396,489,355・
  **cyclic 0**・不変式OK）・**269414 doneCfrac 21.16%**（73 done slices・
  leaves=26,230,549,408・closed=381,856,880・closedMultSum=381,856,880・**cyclic 0**・不変式OK）。
  snapshot: whale-269412.jsonl 205,632B sha256 `8a1860ebd012290fc68417ff857ac46fb59b349d42c21f7a8adf98d6fc89bfd7`・
  whale-269414.jsonl 198,579B sha256 `ebe0ec2569d48360b26d688ad141134faf443e0ce738a8caabefd4a60a950c42`。
  resume起点から+8.90pp/+9.09pp。
- **ETA（測定ベース・参考値）**: 無競合時の実測レートは約1.0e8 c/s（269412）・
  約9e7 c/s（269414）。残り77.17%/78.83%に対し単純積算で**各4.5〜5.5時間の
  grind**（毎時レーンのresumeで数セッション分割）。検証作業（phase A等）との
  CPU競合下では5-6割に低下するため、実測値は変動する。並列化（kit C recipe）で
  N coreならETA/N。

## 次回セッションへのresume手順

1. 公刊blobからエンジン・census・plan65を再構築（本README「着手時点の再構築」の手順・
   sha256はすべて上記記載値で検証する）。
2. 本kitの `output/whale-269412.jsonl`・`output/whale-269414.jsonl` をwork dirに置いて
   `sh scripts/grind_driver.sh 269412 10000000000 270000` を実行（269414も同様・1呼び出し1起動）。
   `node progress65.js whale-269412.jsonl 1961960668680` で不変式を検査してからgrind再開。
3. 269416（cluster 5の未主張残り1軌道・同一e）が次の未主張whale候補。
   269410（1645z）完走recordはcluster 5のc値表として269416の見積りに直結する
   （1720zのsame-e分割木一致観察）。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは
  証明基盤の grind 進捗記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。
- resume記録（whale-*.jsonl）は生のままでpushする（1530z規約・compact化は
  progress65.jsのsplitMap会計と非互換のため不採用）。

## アドエンダム: 部分書き込み（crash）に対するresume安全性の機械検証

環境リセットでプロセスがrecord追記途中に死んでも、resume経路が壊れないことを
コード精査+実機確認で確定した（本日7回の環境リセット発生を受けた運転上の重要性）。

- engine（canon65.js canon-slice65）のrecord読み込みは `try { JSON.parse } catch { continue }`
  で、途中で切れた最終行を安全にskipし該当sliceを再計算する（dpCountは決定的）。
- progress65.jsも同じtry/catch skipで、部分行があっても誤ったVIOLATIONを出さない
  （欠落sliceはpending側に計上され doneC+pendC==e は常にOK）。
- 実機検証: 実recordの100KB prefix + 途中切断done行に対し
  (a) progress65: 不変式OK・crashなし (b) engine resume（budget 3s）: 正常再開・
  2 slices完了・crashなし。
- 損失はbounded re-work（飛行中の1 sliceまで）。理論上の残余リスクは
  「部分行+次の追記が連結して1行になり両recordが失われる」場合のみで、
  これも同様にbounded（会計の誤りは生じない・parse失敗行は集計から除外される）。
- したがって毎時セッションのresume手順は、record末尾の完全性を事前検査せずに
  そのまま `grind_driver.sh` で再開してよい（progress65の不変式検査は推奨どおり実施）。
