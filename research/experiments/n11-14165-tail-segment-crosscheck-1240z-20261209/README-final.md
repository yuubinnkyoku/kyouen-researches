# n11-14165-tail-segment-crosscheck-FINAL-1300z-20261209 — 14165 tail segment交差検証・最終版

## 結果（2026-12-09 12:58Z実施、r5845 third完了後）

- TAILSEGMENT_OK=105 BAD=0（2走byte一致: yes、sha256 233bb2c60004cea0...）
- 0 WIN/LOSS conflicts、0 node-exact violations

## 前版からの差分

前版（c86a7cbd、12:33Z出版・TAILSEGMENT_OK=93 BAD=0）はr5845が
30M昇格中（gate未完了）だった。本最終版はr5845の完全完了後に同じ
検証器 verify_tail_segment_14165.sh（T1-T9 generic・第二実装）を
再実行したものである:

- r5845: CLOSED追記（gate LOSS(2) @16,323,617 @30M 4/4 node-exact
  12:48:00Z + third pair-identical LOSS(2) @19,370,861 @30M 12:56:21Z。
  15M昇格rawもT5で検証済み: 15M 4/4 node-exact INDET）
- 検査数 93→105（12検査増: r5845のgate 4pass・escalation・third分）

最終状態（r5835-r5845の11行）: 10行 in-lane CLOSED、
r5840 TWO-IMPL-OPEN（in-lane scope外、外部60M電池で閉鎖済み 3471b4b1:
LOSS(2) @36,023,868 pair-identical）。

14165レーンはr5846へ移行済み（12:56:21Z START）。残りqueue:
r5846-r5853（8行、うちdup義務 r5850==r5906・r5851==r2775・r5853==r5964）。

## ファイル

- `output/tailsegment14165-final-run1.txt`, `output/tailsegment14165-final-run2.txt`:
  最終版検証器2回分の全出力（byte一致）
- `MANIFEST-final-sha256`: 本最終版アドオンのファイルハッシュ

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費・adoption-pending scratch。
WIN/LOSS裁定はchain ownerのみ。nodesはdf-pn帳簿。
check.py/build.py未実行（repo checkoutなし・慣例開示）。
パソコン到達不可（scheduled task実行）。
