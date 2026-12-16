# X1 — 出版検証器の再実行（2010z xcheck）

`python3 scripts/circle70_closure.py`（出版script・無改変・スクラッチコピー）
を3回実行:

| run | rc | stdout | log.json | stderr |
|---|---|---|---|---|
| 1 | 0 | 出版 stdout.txt と byte-identical | 出版と meta.generated のみ差分 | 0B |
| 2 | 0 | 同左 | 同左 | 0B |
| 3 | 0 | 同左 | 同左 | 0B |

- 6チェックすべて PASS（CHK-CONSTS・CHK-ENUM70-CYCLIC-ALLZERO・
  CHK-K4-STRUCTURE・CHK-CONTROL-POS-N4M8・CHK-CONTROL-NEG・CHK-MUT）。
- `allPass=True checks=6`・`CONCLUSION: maxCircle(70) < 70`。
- 実行時間約 0.9 秒/回。
- 3回の log.json は meta.generated を除き互いに byte-identical
  （kit READMEの「3回実行で byte-identical・差分は generated のみ」の主張を再現）。
