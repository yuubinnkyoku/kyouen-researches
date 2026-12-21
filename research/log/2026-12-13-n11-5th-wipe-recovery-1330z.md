# n11 5th wipe recovery: 4137 + 20418 relaunch (1230z, 2026-12-13)

~13:27Z のコンテナリセット（本日5回目）で当コンテナの両ドライバが死亡
したことの回復記録。**11x11 空盤の勝敗は UNKNOWN のまま。verdicts は
消費しない。**

## 状況

- ~13:27Z: bash 実行中の Koyeb リモートコマンド失敗 → コンテナリセット。
  4137 driver (pid 11526, deadline 1797196117) と 20418 driver (pid 2268系,
  deadline 1797180017) が死亡。`/home/user/kwork` 消滅。
  lane log の最終行: 4137 13:26:52 (r2302 15M INDET escalation),
  20418 13:27:06 (r8240 15M gate 完了)。
- **1200z コンテナは無影響**: 4725 lane は 13:30:03 (r2343 gate) まで
  連続進行。7791 も継続。今回のリセットは当コンテナのみ。

## 回復 (13:31:27Z)

両 lane script は reset-safe 設計（`[ -x "$BIN" ] || cp "$LANE/bin/host_bin"`
で lane 自身の bin/・third/ から自動復元）。pinned launch form で再開:

- 4137: pid 1120, deadline **1797197486 (21:04:46Z, +28800s)**
- 20418: pid 1122, deadline **1797183086 (17:31:26Z, +14400s)**
- 両 START 行とも bin=36542394eb3f7ab0 / third=08ea958ff59c3234
  （takeover claim 4d8155f6 の pin と一致）。

## 再開時の観測 (pass-level resume)

- 4137: SKIP r2297-r2301 → START r2302 → 完了済みの 15M 4-pass を
  即時再評価して `15M 4/4 INDET -> 30M escalation` を再出力
  （kill 前の 13:26:52 と同一判定）。30M gate からやり直し。
- 20418: SKIP r8237-r8239 → START r8240 → 完了済み 15M gate
  (result=2 @4,323,845) を再評価 → third pair 実行。
- 実損失: 4137 は r2302 の 30M gate の部分実行分 (~4 分)、
  20418 は r8240 の third pair の部分実行分 (~2 分)。

## zero-loss 検証

pinned fleetwipe_xcheck.py (kit
`n11-fleetwipe-zeroloss-xcheck-1230z-20261213`) 再実行 (13:33Z):

```
lane 4137: MATCH=230 BAD=0 restarts=9 skip/done=(26, 26)
lane 7791: MATCH=282 BAD=0 restarts=4 skip/done=(40, 56)
lane 20418: MATCH=282 BAD=0 restarts=5 skip/done=(46, 47)
lane 4725: MATCH=55 BAD=0 restarts=3 skip/done=(10, 11)
TOTAL MATCH=849 BAD=0
```

restarts の増分 (4137 +1, 20418 +1) は今回の再開。SKIP 行と raw
再導出が全件一致し、5回目の wipe でも completed pass の損失はゼロ。

備考: 再実行直後の xcheck で 4725 lane log の読み取りが一時的に
OSError Errno 5 を返した（mount の stale。cat と再試行で正常読め
3207 bytes・内容は 13:30:03 までの連続進行）。単発の I/O error で
死亡判定を出さないこと（12:33Z の誤判定と同じ教訓の再確認）。

## 次回以降

- 4137: ~21:04Z deadline。残り ~30 行 (r2302-r2331)。INDET 行
  (r2301 が新規 residue 化済み) の割合により完走は ~19-21Z 見込み。
  完走なら complete_4137.sh (rcfix 済み) → pincheck → completion kit 出版。
- 20418: ~17:31Z deadline。残り ~13 行 (r8240-r8252) で ~15:00Z
  完走見込み。完走なら complete_20418.sh (rcfix 済み) →
  pincheck_20418.py (残り r8248/r8252) → completion kit 出版。
