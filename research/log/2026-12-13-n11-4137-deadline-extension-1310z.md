# n11 4137 lane deadline extension (1230z, 2026-12-13)

takeover claim `research/log/2026-12-13-n11-4137-20418-takeover-1230z.md`
(commit 4d8155f6) の運用変更記録。**11x11 空盤の勝敗は UNKNOWN のまま。
本変更は探索の継続性確保のみを目的とし、verdicts は消費しない。**

## 背景

takeover relaunch (12:40Z) は deadline epoch 1797180017 (16:40:17Z,
+14400s) で 4137 driver を再開した。その後の実測レート:

- 完了済み行の所要時間は ~10.5 分/行 (15M gate ~4 分 + third pair ~5 分)、
  INDET escalation 行 (r2301 が該当) は 30M gate を含め ~25 分。
- 13:08Z 時点で 25/56 行完了、残り ~31 行。

完走 ETA は ~18:30-19:30Z であり、16:40:17Z の deadline では残り ~11 行で
`DEADLINE_STOP before r<row>` が発生し、次の毎時セッションによる再開まで
~50 分の計算損失が見込まれた。driver は行境界でしか停止しないため
データの損失はないが、1.0 CPU の cgroup quota を 2 driver で時分割している
環境では継続性の損失が大きい。

## 実施内容 (13:08:37Z)

1. r2301 の 30M escalation 実行中に、4137 driver のプロセスグループ
   (pgid 2266) へ SIGTERM。
2. 同じ lane script を deadline epoch **1797196117 (21:08:37Z, +28800s)**
   で resume-safe 再開 (pinned launch form: `setsid nohup nice -n 19 bash
   scripts/lane4137.sh 1797196117 > /tmp/d4137-relaunch2-1315z.log 2>&1 &`,
   pid 11526, 13:08:57Z)。
3. 20418 driver は無影響 (kill なし・r8235 進行中を確認)。

## 再開時の観測

- SKIP r2297-r2300 (done 行 4 件を正しくスキップ) → START r2301。
- **pass-level resume**: r2301 の 15M 4-pass ファイル (pp1-pp4.out) は
  kill 前に完了済みだったため、再開 driver は 15M gate を再実行せず
  即時再評価し、元の run と同一の `15M 4/4 INDET -> 30M escalation` を
  再出力した (13:06:53Z 元 run と 13:08:57Z 再開 run で同一判定)。
  やり直しは 30M pp1 のみで、実損失 ~2 分。
- 再開直後の zero-loss xcheck (pinned fleetwipe_xcheck.py,
  kit `n11-fleetwipe-zeroloss-xcheck-1230z-20261213`): **TOTAL MATCH=727
  BAD=0** (4137: 198 MATCH, restarts=8, skip/done=(25,25) — 自再開分の
  SKIP 行も含めて log 行 vs raw 再導出が全件一致)。

## 新 deadline 下の見込み

- 4137 は ~21:08Z までに 56/56 到達見込み (INDET 行の割合により変動)。
- 次セッションは lane4137.log の進行を確認のこと: 完走 (56 .done +
  56 .third.done) なら `complete_4137.sh` 一括フロー → pincheck
  (r2317==r350 cache-agreement 必須) → completion kit 出版。
  停滞または DEADLINE_STOP 後残行がある場合は同じ script + 新 deadline で
  resume-safe 再開 (本記録と同じ手順)。
