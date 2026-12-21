# n11-14165-closeout-crosscheck-FINAL-1340z-20261209 — 14165 full-class closeout交差検証・最終版

## 結果（2026-12-09 13:36Z実施、LANE14165_DONE後）

- **CLOSEOUT14165_OK=567 BAD=0**（2走byte一致: yes）
- 0 WIN/LOSS conflicts、0 node-exact violations、0 PENDING/INFLIGHT
- **LANE14165_DONE（58/58）: 13:35:31Z（queue complete）**

## 前版からの差分

前版（9df5d2ad、13:00Z出版・ドライラン CLOSEOUT14165_OK=486 BAD=0）は
r5846-r5853の8行が未到達だった。本最終版はLANE14165_DONE後に同じ検証器
verify_closeout_14165.sh（T1-T9 generic・第二実装・期待値ハードコードなし）
を再実行したもの:

- r5846: CLOSED（gate LOSS(2) @17,259,434 @30M 4/4・A@15M runlimit→30M昇格
  13:01:40Z + third pair-identical LOSS(2) @20,235,158 @30M 13:04:32Z）
- r5847: CLOSED（gate LOSS(2) @5,546,189 @15M 4/4 13:05:22Z + third
  pair-identical LOSS(2) @6,506,439 @15M 13:06:06Z）
- r5848: CLOSED（gate LOSS(2) @10,906,610 @15M 4/4 13:07:49Z + third
  pair-identical LOSS(2) @12,945,515 @15M 13:09:13Z）
- r5849: TWO-IMPL-OPEN（gate 15M INDET→30M LOSS(2) @24,957,756 4/4
  13:15:10Z + third indef @30M 13:17:29Z → 外部60M電池義務・owner移管）
- r5850: CLOSED（gate LOSS(2) @11,864,790 @15M 4/4 13:19:15Z + third
  pair-identical LOSS(2) @13,945,250 @15M 13:20:41Z）— dup義務は専用キット
  で別途機械検証済み（VERIFY_DUPCLOSURE3_OK=24 BAD=0・9b7ae4d2）
- r5851: CLOSED（gate WIN(1) @5,114,744 @15M 4/4 13:21:23Z + third
  pair-identical WIN(1) @5,988,723 @15M 13:22:05Z）— dup義務は専用キット
  で別途機械検証済み（VERIFY_DUPCLOSURE4_OK=24 BAD=0・726461f4）
- r5852: CLOSED（gate LOSS(2) @14,895,475 @15M 4/4 13:24:17Z + third
  15M INDET→30M pair-identical LOSS(2) @17,594,488 @30M 13:26:51Z）
- r5853: TWO-IMPL-OPEN（gate 15M INDET→30M LOSS(2) @28,217,209 4/4
  13:33:15Z + third indef @30M 13:35:31Z → 外部60M電池義務・owner移管）—
  reverse dup義務は専用キットで別途機械検証済み
  （VERIFY_DUPCLOSURE5_OK=33 BAD=0）

## 最終状態（58行）

- **54行 in-lane CLOSED**（9行 WIN(1) + 45行 LOSS(2)・すべて4/4 node-exact +
  third pair-identical）
- **4行 TWO-IMPL-OPEN**（gate decisive @30M + third indef @30M・外部電池経路）:
  - r5796: 外部60M電池で閉鎖済み（WIN(1) @30,404,725 pair-identical）
  - r5840: 外部60M電池で閉鎖済み（3471b4b1）
  - r5849: **外部60M電池義務（未実施・owner移管）**
  - r5853: **外部60M電池義務（未実施・owner移管）**

class 14165のdup閉鎖面は完全閉鎖（文字列key監査 f477d058: 無申告義務0・
7 dup keyすべて確認済み: r5844==r5791・r5813==r1285・r5830==r588・r5838==r641・
r5850==r5906・r5851==r2775・r5853==r5964）。

## ファイル

- `output/closeout14165-final-run1.txt`, `output/closeout14165-final-run2.txt`:
  最終版検証器2回分の全出力（byte一致）
- `MANIFEST-final-sha256`: 本最終版アドオンのファイルハッシュ

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費・adoption-pending scratch。
WIN/LOSS裁定はchain ownerのみ。nodesはdf-pn帳簿。check.py/build.py未実行
（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。
