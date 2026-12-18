# circle-65-canon-slice-whale-96597-2330z-20261217 — whale攻略第十二レーン（96597 resume・cluster 0）

2330z長期レーンセッション。claim時点の最新main HEAD e4202598（23:46:10Z）で主張状況を確認し、
**whale rep 96597（k=3・size=4・h=2・e=1,343,013,188,128・cluster 0・members [96597,96598,96601,96602]）のresume grindを本セッションが取得**した。

## claim（着手主張）

- 他レーンと重ならない: 269412（2130zレーン・23:23Z push 6時点69.41%・完走見積~00:23Z）・
  269414（2230zレーン・23:38Z reset復旧後にworker再開）・269416（1920zレーン・21:17Z claim・fresh）・
  96599・96603（完走済み）。96597は2140zレーンが「record取得不能のため見送り」、
  2230zレーンがseed取得問題を解決した（push 3版が35.98%起点で取得可能）が着手には至っておらず、
  本レーンがその解決を引き継いで取得する。
- seed: 1430z kit `output/whale-96597.jsonl` の **push 3版（commit bc93bd0b・995,174B・
  sha256 d0e65ae3…・827 done・doneCfrac 35.98%・pendC 859,787,276,635・cyclic 0・不変式OK）**。
  現main版（1,096,424B・40.27%）はGitHub contents APIの1MB上限超えで取得不能（2230zと同一結論）。
  2230zレーンの処方どおり「push 3版 + 末尾LF付与」をseedとする。
- thresh 1e9（cluster 0の1920zレーン（96599完走）・1430z seedと同一。2130z/2230zのcluster 5とは異なる）。

## 着手時点の再構築（全SHA一致・検証済み・2026-12-17 23:36-23:47Z）

- エンジン: `canon65par.js`（sha256 `df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc`
  一致・113,910B・1840z parallel kit公刊blob）。
- census65on65再生成: 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  （K2564公刊値一致・単一プロセス・188s）。
- canon-plan65再生成: 71,571軌道・sha256 `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`
  （K2565公刊値一致）。rep 96597行: k=3・size=4・h=2・e=1343013188128・
  extras [[1,-1,-1],[1,-1,1]]・members [96597,96598,96601,96602]。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）`canon-slice65 --thresh 1e8` 完走・
  出力sha256 `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b` が1720z公刊recordと
  **byte-identical（第12レーン再現）**。553 record（121 done・432 splits）。
- seed取得: push 3版をget_file_contentsのsha指定で完全取得（995,174B・sha256 `d0e65ae3…` 一致・
  2,078行）+末尾LF付与。`progress65` で 827 done・doneCfrac 35.98%・doneC=483,225,911,493・
  pendC=859,787,276,635・cyclic 0・不変式OK（2230z公刊値と全フィールド一致）。

## phase A・cluster 0分割木の独立再検証（本セッション成果）

- phase A（純split展開・thresh 1e9・--only 空ファイル・seedから）: 新規split 2,621件追加で
  **完全分割木3,872 split**（1920z phaseA-cluster0-summaryのcluster 0木と同数）。
  pending葉（c>0）2,846枚（c==0葉200枚はDFS対象外）・pendC 859,787,276,635・不変式OK。
- **分割木同一性のレーン横断独立再検証**: 1920z kit出版の `whale-96599-complete.jsonl`
  （4分割part再構成・3,772,027B・sha256 `5a939da1…` 公刊値一致・3,872 split+3,673 done）との
  slice単位比較で **3,872/3,872 splitのc0/c1がbyte-identical（mismatch 0・片側のみ0）**。
  K2596のcluster 0同一性を、1920z（fresh/34.65%起点）とは独立な
  「1430z push 3版（35.98%起点）」からの再現として確認（output/xcheck-96597-96599-tree.json）。
- 含意（1720z構造発見の再確認）: 分割木共有により、96599の完走recordが96597の
  残作業2,846葉の正確なc値表として機能する。

## 実行構成（2130z/2230zレーンproduction recipeの踏襲・threshのみcluster 0用に適応）

- partition: 2,846葉 → 2 worker × 1,423葉（round-robin・disjoint）。
- worker: `worker-driver99.sh`（2130z kit worker-driver.shをthresh 1e9・作業dir適応・それ以外verbatim）で
  `canon-slice65 --thresh 1e9 --budget-ms 270000 --only` をcomplete=trueまで自動resume。
  1呼び出し1起動・setsid nohup。23:46Zに2 worker起動。
- **完走判定はpendC==0**（workerのcomplete=trueは自分のリストの完了のみ・maxNodes abort反復に注意・歴代知見継承）。
- 進捗は環境リセットに備えてincrementを随時出版（increment-extract2.js・2130z方式）。

## 進捗（progress pushごとに更新）

- 第1回push（claim・3ec8b551）: 再構築・ゲート・phase A・分割木照合完了・worker 2本起動直後（23:46Z）。
- 第2回push（23:55Z・進捗push 1）: **96597 doneCfrac 43.47%**（1,828 done slices・doneC=583,905,926,003・
  pendC=759,107,262,125・**cyclic 0**・不変式OK・leaves=17,305,250,755・closed=235,309,231・
  closedMultSum=470,618,462・nodes=63,612,211,008）。seed起点から+7.49pp（約6分）・
  実測合計~2.7e8 c/s（2 worker・2コア環境・2130zレーンの1.66e8を上回る）。
  完走見積り: 残り56.52%に対し約47分（~00:40Z）。
  出版: `output/inc1-96597.part1of2.jsonl`+`part2of2`（seedに含まれないrecord 3,621件
  〔split 2,620・done 1,001〕・1,805,567B・sha256 `ec6a198d…`・行境界2分割・
  cat part1 part2 > inc1-96597.jsonl で再現・REASSEMBLE-IDENTICAL検証済み・fetch-back blob SHA一致）。
- 第3回push（00:01Z・進捗push 2）: **96597 doneCfrac 52.46%**（2,217 done slices・doneC=704,633,443,017・
  pendC=638,379,745,111・**cyclic 0**・不変式OK・leaves=21,704,355,683・closed=288,380,457・
  closedMultSum=576,760,914・nodes=79,473,300,027）。inc1起点から+8.99pp（約7.5分）・
  実測合計~2.24e8 c/s。完走見積り: 残り47.53%に対し約48分（~00:47Z）。
  出版: `output/inc2-96597.jsonl`（inc1時点以降の新規record 389件〔done 389・split 0〕・210,125B・
  sha256 `dd1fdd54…`・inc1と素）。
- 第4回push（00:11Z・進捗push 3）: **96597 doneCfrac 64.61%**（2,607 done slices・doneC=867,821,055,355・
  pendC=475,192,132,773・**cyclic 0**・不変式OK・leaves=27,911,389,547・closed=363,834,799・
  closedMultSum=727,669,598・nodes=102,113,926,465）。inc2起点から+12.15pp（約10分）・
  実測合計~2.3e8 c/s。完走見積り: 残り35.38%に対し約34分（~00:44Z）。
  出版: `output/inc3-96597.jsonl`（inc2時点以降の新規record 390件〔done 390・split 0〕・
  sha256 `0da5da30…`・inc2と素）。
- 第5回push（00:17Z・進捗push 4）: **96597 doneCfrac 70.40%**（2,777 done slices・doneC=945,569,743,734・
  pendC=397,443,444,394・**cyclic 0**・不変式OK・leaves=31,503,730,092・closed=407,314,762・
  closedMultSum=814,629,524・nodes=115,535,401,477）。inc3起点から+5.79pp（約6分）・
  実測合計~2.35e8 c/s。完走見積り: 残り29.59%に対し約28分（~00:44Z）。
  出版: `output/inc4-96597.jsonl`（inc3時点以降の新規record 170件〔done 170・split 0〕・94357B・
  sha256 `0b2b37d5…`・inc3と素）。
- 第6回push（00:26Z・進捗push 5）: **96597 doneCfrac 81.84%**（3,072 done slices・doneC=1,099,164,427,907・
  pendC=243,848,760,221・**cyclic 0**・不変式OK・leaves=36,781,237,350・closed=471,770,892・
  closedMultSum=943,541,784・nodes=135,107,220,936）。inc4起点から+11.44pp（約9分）・
  実測合計~2.4e8 c/s。完走見積り: 残り18.15%に対し約17分（~00:41Z）。
  出版: `output/inc5-96597.jsonl`（inc4時点以降の新規record 295件〔done 295・split 0〕・162824B・
  sha256 `a13335ea…`・inc4と素）。

- **~00:38Z環境リセット発生（本セッション1回目）→復旧完了（証明値損失ゼロ）**:
  作業dir喪失。公刊blob（seed push3版・inc1..inc5）から再構築:
  engine/census(8df102ba…)/plan65(08ae539a…)全SHA一致・merge-dedupで
  resume record 6,944 record（3,072 done・81.84%・pendC 243,848,760,221・cyclic 0・不変式OK）
  がsnap5（00:24Z出版分）と全桁一致。損失=未出版grind約14分分（snap5→snap6窓・推定~250 done）のみ。
  残り601葉を2分割（301/300）し00:46Zにworker 2本再起動。完走見積~01:04Z。

- **完走（01:04:53Z・第7回push）: whale 96597 COMPLETE — whale帯3個目の完走・cluster 0閉鎖（96597+96599）**。
  doneC==e==1,343,013,188,128（100%）・pendC==0・**cyclic 0**・不変式OK。
  証明値: leaves=47,275,089,500・closed=604,453,242・closedMultSum=1,208,906,484・nodes=175,126,712,416。
  7,545 record（3,872 split+3,673 done）・フルrecord 3,791,916B・sha256 `98b73a1d…`・5分割出版
  （REASSEMBLE-IDENTICAL検証済み）。
  検証電池: ①progress65最終（doneC==e・pendC==0）②独立jq集計が全証明値一致（第2実装）
  ③決定性スポット16/16 byte-identical（新規out fileで再実行・sorted比較）
  ④最終record vs 96599完走recordの分割木3,872/3,872 c0/c1一致
  ⑤**done集合同一性: 96597と96599で3,673/3,673 done sliceキーが完全一致**
  （cluster 0共有木のc>0葉集合が両軌道で同一であることを本番完走データで確定・K2596の含意の実証）
  ⑥多層再構成（seed push3版+inc1..inc6生連結）が完走全桁を再現。
  出版: `output/inc6-96597.jsonl`（resume時点以降の新規record 601件〔done 601〕・309,543B・
  sha256 `729c2659…`・inc5と素）+ `output/progress-complete.json` + フルrecord5分割。

## 出版形式

1430z push 3版seed + 本kitの `output/inc1-96597.part{1,2}of2.jsonl`（catで連結）・`inc2-…`（seed・
直前incのすべてに含まれないrecord）から `scripts/merge-dedup.js`（本kit・2130zレーンmerge-dedupと
同機能: identical重複吸収・splitMismatch/doneConflict検出）でフルrecordを再構成する
（多層出版・歴代規約）。抽出は `scripts/increment-extract2.js`（2130z kitとverbatim）。
inc1はphase Aの新規split 2,620件を含む（seed 1,252 split + inc1 2,620 split = 完全木3,872 split）。
完走後の権威あるフルrecordは `output/whale-96597-complete.part1of5.jsonl`..`part5of5`
（cat part1..part5 > whale-96597-complete.jsonl で3,791,916B・sha256 `98b73a1d…`・
REASSEMBLE-IDENTICAL検証済み・7,545 record）。seed+incの多層再構成とフルrecordは同一内容。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約に同じ）。
- 他レーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordである
  ためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
