# circle-65-canon-slice-whale-269412-0350z-20261218 — whale攻略第十六レーン（269412 resume完走・cluster 5）【完走】

0350z長期レーンセッション（2026-12-18 03:47Z開始）。claim時点の最新main HEAD 164b86d7
（2026-12-18T03:41:13Z・0230zレーン s=539 chunk r18出版）で主張状況を確認し、
**whale rep 269412（k=2・size=8・h=1・e=1,961,960,668,680・cluster 5）のresume grindを本セッションが取得**した。

## 【本キットの主成果】whale 269412 完走（cluster 5初のproduction完走・2026-12-18 04:12Z）

- **pendC==0・doneC==e・doneCfrac 100%・不変式OK・cyclic 0**。
- 完走時集計（証明値）: **leaves=132,435,521,896・closed=1,725,566,844・
  closedMultSum=1,725,566,844・cyclic=0・nodes=494,745,764,336**・doneSlices=1,054。
- フルrecordは出版chain（1840z seed + 2100z inc1 + 2130z inc2..inc6 + 0050z inc7..inc12 +
  本kit inc13..inc15）から `scripts/merge-dedup.js` で再構成（2,283 records・
  splits 1,229・dones 1,054・dedupIdentical 0・splitMismatch 0・doneConflict 0）。
- **cyclic 0**: whale帯の完走record（96597・96599・96603・269412）はすべてcyclic 0のまま。

## claim（着手主張）

- **269412は0050zレーン（第十三レーン）が95.72%**（941 done・doneC=1,878,067,641,438・
  pendC=83,893,027,242・cyclic 0・inc12出版・02:12Z進捗push 7）**を最後に終了**。
  完走見積~02:21Zだったが完了recordの出版はなく、以降のcommitもない。
  以降の環境リセットで未出版進行分は喪失と推定。本レーンが出版chainからresumeした。
- 他レーンと重ならない: 269414（0110zレーン稼働中・78.51%）・269416（0110zレーンclaim済み）・
  269468（0220zレーン稼働中・50.03%）・269466（2330zレーン終了・32.95%で未完・次候補）・
  96597/96599/96603完走済み。
- thresh 1e10（1840z/2100z/2130z/0050z系cluster 5レーンと同一）。

## 再構築・検証（03:48-03:52Z・すべて公刊blobから・全SHA一致）

- engine: canon65par.js sha256 df9bf461…一致（113,910B・1840z parallel kit公刊blob）。
- census65on65再生成: 565,278行・sha256 8df102ba…一致（K2564公刊値・約170s・第16レーン再現）。
- canon-plan65再生成: 71,571軌道・sizeHist {1:14, 2:52, 4:1720, 8:69785}・
  totalE 4,218,855,878,118,032・sumRepE 2,109,423,046,364,023・sha256 08ae539a…一致（K2565公刊値）。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）canon-slice65 --thresh 1e8 完走・
  出力sha256 8f2ca366…が1720z公刊recordとbyte-identical（cmp全バイト一致・第16レーン再現）。
  121 done・432 splits・cyclic 0。
- seed chain 13ファイル取得（全sha256公刊値一致・末尾LF確認済み）。
- merge-dedup: 2,165 records（splits 1,224・dones 941・dedupIdentical 0・
  splitMismatch 0・doneConflict 0）。progress65が0050z公刊snap7と全桁一致
  （doneC=1,878,067,641,438・pendC=83,893,027,242・cyclic 0・不変式OK・
  leaves=125,971,999,984・closed=1,649,120,876・nodes=471,460,236,319）。
- partition: pending葉（c>0）108葉 → 2 worker × 54葉（round-robin・disjoint）。

## 実行構成（0050zレーンproduction recipeの踏襲）

- worker: worker-driver.sh（0050z kitとverbatim）で canon-slice65 --thresh 1e10
  --budget-ms 270000 --only をcomplete=trueまで自動resume。1呼び出し1起動・setsid nohup。
- cgroup CPU quota 1コア。2 worker並列は1コアを分割。
- **完走判定はpendC==0**（workerのcomplete=trueは自分のリストの完了のみ・
  --onlyリスト外に生じたsplit子孫は再partition反復で回収）。

## 進捗（progress pushごとに更新）

- 第1回push（claim・a75ca0e4）: 再構築・ゲート・merge検証完了・worker 2本起動直後（03:52Z）。
- 第2回push（03:59Z・進捗push 1・5ea4ba7e）: **97.25%**（996 done・doneC=1,908,006,962,536・
  pendC=53,953,706,144・cyclic 0・不変式OK）。chain起点+1.53pp（約7分）。
  出版: output/inc13-269412.jsonl（57 record〔split 2・done 55〕・24,131B・sha256 39e97054…）。
- 第3回push（04:18Z・進捗push 2・eca1ea66）: **99.15%**（1050 done・
  doneC=1,945,346,039,634・pendC=16,614,629,046・cyclic 0・不変式OK）。
  worker A/B完走（自分のリスト）後も--only外split子孫6葉が残り、再partition（6葉→3/3）で
  worker C/D、さらに4葉→2/2でworker E/Fの計3反復で回収（歴代recipeどおり）。
  出版: output/inc14-269412.jsonl（57 record〔split 3・done 54〕・sha256 9f97ba31…）。
- **第4回push（04:27Z・完走出版・本commit）: 完走**。出版: output/inc15-269412.jsonl
  （4 record〔done 4〕・2,250B・sha256 7fecc3c340a277aa3b4bf006473b8bcb32743702d068fc9dca28309463ea790b）。

## 完走時検証電池（すべてPASS・04:12-04:27Z）

1. **フルchain再構成**: chain + inc13..inc15 → 2,283 records・progress65で
   100%・pendC=0・不変式OK・cyclic 0・上記集計全桁。
2. **決定性**: 最大の最終スライス（nodes=2,339,719,675）をdone entryを除いた
   recordコピーから再grind → record 563B byte-identical・完走集計も全桁再現。
3. **269410（1645zレーン・15.4%部分record）との交叉検証**: split 475/475共通・
   c0/c1不一致0・片側のみ0（独立レーンの部分木が完走木に完全包含）。
4. **269414（0110zレーン・出版chain 78.51%）との交叉検験**: chain再構成で78.51%全桁再現
   （751 done・doneC=1,540,414,828,604・cyclic 0・不変式OK）。split比較: 共通1,215・
   不一致0。**DP-type部分集合（c0+c1>1e10）は1,203/1,203完全一致・片側0**。
   片側split（269414側4・269412側14）はすべてabort-type（c0+c1≤1e10）で、
   3/3の共通nodeで269414のabort-split c0+c1が269412木のcと厳密一致。
5. **構造知見（K2596 addendum）**: production recordは（a）共有DP分割木
   （c0+c1>threshの全split・cluster 5ではちょうど1,203）と（b）軌道固有の
   maxNodes abort-split（DFS node数は軌道固有・c≤1e10でも2.5e9 nodes超過で分裂）からなる。
   同一eのDP木同一性は（a）に厳密に成立し、（b）は共通nodeに不一致を生まない。
   詳細は output/xcheck-269410-269412-completetree.json。

## 出版形式

1840z seed + 2100z inc1 + 2130z inc2..inc6 + 0050z inc7..inc12 + 本kitの output/incN-269412.jsonl
から scripts/merge-dedup.js でフルrecordを再構成する（多層出版・歴代規約）。
抽出は scripts/increment-extract2.js（0050z kitとverbatim）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 完走時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う（本キットは完走済み）。
- 未完了軌道の生スライスrecord（worker別ファイル）はkit外（歴代規約）。
- 他レーンが存命中だった場合の重複grindについては、決定的エンジンによるbyte-identical recordである
  ためmerge-dedupで安全に統合できる（dedupIdenticalで吸収）。
