# 決定性 3 回実行（0030z セッション・Node 22 単プロセス）

mode ごとに 3 回実行し stdout を byte-identical 比較（cmp）。
REG68 の実行時間は ~250 秒/回。stderr の coverage 行は決定性対象外（設計）。

| mode | 3x byte-identical |
|---|---|
| REG70 | yes |
| REG69 | yes |
| CONTROL | yes |
| RUNM68 | yes |
| REG68 | yes |

sha256:
  REG70: 4262876db384ff74f8a6550fd35aa6ec19f9c5ae49253fe77a2656a9b275c13d
  REG69: af78d6d0fa781ecfc7d22edee49c521280742d79eea7fc74335335ac30bc0488
  CONTROL: 68acc8d2c0321f7e164a3f04d4a2e416d591fcd4e6c9917e97cd29b0148d13bc
  RUNM68: 99247167f74413bae49327c1235cbb482074134fec05031c63348ca6683f9779
  REG68: bc555fa5c0404f98485662ee00a0fa0cdd0e10cadddcd127d81450865b5b0ec3

REG68 run2/run3 の cmp 結果: identical / identical。
高速 4 モードの run2/run3 の cmp 結果: すべて identical。
