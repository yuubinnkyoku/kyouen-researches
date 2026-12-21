# n9 ge19 D4 lex-leader 対称性Breaking 符号化（2026-12-18 1200z）

修正宣言: research/log/2026-12-18-n9-ge19-sym-amendment-1200z.md
（2026-12-18 再テイクオーバー宣言の分岐表 A-D への追加 E-G を、
ge19 sym verdict 観測前に固定する。A-D は変更なし・そのまま有効。）

## 目的

9×9 盤の安全 19 石判定に、盤面対称群 D4（8元）の lex-leader 対称性Breaking を
追加した第3符号化 `n9_ge19_sym.cnf` を導入し、plain grind（~11M conflicts INDET）
に対する探索レバーとして機能させる。

## 符号化と健全性

- `n9_ge19_sym.cnf` = pinned plain `n9_ge19.cnf`（FNV-1a-64 `e7dfa0c0c01cbf81`）の
  完全な節集合 + D4 の7非自明元（rot90/rot180/rot270/transpose/antitranspose/
  vflip/hflip）それぞれに対する Crawford 型 lex-leader 節。aux 528 vars。
  計 1,977 vars / 37,686 clauses（base 34,525 + LL 3,161）、641,429 bytes、
  FNV-1a-64 `e35e43e95257c46b`。
- base 部分は `gen_cnf_general.mjs` 出力と毎回バイト同一検証（generator 内蔵）。
  LL 節は cell 変数（1..81, row-major）と新規 aux のみを参照し、pinned base に触れない。
- 健全性: base の cell 変数への射影「≥19石かつ禁じ4点組を含まない」は D4 不変。
  LL は各 D4 軌道の lex-min 元のみを残す。よって
  **safe 19石集合が存在 ⟺ 正準 safe 19石集合が存在**。
  UNSAT(sym) ⟹ K_9 ≤ 18、SAT(sym) ⟹ 19石証人が直接得られる。

## 制御: n=4 完全列挙（有限全称検証）+ 既知インスタンス（sym_battery.mjs、55/55 PASS）

| 対象 | 期待 | cdcl2 | minicdcl |
|---|---|---|---|
| n=4, K=1..16 全て | 2^16 全列挙 ground truth（max safe = 7） | 全一致 | 全一致 |
| n5_ge9_sym | SAT | SAT（584 c） | SAT（302 c） |
| n5_ge10_sym | UNSAT | UNSAT（1,526 c） | UNSAT（1,361 c） |
| n7_ge14_sym | SAT | SAT（53,772 c / 1.8s） | SAT（3,976 c / 0.2s） |
| n7_ge15_sym | UNSAT | UNSAT（319,410 c / 14.1s） | UNSAT（263,258 c / 26.8s） |
| n8_ge15_sym | SAT | SAT（123,267 c / 5.3s） | SAT（170,534 c / 15.9s） |
| 全 SAT モデル | safe ∧ ≥K ∧ D4軌道lex-min | 全て検証PASS | 全て検証PASS |

K_4 = 7 は既知値（K0029・K2026）と一致（本キットは新規主張なし）。

### conflicts 削減の観測（ge19 以外の対照インスタンス・観測のみ）

| インスタンス | plain (cdcl2 v2) | sym (cdcl2) | 比 |
|---|---|---|---|
| n5_ge10 UNSAT | 4,366 | 1,526 | 2.9倍 |
| n7_ge15 UNSAT | 645,433 / 30.4s | 319,410 / 14.1s | 2.0倍（時間2.2倍） |
| n7_ge14 SAT | 306,800 | 53,772 | 5.7倍速 |
| n8_ge15 SAT | 29,208 | 123,267 | 4.2倍遅（SAT はインスタンス依存） |

## ファイル

- `scripts/gen_sym_cnf.mjs`: 符号化 generator（決定論的・base byte-check 内蔵）
- `scripts/sym_battery.mjs`: 上記制御電池（決定論的・exit 0 で全PASS）
- `results/battery-20261218.log`: 電池実行ログ
- `results/sym-cnf-20261218.json`: 機械可読記録（FNV pin・LL内訳・観測）

## エピステミック規約

- sym CNF 本体は repo に push しない（慣例: FNV pin + generator からの再生成）。
- conflicts 削減率の主張は ge19 以外の対照に限る。ge19 への外挿はしない。
- verdict の取り扱いは修正宣言の分岐表 E-G（sym grind は宣言コミット後に開始）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
- 実行環境: node v22.23.5・外部ネット遮断・bash 呼び出し間でプロセス非生存。