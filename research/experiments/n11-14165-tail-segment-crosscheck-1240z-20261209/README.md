# n11-14165-tail-segment-crosscheck-1240z-20261209 — 14165レーン末尾segment（r5835-r5845）第三者構造交差検証

## 目的

14165レーン（58行）のうち、1050Z inflight preverifyキット
（n11-14165-inflight-preverify-1050z-20261209・snapshotはr5796-r5834の39行）
の境界以降に完了した**末尾segment r5835-r5844**を、一次資料から独立bash
実装で構造検証する（verify_tail_segment.shの14165適用版・T1-T9汎用・
期待値ハードコードなし）。**r5845は出版時点で30M昇格中（INFLIGHT）**で
あり、完了後に再実行すれば末尾11行の全構造検証として完結する。

## 結果（run1/run2 byte-identical）

**TAILSEGMENT_OK=93 BAD=0（exit 0・2走byte一致）**

- r5835, r5836, r5837, r5838, r5839, r5841, r5842, r5843: **CLOSED** —
  すべてgate LOSS(2) @15M 4/4 node-exact + third LOSS(2) pair-identical @15M
  （two-impl一致）。r5838はdup義務r5838==r641でもある（gate-only・
  29bc8f1eでbyte-exact確認済み・本キットは構造側）
- r5840: **TWO-IMPL-OPEN（in-lane）** — gate LOSS(2) @29,642,973 @30M
  （15M昇格4/4 INDET node-exact）+ third indef @30M。外部60M電池で閉鎖済み
  （3471b4b1: LOSS(2) @36,023,868 A/B node-identical・3f425a11再解析）
- r5844: **CLOSED** — gate WIN(1) @14,107,041 @15M 4/4 + third WIN(1)
  @16,848,100 @30M pair-identical（唯一のWIN行・dup義務r5844==r5791は
  336707c9+bb4a3b9dで二重検証済み）
- r5845: **PENDING** — 15M 4/4 INDET→30M昇格中（pp1/pp2はLOSS(2)
  @16,323,617 node-exact一致で完了済み・pp3/pp4実行中）

WIN/LOSS conflict 0・node-exact violation 0。verdictの新規裁定は行わない。

## ファイル

- `verify_tail_segment_14165.sh` — 汎用構造検証器（14170版からの
  lane path・行リスト変更のみ・diffは2行）
- `output/tailsegment14165-run1.txt`, `output/tailsegment14165-run2.txt`
- `MANIFEST-sha256`

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費。WIN/LOSS裁定はchain ownerのみ。
nodesはdf-pn帳簿。本キットは構造検証のみを行い、勝敗を断定しない。
