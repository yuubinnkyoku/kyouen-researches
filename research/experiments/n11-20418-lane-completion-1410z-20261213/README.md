# n11 20418 lane completion (1410z, 2026-12-13)

**LANE20418_DONE 2026-12-13 14:10:42Z** (59/59 rows, probe worklist
rows 8194-8252, FULL CLASS)。227th lane。completion flow
(assembler → consolidate → gather → parse-exact verify → pincheck) を
一括実行し全段階 PASS (rc=0)。

**11x11 空盤の勝敗は UNKNOWN のまま。本キットは lane 計測の完走と
検証であり、verdicts は消費しない。全行は adoption-pending scratch
であり、class-level の裁定は chain owner 専限。**

## 結果サマリ (assembler / verify-report-20418.txt)

```
rows_total=59 measured=59 pending=0
win=2 loss=57 indef=0
win_rows=[8203, 8238]
indef_rows=[]
two_impl_measured=59 agree=59
BAD=0
```

- 59行すべてが 15M gate 4/4 node-exact + third pair node-identical で
  完了。INDET 行なし（4137 lane で観測されているような residue は
  本 lane には存在しない）。
- two-impl agreement 59/59（gate と third_impl.js の2実装が全行一致）。

## pincheck 7/7 PASS (PINCHECK_BAD=0)

7つの armed pin がすべて node-exact で放電:

```
r8203=r817  (153rd-class16901)  WIN(1) gate @3,670,429  third @4,219,297
r8205=r1997 (208th-class16686)  LOSS(2) gate @6,566,159  third @7,889,833
r8225=r6715 (180th-class18683) LOSS(2) gate @9,845,678  third @11,644,822
r8232=r6832 (181st-class19299) LOSS(2) gate @5,752,841  third @6,767,729
r8238=r907  (153rd-class19749) WIN(1) gate @4,343,605  third @4,995,320
r8248=r6894 (181st-class19299) LOSS(2) gate @7,381,639  third @8,632,350
r8252=r6952 (20423 lane measured, forward-pinned pair)
            LOSS(2) gate @6,857,128  third @8,107,003
```

r8252 は forward anchor（20423 lane が先に測定した値を本 lane が
node-exact で再現）。

## parse-exact verify

gather 728 ファイル / 229,831 bytes が lane output と byte-exact 照合
**PARSE_EXACT_OK 728**。gather 自体を in-repo 出版
（`input/lane-output-gather-20418.txt`, sha256
584e1628ffc069ea57065e7783285b2ab9bcf2fff52b828c91941a21a8c105f5）する
ため、repo copy だけで独立再導出・再検証が可能（16513 completion kit
と同じ形式）。

## lane 履歴（本日の wipe 生存記録）

- 本日5回のコンテナ wipe を経て完走。lane log の restart 回数は 5回
  （1100z reclaim #3 relaunch → 12:05Z wipe 後 relaunch → 1230z takeover
  relaunch → 13:27Z wipe 後 relaunch）。
- 各回復で zero-loss を pinned fleetwipe_xcheck.py が機械検証
  （最終 849 MATCH BAD=0・20418 は 282 MATCH BAD=0）。
- 1230z takeover (claim 4d8155f6) 以降の pin 放電は本セッションが
  経時観測: r8225 (12:05Z) → r8232 (13:01Z) → r8238 (13:22Z) →
  r8248 (13:58Z) → r8252 (14:10Z)。いずれも pincheck の最終値と同一。
- 完走時の complete_20418.sh は 1230z rcfix 適用版（pipefail +
  rc 伝播・`research/log/2026-12-13-n11-completion-toolchain-rcfix-1310z.md`）。

## ファイル

- `input/lane-output-gather-20418.txt` — lane output 全 728 ファイルの
  published gather 形式
- `output/` — build.log（completion flow transcript）・lane20418.log・
  results-gate-20418.csv・verify-report-20418.txt・raw-gate-passes.txt・
  raw-third.txt・raw-k18cal.txt
- `scripts/` — assemble_lane20418.py・consolidate_lane20418.py・
  build_gather_20418.sh・verify_gather_parse_exact.py・
  pincheck_20418.py・gen_manifest.py・lane20418.sh
- `MANIFEST-sha256` — 上記全ファイルの sha256
