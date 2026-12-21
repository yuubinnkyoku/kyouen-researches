# n11-14170-tail-segment-crosscheck-1240z-20261209 — 14170レーン末尾segment（r5963-r5969）第三者構造交差検証

## 目的

14170レーン（58行・full class）のうち、1050Z inflight preverifyキット
（n11-14170-inflight-preverify-1050z-20261209・snapshotはr5912-r5962の52行）
の境界以降に完了した**末尾segment r5963-r5967**を、一次資料から独立bash
実装で構造検証する。**本キットはr5968/r5969完了前に出版される**
（script-first policy）。r5968/r5969完了後に再実行すれば末尾7行の
全構造検証として完結する。

## 結果（run1/run2 byte-identical・sha256 bd1185fb...）

**TAILSEGMENT_OK=59 BAD=0（exit 0・2走byte一致）**

- r5963: **CLOSED** — gate LOSS(2) @8,561,339 @15M 4/4 node-exact +
  third LOSS(2) @10,341,105 @15M pair-identical・two-impl一致
- r5964: **TWO-IMPL-OPEN（in-lane）** — gate LOSS(2) @28,217,209 @30M
  （15M昇格履歴4/4 INDET node-exact）+ third indef @30M（A@15M/A@30M
  runlimit・Bなしはindef設計どおり）。third側は外部60M電池で閉鎖済み
  （5228ca2f: LOSS(2) @33,381,208 A/B node-identical・bd41bfd5再解析）
- r5965: **TWO-IMPL-OPEN（in-lane）** — gate WIN(1) @25,162,746 @30M +
  third indef @30M。外部60M電池で閉鎖済み（82943b28: WIN(1) @30,369,928）
- r5966: **TWO-IMPL-OPEN** — gate LOSS(2) @27,783,895 @30M + third indef
  @30M。third-60M電池prereg済み（7b95f966・LOSS(2)予測）・実行中
- r5967: **CLOSED** — gate LOSS(2) @14,766,033 + third LOSS(2) @17,614,366
  @30M pair-identical（dup r5910側も閉鎖・336707c9クロスチェック）
- r5968: **INFLIGHT** — gate LOSS(2) @11,108,953 @15M 4/4 node-exact検証済み
- r5969: **PENDING** — 未到達（完了後verify_dup_closure2.sh 62d8760fがdup検証）

検査内容（T1-T9・行ごと）: done書式・max budgetで4pass・node-exact単一行・
done vs replay一致・昇格budgetの4pass INDET node-exact（nodes==budget）・
pp err空・third A/B pair-identity（indef行はBなし+nodes==cap+1を検証）・
third.done整合（prefix/suffix）・two-impl一致（両decisive時）。

WIN/LOSS conflict 0・node-exact violation 0。verdictの新規裁定は行わない
（既存のdone/third.doneからの構造再検証のみ）。

## ファイル

- `verify_tail_segment.sh` — 汎用構造検証器（bash・期待値のハードコードなし。
  dup義務の値検証は専用キット verify_dup_closure2.sh / dup ledger bdeabaff が担う）
- `output/tailsegment-run1.txt`, `output/tailsegment-run2.txt` — 2走分の出力
- `MANIFEST-sha256` — ファイルハッシュ

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費。WIN/LOSS裁定はchain ownerのみ。
nodesはdf-pn帳簿。本キットは構造検証のみを行い、勝敗を断定しない。
