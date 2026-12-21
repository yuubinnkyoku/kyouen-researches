# circle-65-canon-slice-whale-269414-0110z-20261218 — whale攻略（269414 resume・cluster 5・第十一レーン引継ぎ）

0110z長期レーンセッション（2026-12-18 01:10Z開始）。2230zレーン（第十レーン）が00:21Z進捗push 5
（57.81%）以降50分間pushなしでセッション終了と判定し、**whale rep 269414（k=2・size=8・h=1・
e=1,961,960,668,680・cluster 5）のresume grindを本セッションが取得**した。

## claim時点の並走確認（最新main a8c63596・01:16:47Z）

- 269412: 0050zレーン稼働中（76.59%・完走見積~02:10Z）— 重複なし。
- 269466: 2330zレーンが01:13:34Zにclaim（cluster 3・23.21%起点）— 重複なし。
- 269416: 1920zレーンclaim（21:17Z・fresh）以降進捗出版なし・レーン死亡 — 当セッション後半の候補。
- 96597/96599/96603/269410: 完走済み。

## 着手時点の再構築（全SHA一致・2026-12-18 01:11-01:19Z）

- エンジン: canon65par.js（113,910B・sha256 df9bf461…一致・1840z parallel kit公刊blob）。
- census65on65再生成: 565,278行・sha256 8df102ba…（K2564公刊値一致・単一プロセス・172s）。
- canon-plan65再生成: 71,571軌道・sha256 08ae539a…（K2565公刊値一致）。
- 検証ゲート: rep 273223 canon-slice65 --thresh 1e8 完走・出力sha256 8f2ca366… が1720z公刊recordと
  byte-identical（第14レーン再現）。
- seed chain: 1840z kit whale-269414.jsonl（198,579B・sha256 ebe0ec25…一致）+ 2230z kit
  inc1..inc4（各sha256一致: 9247ff33…/f4cae392…/d0441ffb…/b8f30a6c…）をmerge-dedup.jsで統合:
  903 records（splits 663・dones 240・dedupIdentical 0・splitMismatch 0・doneConflict 0）。
- progress65: **57.81%全桁再現**（doneSlices 240・doneC=1,134,211,231,412・pendC=827,749,437,268・
  pendSlices 664・cyclic 0・不変式OK・leaves=75,870,740,111・closed=1,020,795,273・
  closedMultSum同値・nodes=287,182,690,980）。2230z公刊progress push 5と完全一致。

## 出版chainのgapの特定と本セッションでの解消（副成果）

- 2230zレーンのincrement抽出は同レーンのphase A record（cluster 5完全分割木1,203 split）を
  基線にしていたため、**phase Aが生成したsplit record（約540件）が出版chainに含まれていない**
  （出版chainは663 splitで完全木1,203に不足・ただし自己整合: 不変式OK・doneC+pendC=e厳密）。
- phase Aは決定的（DPのみ・数秒）なので欠損splitは出版chainから再生可能であり証明値への影響はない。
- **本セッションのincrement抽出は出版chain（seed+inc1..inc4）を基線とする**ため、
  再生したphase A splitはinc5として出版され、gapは本セッションのpushで閉じる
  （以後のresumeは完全木を直接mergeできる）。

## 計画（2130z/0050z production recipeの踏襲）

1. phase A（thresh 1e10・--only 空ファイル）: 663 split → cluster 5完全木1,203 splitへの展開を
   確認（K2596: 269410/269412/269416とc0/c1一致が既に機械検証済み）。
2. slice_partition partition → 2 worker（round-robin）→ worker-driver.sh
   （budget-ms 270000・1呼び出し1起動・setsid nohup）→ merge-dedup.js → progress65 →
   pendC>0なら再partition反復 → **pendC==0で完走**。
3. 進捗は環境リセットに備えてincrementを随時出版。
4. 完走時: 完走recordをただちにpush → 検証電池（無作為slice再実行byte比較・独立jq集計・
   269412/269410との分割木・done集合比較）→ K item・log更新。

## 進捗（progress pushごとに更新）

- 第1回push（claim）: 再構築・ゲート完了・57.81%全桁再現・phase A・worker起動直前（01:20Z）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約に同じ）。
- 2230zレーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordで
  あるためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
- 第2回push（進捗push 1・01:23Z）: **269414 doneCfrac 58.05%**（308 done slices・doneC=1,139,064,985,839・pendC=822,895,682,841・**cyclic 0**・不変式OK・leaves=76,246,731,053・closed=1,024,806,616・closedMultSum同値・nodes=288,492,912,370）。resume起点から+0.24pp（約5.5分・開始直後のmaxNodes abort 2件〔c=9,912,228,495・各~53s〕と深い1-heavy領域の小slice群で低速出だし）。出版: `output/inc5-269414.jsonl`（出版chain〔seed+inc1..4〕に含まれないrecord 610件〔split 542〔phase A完全木540+abort 2〕・done 68〕・298,556B・sha256 0b337f1e…）— **本pushで2230zレーンのphase A split未出版gapを解消**（出版chainが完全木1,205 splitを直接持つ）。cluster 5分割木の269412出版chain（1,216 split・76.59%）との交叉検証: 1,203/1,203 c0/c1完全一致・mismatch 0・onlyInB 13（269412のgrind中abort split）。
- 第3回push（進捗push 2・01:50Z）: **269414 doneCfrac 65.28%**（615 done slices・doneC=1,280,795,068,833・pendC=681,165,599,847・**cyclic 0**・不変式OK・leaves=86,044,396,726・closed=1,144,538,414・closedMultSum同値・nodes=323,983,003,589）。進捗push 1起点から+7.23pp（約27分・実測~9.8e7 c/sに向上・big葉領域に入りレート回復）。完走見積: 残り34.71%に対し~1.5-2時間（~03:15Z）。出版: `output/inc6-269414.jsonl`（inc5時点以降の新規record 315件〔split 8・done 307〕・171,443B・sha256 f6d28907…・inc5と素）。
- 第4回push（進捗push 3・02:09Z）: **269414 doneCfrac 73.11%**（709 done slices・doneC=1,434,427,067,407・pendC=527,533,601,273・**cyclic 0**・不変式OK・leaves=97,135,232,108・closed=1,275,962,515・closedMultSum同値・nodes=364,804,023,585）。進捗push 2起点から+7.83pp（約21分・実測~1.2e8 c/sで安定）。完走見積: 残り26.88%に対し~73分（~03:22Z）。出版: `output/inc7-269414.jsonl`（inc6時点以降の新規record 98件〔split 4・done 94〕・54,287B・sha256 e3eae79a…・inc5/inc6と素）。

## erratum + 復旧（02:13Z環境リセット2回目・inc5/inc6出版切詰めの発見）

- ~02:13Zに環境リセットが発生（本セッション1回目・本whaleで2レーン連続のリセット）。
  worker 2本とローカル作業dirを喪失。公刊blobから復旧中に以下を機械確定した。
- **inc5/inc6の出版ファイルが切り詰められていた**: 出版inc5=63,814B（130 record・意図は610 record・298,556B）・
  出版inc6=63,670B（118 record・意図は315 record・171,443B）。**根因: push contentの構成に使った
  sandboxのfile readが~64KBで切り詰める**（1.89MBのcensusファイルで63,993文字しか返さないことを実測）。
  push時にfetch-backした「文字列完全一致」検証は、切り詰められた出版物と同じ切り詰め読みを比較して
  いたため素通りした（検証の穴・本erratumの主眼）。
- 影響範囲の機械確定: seed（198,579B・sha ebe0ec25…一致）・inc1..inc4（sha 9247ff33/f4cae392/
  d0441ffb/b8f30a6c…全一致）・inc7（54,287B・sha e3eae79a…一致）・calkit全ファイル（<4KB）は無傷。
  0050zレーンの269412 chain（inc7..inc12・最大54,564B）も全ファイル<64KBで無傷。
- 切詰めは行境界で、出版inc5/inc6の全行は正当なJSONで真のincrementの部分集合（欠損・破損recordなし）。
  したがってchainは健全のままrecord欠損のみ。
- **出版chainから復旧可能な状態（merge-dedup・全record検証済み）: doneCfrac 62.43%**
  （444 done・doneC=1,225,034,587,365・pendC=736,926,081,315・cyclic 0・不変式OK・
  leaves=89,169,010,131・closed=1,177,743,789・nodes=335,899,486,740）。
  損失=inc5の68 done + inc6の197 done + inc7出版（02:09Z）からリセット（02:13Z）までの窓
  ≈10.7pp分のgrind（決定的エンジンなので再grindで完全回復・splitはphase Aで数秒再生）。
- **対策（全レーンへ公開）**: (1) incrementの出版ファイルは<60KBに分割（incN-partM形式）する。
  (2) push後検証は「出版byte数 vs ローカルファイルサイズ」の比較に変更（文字列比較は同じ切詰め読みを
  使うと素通りする）。(3) 大きいcontentの構成はoffset/limitの分割読みで行う。
  本kitの以後のincrement（inc8以降）は出版chain全体（seed+inc1..inc7）を基線に抽出する
  （多層出版規約・increment-extract2.js seed=merged-pub prevMerged=-）。

## 復旧完了（02:23Z・worker 2本再開）

- census65on65（565,278行・sha 8df102ba…一致）・plan65（71,571軌道・sha 08ae539a…一致）を再生成。
- **gate rep 273223（thresh 1e8）完走・出力sha 8f2ca366…が1720z公刊recordとbyte-identical**
  （リセット後の再現・決定性を再確認）。
- **phase Aで全分割木を再生（1,215 split）し、erratumの復旧基準点を訂正**: 出版chainの444 done
  recordのうち、切詰めで失われたsplitを祖先に持つものが不完全木（805 split）では会計上pendingに
  落ちていた。全木再生後の正しい復旧基準点は **doneCfrac 67.18%**
  （444 done・doneC=1,318,115,899,659・pendC=643,844,769,021・cyclic 0・不変式OK・
  leaves=89,169,010,131・closed=1,177,743,789・nodes=335,899,486,740）。
  erratum記載の62.43%は不完全木での過小評価（差93,081,312,294 c = 到達不能だったdone質量）。
  なおprogress65の会計定義上、done recordはsplit木経由で到達可能になって初めてdoneCに計上される
  （不完全chainでのprogress測定は過小評価になりうる教訓）。
- 損失の確定値: inc7出版時点（73.11%）との差 = 116,311,167,748 c（5.93pp）+ 02:09Z以降リセットまでの
  未出版窓（~4分・~1.5pp）≈ **7.4pp分を再grindで回復**（決定的エンジン・全record再生成可能）。
- partition: pending 596葉 → 2 worker × 298（round-robin・disjoint）→ worker-driver.sh
  （thresh 10000000000・budget-ms 270000）で02:23Zに再開。
- 完走見積り: 残り32.81%に対し実測~1.2e8 c/sで約90分（~03:55Z）。
- 第5回push（進捗push 4・02:43Z）: **269414 doneCfrac 73.11%**（709 done slices・doneC=1,434,427,067,407・pendC=527,533,601,273・**cyclic 0**・不変式OK）。復旧基準点67.18%から+5.93pp（約20分・実測~1.2e8 c/s）で**リセット前の最高水準（inc7出版時点73.11%）に復帰**。出版: `output/inc8-part1..7-269414.jsonl`（出版chain〔seed+inc1..inc7〕に含まれないrecord 677件〔split 412〔phase A全木再生分〕・done 265〕・合計342,515B・全体sha256 e20a2f9d…・**54-55KB×7 partに分割出版**〔切詰め対策実施・連結で原文とbyte一致確認済み〕・part sha 6d764442/536f49c1/6b2fd7a9/19d693ff/1e2d9c1f/ea8f259c/10935b1c…）。以後のincrementは出版chain全体（seed+inc1..inc8全part）を基線に抽出。
- 第6回push（進捗push 5・03:03Z）: **269414 doneCfrac 78.51%**（751 done slices・doneC=1,540,414,828,604・pendC=421,545,840,076・**cyclic 0**・不変式OK）。inc8出版起点から+5.40pp（約20分・実測~1.1e8 c/s）。完走見積: 残り21.49%に対し~80分（~04:25Z）。出版: `output/inc9-269414.jsonl`（inc8時点以降の新規record 44件〔split 2・done 42〕・24,530B・sha256 e4edbe7d…・inc8と素・単一part〔<60KB〕）。
