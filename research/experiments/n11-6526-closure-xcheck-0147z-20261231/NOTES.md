# n11-6526 closure 第三者xcheck (0147z lane, 2026-12-31)

## 対象
n11-6526 battery の CLOSURE（63/63 全LOSS(2)、1245zレーン 2026-12-30 13:33Z、
closure commit `bcf8dee3`、ck39 + CLOSURE）に対する独立第三者検証。
kit は `research/experiments/n11-6526-battery-1526z-20261228/` の published artifacts
（input 2 + per-key raws 63×4 + merged 4 + verdict CSV = 259ファイル）。

## 結果
**ALL PASS 3630/0**（verdict chain）。ただし **DEFECT D1** を1件検出・確定した
（下記）。11×11空盤は引き続き UNKNOWN。

## 手法
`xcheck_6526_closure.py` は kit スクリプトを一切 import・実行せず、raw 行と
keys ファイル・verdict CSV を scratch から再解析する（engine 再実行なし）。

- X1  keyset 63・ファイル集合完全一致
- X2  gate構造: pp1-4 node-exact、battery 4キー {181287, 192714, 199027, 217595} は
     pp@15M budget-exact INDET → b1-4@30M node-exact LOSS(2)。通常59キーは pp@15M 直接 result=2
- X3  third構造: 全キー単一ラング・clean・pair-identical、escalation 0
- X4  two-impl concordance: gate == third == 2
- X5  LOSS-only: WIN(1) 行ゼロ
- X6  CSV整合: 63行全て raw 再導出値と一致（verdict/nodes/third_*）
- X7  k18cal pins: gate 38行全て nodes=2,794,769 result=2 legal=88、
     third 19行全て nodes=3,206,199 ttHits=1,825,665 ttOv=66,792 clean
- X8  per-key vs merged: third 126行は per-key と完全一致。gate は subset 検証 PASS
     （merged の全行が per-key に裏付けられる、偽装行ゼロ）+ D1 shape 検証
- X9  escalation簿記: battery 4キー、third-esc 0、third_cap dist {15M:59, 30M:4}
- X10 done/legal: capres/res15/legal probe 全一致

## DEFECT D1: 出版済み merged raw-gate-passes.txt の欠損（publish経路の~64KB切断）
- closure message は「merge_raw (268 gate rows)」と主張するが、出版された
  `output/raw/raw-gate-passes.txt`（blob `64da3ee779`、closure commit で新規追加、
  以降変更なし）は **179行のみ**（21キー分の行が欠落、220534はpp3まで）。
- **原因確定**: 出版済みファイル（63,971B・714行）は、merge_raw_6526.sh の
  決定的アルゴリズムで完全な per-key raws から再構築した正解
  （95,916B・1,070行・268 data rows）の**完全な byte prefix** である
  （`reb[:63971] == pub` を検証済み、切断点は220534 pp3ブロック直後）。
  714行はclosure commitのraw-gate-passes.txt追加行数「+714」と一致する。
  すなわち merge 自体は完走し（echo が268行を報告、closure message に反映）、
  **publish経路（file_system read/write の ~64KB byte budget）で切断された**
  と確定できる。本xcheck環境でも同一内容の読み取りが同じ63,971Bで再現切断し、
  予備知識（~64KB超ファイルはchunked read必須）と整合する。
  raw-third.txt（18,079B）は64KB未満のため無事であり、verdict CSV（63行）・
  build-verdict log も完全。**verdict chain（per-key raws → CSV）への影響なし**
  （CSV は切断前の完全な merge 出力から生成された）。
- 修正案: 本 xcheck が生成した `output/raw-gate-passes-rebuilt.txt`
  （268行、95,916B、per-key multiset と完全一致、出版済み179行をすべて含む）
  を chain owner が採用するか、merge_raw_6526.sh を再実行して
  **chunked readで**再出版する。いずれにせよ closure の勝敗主張（63/63 LOSS）は
  per-key raws で完全に再導出済みであり影響を受けない。

## kit bridge 検証
- 258/259 ファイルは git blob SHA との byte-exact 検証済み。
- verdict CSV（repo blob `8c2f449737358d1f0b6511d79aa0e4debef545b3`、CRLF 5527B）は
  LF 正規化のみの差で内容完全一致（LF 5463B、差は全64行分の `\r` のみ、
  CRLF 再展開で blob 一致を確認）。259/259 検証完了。

## mutation test（kit-mut コピーで実施、実施後削除）
- M1 gate node数改変（34287 pp1）→ X2/X6 FAIL
- M2 CSV verdict 反転 2→1（34287）→ X6 FAIL
- M3 third pair-identity 破壊（34287 B行）→ X3/X8 FAIL
- M4 done capres 改変 → X10 FAIL
- M5 merged third 1行削除 → X8 FAIL
- M6 keys legal 改変 109→110 → X2/X6 FAIL
- M7 merged gate への偽装行追加 → X8 subset FAIL + D1 shape FAIL
- M8 merged gate から別キー行削除（D1 shape 変更）→ X8 D1 shape FAIL

## エピステミック状態
**11×11空盤は UNKNOWN**。verdicts は不消費、全行 adoption-pending scratch、
WIN/LOSS adjudication は chain owner 専権。本xcheckは published-artifact の整合検証
であり engine の再実行ではない。
