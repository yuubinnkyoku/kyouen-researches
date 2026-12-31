# n11-14672 closure 第三者xcheck (0147z lane, 2026-12-31)

## 対象
n11-14672 battery の CLOSURE（63/63 全LOSS(2)、0105zレーン 2026-12-31 01:37Z、
closure commit `57cf4953`、ck22 完了 `768bb7ae`）に対する独立第三者検証。
kit は `research/experiments/n11-14672-battery-1717z-20261230/` の published artifacts
（input 2 + per-key raws 63×4 + merged 4 + logs 4 + verdict CSV = 263ファイル）。

## 手法
`xcheck_14672_closure.py` は kit のスクリプトを一切 import・実行せず、
raw 行（gate replay 行 / third 行 / legal probe / done marker）と keys ファイル・
verdict CSV を scratch から再解析する。engine の再実行は行わない。
pinned engine row semantics のもとで以下を検証:

- X1  keyset 63・ファイル集合の完全一致（gate/third/legal/done ×63、CSV 63行）
- X2  gate構造: pp1-4 node-exact・result-uniform、battery key は pp@15M が
     budget-exact INDET（nodes==budget==15,000,000）→ b1-4@30M node-exact。
     通常keyは pp@15M で直接 result=2。legal/lo/hi は keys ファイルと全行一致
- X3  third構造: 全ラングで A/B pair-identity（nodes/result/ttHits/ttOv 完全一致）、
     最終ラングは clean かつ result∈{1,2}、中間ラングは runlimit:cap で
     budget-exact（nodes==cap+1）かつ result=0、quads=95670 定数
- X4  two-impl concordance: gate result == third result == 2
- X5  LOSS-only: gate/third/CSV/done に WIN(1) 行がゼロ
- X6  CSV整合: key/legal/cap/verdict/nodes/third_* が raw 再導出値と一致
- X7  k18cal pins: gate nodes=2,794,769 result=2 legal=88、
     third nodes=3,206,199 ttHits=1,825,665 ttOverwrites=66,792 clean
- X8  per-key vs merged: raw-gate-passes 260行・raw-third 130行が
     per-key raws の全データ行と行単位で完全一致（closure message の
     "merge_raw 260/130" と一致）
- X9  escalation簿記: battery keys {492458, 492554}（gate 30M）、
     third-escalation keys {418253, 492568}（third 15M INDET → 30M clean）、
     deep escalation なし、third_cap 分布 {15M: 59, 30M: 4}
- X10 done/legal: KEY_DONE capres/res15 が raw と一致、legal probe は
     runlimit:cap で keys の legal と一致

## 結果
**ALL PASS 3516/0**（`output/xcheck.stdout.txt` 参照）。

## kit bridge 検証
- 262/263 ファイルは git blob SHA との byte-exact 検証済み（01:44Z env reset 前後で再bridge）。
- verdict CSV（repo blob `cd6f7662aa906eefeb78fd4b0d4cd5804c49bca2`）は repo 側が CRLF、
  bridge の write_file による LF 正規化のみの差で内容完全一致（remote 5514B → LF 5450B、
  差分は全64行の `\r` のみ、lone CR なし）。以上で 263/263 検証完了。

## mutation test（kit-mut コピーで実施、実施後削除）
- M1 gate node数改変（446129 pp1 10658698→10658699）→ X2/X6/X8 FAIL
- M2 CSV verdict 反転 2→1（446129）→ X6 FAIL
- M3 third pair-identity 破壊（350105 B行 nodes+1）→ X3/X8 FAIL
- M4 done marker tamper → X10 FAIL
- M4b done capres 15000000→30000000 → X10 FAIL
- M5 merged third 1行削除 → X8 FAIL（count 130→129）
- M6 keys legal 改変 114→115 → X2/X3/X6 FAIL

## 備考
- `legal-mismatch.log`（kit 同梱、21:30:18Z）に `LEGAL_MISMATCH 446129 derived= expected=114`
  が記録されているが、最終成果物は legal=114 で全面一致（keys・legal probe・gate全行・
  third全行・CSV）。生成時の一時的な derived 計算失敗のログであり最終状態との矛盾なし。
- エピステミック状態: **11×11空盤は UNKNOWN**。verdicts は不消費、全行 adoption-pending
  scratch、WIN/LOSS adjudication は chain owner 専権。本xcheckは published-artifact の
  整合検証であり engine の再実行ではない。
