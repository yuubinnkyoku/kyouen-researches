# MANIFEST — four-row-q8-selfseed-2adic-kmin-20261211

作成: 2026-12-11（高速レーン）・K2148 アメンド 1 の成果物一式。
sha256 ピン（作成時点・全ファイル）:

| ファイル | sha256 |
|---|---|
| README.md | d50c135cb6fd935c2f1fd0d35505560e2213f6defd60860e17586148f078a4ec |
| scripts/verify_2adic.js | 631ff6675a21500cf6677a3c06e53a423bcf6acbd4754cbcfd8f1d8c8b1ff0e0 |
| scripts/independent_pipeline.js | 81823d9e9bd7d95b90369403a092b5cc74d13cead156de57ec76e61f62f02857 |
| data/solvable_samples.json | 32f39ec086098e22c87f635ea1f5b7f563b00509db0d2e8d16a130f20dfc1e4a |
| data/unsolvable_samples.json | e5edddade30d20e68fcbf8e372fadf7796cc61281630fef49cde786cdc61092e |
| output/verify_2adic_summary.json | 71635ca345337590ae4843e5c924b566a438beb71a03a0b2eab0cd15a27948ff |
| output/indep_pipeline_results.json | 90e8e2921f8980736de2558506035d4c53e4d03be26ac4853580474b5f86aca8 |

実行検証（Node v22）: verify_2adic.js exit 0（allPass=true・bad=0・
K2148 キット出版データ 6 ファイルを CRT_KIT_DIR 指定で読む）・
independent_pipeline.js exit 0（allPass=true・可解 67/67 + 不可解 50/50）。
