# n11-14170-closeout-crosscheck-FINAL-1300z-20261209 — 14170 full-class closeout交差検証・最終版

## 結果（2026-12-09 12:57Z実施、LANE14170_DONE後）

- CLOSEOUT14170_OK=570 BAD=0（2走byte一致: yes）
- 0 WIN/LOSS conflicts、0 node-exact violations
- LANE14170_DONE（58/58）: yes（12:55:58Z、queue complete）

## 前版からの差分

前版（47fd2497、12:35Z出版・CLOSEOUT14170_OK=557 BAD=0）は完了前
pre-completion editionで、r5968 INFLIGHT・r5969 PENDINGだった。本最終版は
両行の完了後に同じ検証器 verify_closeout_14170.sh（T1-T9 generic、
第二実装）を再実行したものである:

- r5968: CLOSED追記（gate LOSS(2) @11,108,953 @15M 4/4 node-exact
  12:22:35Z + third pair-identical LOSS(2) @13,235,019 @15M 12:49:01Z）
- r5969: CLOSED追記（gate LOSS(2) @7,147,849 @15M 4/4 node-exact
  12:53:09Z + third pair-identical LOSS(2) @8,417,208 @15M 12:55:58Z）
- 検査数 557→570（13検査増: r5968分T1-T6相当 + r5969分）

最終状態: 50行 in-lane CLOSED（前版48行+2行）、6行 TWO-IMPL-OPEN
（外部60M電池で閉鎖済み: r5919/r5931/r5952/r5964/r5965/r5966）、
2行 GATE-OPEN（外部100M電池: r5950/r5961）。全58行が何らかの
閉鎖経路で処理済みまたは外部経路に確定移管されている。

r5969のdup義務（r5969==r2779）は専用キット
（n11-5969-dup-confirm-1230z-20261209、VERIFY_DUPCLOSURE2_OK=24 BAD=0）
で別途機械検証済み。

## ファイル

- `output/closeout14170-final-run1.txt`, `output/closeout14170-final-run2.txt`:
  最終版検証器2回分の全出力（byte一致）
- `MANIFEST-final-sha256`: 本最終版アドオンのファイルハッシュ

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費・adoption-pending scratch。
WIN/LOSS裁定はchain ownerのみ。nodesはdf-pn帳簿。
check.py/build.py未実行（repo checkoutなし・慣例開示）。
パソコン到達不可（scheduled task実行）。
