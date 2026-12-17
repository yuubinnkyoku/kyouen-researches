
## 進捗（progress pushごとに更新）

- 第1回push（claim・45983e8a・21:4xZ）: 再構築完了（エンジン・census・plan65全SHA公刊値一致・
  ゲートrep 273223 byte-identical〔第10レーン〕・seed git blob SHA 33ae29c8…一致・
  progress65 29.49%/669 done/cyclic 0/不変式OKの1840z監査値再現）・worker起動直前。
- 第2回push（21:5xZ・進捗push 1）: **96603 doneCfrac 34.24%**（+4.75pp・1,468 done・
  doneC=459,984,109,717・pendC=883,040,998,619・**cyclic 0**・不変式OK）。
  実測合計~1.33e8 c/s（2 worker/1コアquota・k3h2）。完走見積り残り約110分。
  出版形式: 1430z seed + increment方式（`output/newdones-96603.jsonl` = seed超分のdone 824件・
  435,055B・merge-dedupでseedとworkerを統合したsnapshotから抽出・conflict 0）。
  再構成手順: 1430z seed（+末尾LF）+ 本incrementのdone集合 + phase A（決定的・数秒）で
  split木を再生し progress65 で検証。
