# n11-14165-closeout-crosscheck-1305z-20261209 — 14165 full-class closeout交差検証（完了前出版・script-first）

## 目的

14165レーン（`_n11-176th-class14165-lane`、queue 58行 r5796-r5853）の
full-class closeout交差検証スクリプト。**本キットは14165ドライバーが
queue残り r5846-r5853 に到達する前に出版される**（script-first policy:
47fd2497の14170版と同型）。レーン完了後に再実行すれば
LANE14165_DONE（58/58）の完全closeout検証となる。

## 検証器

`verify_closeout_14165.sh` — 独立bash構造検証器（T1-T9 generic）。
14170版 verify_closeout_14170.sh（47fd2497・CLOSEOUT14170_OK=570/BAD=0
でLANE14170_DONE後に完走実績あり）の同型適応:

- OUTを14165レーンに変更・row listを r5796-r5853（58行）に変更
- 検査本体（T1-T9）は1行も変更なし（generic・verdict期待値ハードコードなし）
- dup義務（r5813==r1285・r5830==r588・r5838==r641・r5844==r5791・
  r5850==r5906・r5851==r2775・r5853==r5964）は専用キット
  （bdeabaff台帳・8d2ca6ac・f181dcc5等）が担うため、本検証器は
  構造検査のみ（gate 4pass node-exact・done整合・escalation・third A/B
  pair-identity・two-impl一致）

## 出版時点の状態（2026-12-09 ~13:05Z）とドライラン

- 14165ドライバー: r5845 CLOSED 12:56:21Z（gate LOSS(2) @16,323,617 @30M
  4/4 node-exact + third pair-identical LOSS(2) @19,370,861 @30M）。
  r5846実行中（12:56:21Z START）。残り8行。
- ドライラン（到達済み50行）: **CLOSEOUT14165_OK=486 BAD=0・2走byte一致**
  （sha256 f41b8fe9f3f09f9a...）。FAIL 0件。
  48行 in-lane CLOSED + 2行 TWO-IMPL-OPEN（r5796: 外部60M電池で閉鎖済み
  WIN(1) @30,404,725 pair-identical 09:06:58Z・r5840: 同 LOSS(2)
  @36,023,868 3471b4b1）+ 8行 PENDING（r5846-r5853）。
- 0 WIN/LOSS conflicts、0 node-exact violations（到達済み行全体）。

## 完了後の実行方法

```bash
bash verify_closeout_14165.sh   # LANE14165_DONE後。exit 0 iff BAD=0
```

成功時は `SUMMARY CLOSEOUT14165_OK=<N> BAD=0`（全行CLOSED/外部経路確定時
のNは完了時に確定）。2回実行してbyte一致を確認する。
dup行の到達時は併せて各dupキット（verify_dup_closure3.sh/4.sh・
check-r5853-dup.py系）を実行する。

## ファイル

- `verify_closeout_14165.sh` — 検証器本体
- `output/closeout14165-dryrun1.txt`, `output/closeout14165-dryrun2.txt` —
  出版時点ドライラン2走分（byte一致）
- `MANIFEST-sha256` — ファイルハッシュ

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費・adoption-pending scratch。
WIN/LOSS裁定はchain ownerのみ。nodesはdf-pn帳簿。
check.py/build.py未実行（repo checkoutなし・慣例開示）。
パソコン到達不可（scheduled task実行）。
