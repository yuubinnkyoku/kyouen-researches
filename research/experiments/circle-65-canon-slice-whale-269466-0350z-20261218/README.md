# circle-65-canon-slice-whale-269466-0350z-20261218 — whale攻略第十七レーン（269466 resume・cluster 3・k2s8h1）

0350z長期レーンセッション（2026-12-18 04:35Z・269412完走出版に引き続き）。claim時点の最新main HEAD e34011b3
（04:28:44Z・K2596 addendum）で主張状況を確認し、**whale rep 269466（k=2・size=8・h=1・e=1,343,022,689,364・cluster 3）のresume grindを本セッションが取得**した。

## claim（着手主張）

- **269466は2330zレーン（第十四レーン）が32.95%**（257 done・inc2出版・01:34Z進捗push 2）
**を最後に終了**（以降のcommitなし・未出版進行分は喪失と推定）。
- 他レーンと重ならない: 269414（0110zレーン稼働中・78.51%超）・269416（0110zレーンclaim済み）・
  269468（0220zレーン稼働中・50.03%超・同一cluster 3で別軌道）・
  269410（1645z打ち切り15.4%・cluster 5）・96597/96599/96603/269412完走済み。
- thresh 1e10（1530z seed・2330zレーンと同一）。

## inc1切詰めの機械確定（erratum・2330zレーンの出版に対して）

- **2330z kit inc1-269466.jsonlは~64KB truncate prefix**: 2330z README記載は
  「559 record〔split 432・done 127〕・280,542B・sha256 8b63eb1d…」だがmainのファイルは
  **63,560B・128 record（すべてsplit・done 0）**（sha256 6760dc27…）。127 done recordと
  304 splitが出版chainから欠落（0110zレーンinc5/inc6・2330z phaseAと同一のsandbox file read
  切詰め。行境界truncateのためchainは健全・不正recordなし）。
- 欠落splitはphase Aで再生（決定的・5.2s）。欠落done（~2.57ppぶん）は再grindで回復。
- seed（172,157B・519 record・sha256 da6b452a…）・inc2（45,847B・83 record・sha256 2322d184…
  =2330z README公刊値一致）は無傷。

## 再構築・検証（04:36-04:40Z・すべて公刊blobから）

- engine/census/plan65/gate: 本セッションで269412完走に使用したものと同一
  （engine sha256 df9bf461…・census 8df102ba…・plan65 08ae539a…・gate rep 273223
  byte-identical第16レーン・すべて公刊値一致済み）。
- **phase A全木再生**: fresh・thresh 1e10・--only空・5.2s・**890 split・sha256 6432d2d9…**
  （2330z README公刊値と完全一致・mainの切詰めphaseAファイル63,859Bは本ファイルのprefix）。
- merge-dedup（seed + inc1切詰め + inc2 + phaseA）: **1,030 records**（splits 900・dones 130・
  dedupIdentical 590・splitMismatch 0・doneConflict 0）。progress65: **復旧基準点 30.38%**
  （doneSlices 130・doneC=408,112,814,386・pendC=934,909,874,978・**cyclic 0**・不変式OK・
  leaves=25,614,034,864・closed=357,917,608・nodes=94,533,721,900）。
  （2330zローカル到達の32.95%との差2.57pp = inc1切詰めで失われた127 doneぶん・整合。）
- partition: pending葉（c>0）**571葉** → 2 worker × 286/285（round-robin・disjoint）。
- worker 2本起動（04:40Z・setsid nohup・thresh 1e10・budget-ms 270000）。

## 進捗（progress pushごとに更新）

- 第1回push（claim・c6767102）: 再構築・phase A再生・merge検証完了・worker起動直前。
- 第2回push（04:47Z・進捗push 1・e5741c25）: **269466 doneCfrac 30.81%**（183 done slices・
  doneC=413,880,361,138・pendC=929,142,328,226・**cyclic 0**・不変式OK・
  leaves=26,108,876,476・closed=363,164,087・closedMultSum同値・nodes=96,226,410,415）。
  復旧基準点30.38%から+0.43pp（約7分・浅層小slice帯で低速出だし）。
  出版: output/inc1-269466-part1..4（355 record〔split 302・done 53〕・175,602B全体・
  4分割行境界出版・REASSEMBLE-IDENTICAL検証済み・全体sha256 c142590a…）。
  **本pushでphase A全木890 splitと2330z inc1切詰めgapを出版chain上で解消**
  （以後のresumeは本kit inc1をmergeするだけで完全木を直接持てる）。
- 第3回push（04:52Z・進捗push 2）: **269466 doneCfrac 33.46%**（266 done slices・
  doneC=449,439,510,614・pendC=893,583,178,750・**cyclic 0**・不変式OK・
  leaves=28,584,606,274・closed=393,755,305・closedMultSum同値・nodes=105,137,693,898）。
  進捗push 1起点+2.65pp/約13分（中層帯でレート上昇）。
  出版: output/inc2-269466.jsonl（85 record〔新規split 2・done 83〕・46,371B・60KB未満のため分割不要）。

## 出版形式

1530z seed + 2330z inc1（切詰めprefix）+ 2330z inc2 + 本kitの output/incN-269466-partM.jsonl
（出版chainのすべてに含まれないrecord・行境界分割で60KB未満）から scripts/merge-dedup.js
（0050z kitとverbatim）でフルrecordを再構成する。抽出は scripts/increment-extract2.js。
分割は scripts/split-parts.js（REASSEMBLE-IDENTICAL検証つき）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約）。
- 他レーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordである
  ためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
