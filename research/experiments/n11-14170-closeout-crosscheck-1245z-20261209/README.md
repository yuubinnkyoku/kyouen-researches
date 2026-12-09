# n11-14170-closeout-crosscheck-1245z-20261209 — 14170 full class（58行）第三者構造交差検証（完了前 edition）

## 目的

14170レーン（rows 5912-5969・58行・FULL CLASS）の完了前closeout交差検証。
owner側1050Z inflight preverify（n11-14170-inflight-preverify-1050z-20261209・
snapshot 52行・PREVERIFY_OK=178）の**独立第二実装**として、bash汎用構造
検証器（T1-T9・verdict期待値ハードコードなし）で全done行を一次資料から
再検証する。**出版時点でr5968 third実行中・r5969未到達**。レーン完了後に
再実行すればfull-class closeout検証として完結する（driver完了時に
LANE14170_DONEがlogに書かれる）。

## 結果（run1/run2 byte-identical・exit 0）

**CLOSEOUT14170_OK=557 BAD=0（2走byte一致）**・WIN/LOSS conflict 0・
node-exact violation 0。

56 done行の状態分布:
- **CLOSED 48行**（gate WIN(1) 8行 + LOSS(2) 40行・全てgate 4/4 node-exact
  @max budget + third A/B pair-identical + two-impl一致）
- **TWO-IMPL-OPEN 6行**（in-lane third indef @30M・外部60M電池で閉鎖済み5行:
  r5919（237th kit WIN(1) @30,197,281）・r5931（89859915 WIN(1) @31,921,560）・
  r5952（616fb772 LOSS(2) @35,827,250）・r5964（5228ca2f LOSS(2) @33,381,208）・
  r5965（82943b28 WIN(1) @30,369,928）・r5966（7b95f966 prereg・実行中））
- **GATE-OPEN 2行**（full-INDET @30M・外部100M電池で閉鎖済み:
  r5950（216f91f6 LOSS(2) @36,145,025 @100M）・r5961（3ae5b24b LOSS(2)
  @39,965,718 @100M））
- r5968 INFLIGHT（gate LOSS(2) @11,108,953 @15M 4/4検証済み・third実行中）
- r5969 PENDING（最終行・完了で58/58）

dup義務・pin（r5929==r1278・r5947==r597・r5954==r649・r5960==r5794・
r5964==r5853・r5967==r5910）は専用キット・台帳（de8a7c1f・877cd268・
bdeabaff・336707c9ほか）で値検証済み。本キットは構造側を担う。

検査内容（T1-T9）: done書式（decisive 3フィールド/full-INDET 4フィールド
`indef`サフィックス両対応）・max budget 4pass・node-exact単一行・done vs
replay一致・昇格budgetの4pass INDET node-exact（nodes==budget）・pp err空・
third A/B pair-identity（indef行はBなし+nodes==cap+1）・third.done整合・
two-impl一致（両decisive時）。

## ファイル

- `verify_closeout_14170.sh` — 汎用構造検証器（bash・1行1grep最適化）
- `output/closeout14170-run1.txt`, `output/closeout14170-run2.txt`
- `MANIFEST-sha256`

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費。WIN/LOSS裁定はchain ownerのみ。
nodesはdf-pn帳簿。本キットは構造検証のみを行い、勝敗を断定しない。
