# n9 ge19 plain-CN2ソルバ判定レーン（2026-12-08）

宣言: research/log/2026-12-08-n9-ge19-method-adaptation-declaration.md
（2026-12-03 テイクオーバー宣言の手法適応版・受入条件は同宣言を踏襲）。

## 目的

9×9 盤の安全 19 石配置の存在判定 = plain CNF `n9_ge19.cnf`
（at-least-19 逐次カウンタ符号化・1,449 vars / 34,525 clauses・FNV-1a-64 `e7dfa0c0c01cbf81`・
n9-k9-upper-sat-20261115 生成・ピン一致確認済み）の SAT/UNSAT。
UNSAT ⟹ W9（18石証人）と合わせ K_9=18 が repo 内で確定（K0029 注記更新を含めて出版）。
SAT ⟹ 19 石証人を復号・独立検証して K_9>=19 として出版。

## 現在の状態: INDET（判定実行中・不在・上界の主張は一切しない）

- minicdcl.js（主判定・自作競争的CDCL）と fastsat.js（交差・repo標準）の
  2ソルバをバックグラウンドで実行中。両系の UNSAT 一致が出版条件。
- minicdcl 単独 UNSAT の場合は出版せず INDET 記録 + DRAT 証跡保存のみ
  （単一実装の UNSAT を上界の出版根拠にしない）。
- SAT の場合は1実装でも証人の独立検証（det4 全組 + census 交差）で確定させる。

## ファイル

- scripts/minicdcl.js — 主判定ソルバ（スクラッチ実装・fuzz 検証済み）
- scripts/fuzz_minicdcl.js — 乱数3-SAT総当たり差分検証器（900インスタンス・0不一致）
- scripts/gen_cnf_general.mjs — (n,K) パラメータ化 CNF 生成器
  （n=9 K=18/19 で pinned gen_n9_cnf.mjs とバイト同一を確認済み）
- results/controls-20261208.json — 制御・較正の機械可読記録
- fastsat.js は sat-fastcdcl-20261114 のものを byte-exact 使用（重複配置しない）。

## 制御・較正（2026-12-08 現環境で実施・詳細は controls JSON）

| 対象 | 期待 | 結果 |
|---|---|---|
| gen_n9_cnf.mjs ALL CHECKS | F_9=29,152・FNV両ピン | PASS |
| W9 ge18 充足 | 違反0節 | PASS（第三系・det4 0/3,060） |
| n5_ge9 / n5_ge10 | SAT / UNSAT | SAT ✓ / UNSAT ✓（fastsat） |
| n7_ge14 / n7_ge15 | SAT / UNSAT | SAT ✓（両ソルバ）/ UNSAT ✓（minicdcl 572,840 conflicts・決定論的） |
| n8_ge15 | SAT | SAT ✓（両ソルバ） |
| n8_ge16 | UNSAT（K_8=15 再確認） | 未完（minicdcl 270秒・>1.6M conflicts） |
| fastsat n7_ge15 | UNSAT | TIMEOUT（180-230秒・269万+ conflicts・4設定全滅）→ minicdcl を主判定とする根拠 |

## 実行構成

- minicdcl: node minicdcl.js n9_ge19.cnf --drat=<file>（デフォルト設定）
- fastsat: node fastsat.js --vdecay=0.995 --base=8192 --mini=1 --drat=<file> n9_ge19.cnf
- 2コア環境・1コア1本・resume 非対応（死亡時は同一コマンドで最初から）。

## エピステミック規約

- 有限盤面（9×9）の完全判定のみ。n≠10 へ外挿しない。
- 有限計算・観測・独立検証・数学的証明を混同しない。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- 実行環境はユーザーのPCに非到達（scheduled task 実行）。
