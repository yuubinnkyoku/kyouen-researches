# ag2q-evenchar-complete-cap-pg-arc-correspondence-20261129

AG(2,q) 完全 cap と PG(2,q) 完全 arc の対応 (定理A/B・全称・初等) と、
q=4/q=8 全数での「完全 cap は常に u∈{0,2}」観測、予想C1。

- PROOF.md: 定理A/B の証明・系・[EXHAUSTIVE] 観測・予想C1・制限
- scripts/enum_complete_u.js: impl A (Node DFS 全 cap 列挙・完全 cap の u-hist)
- scripts/q4_complete_u_brute.py + scripts/verify_b.py: impl B (q=4 2^16 力ず)
- out/completeu_q4.json, out/completeu_q8.json: impl A 出力
- out/q4_complete_u_brute.json: impl B 出力 (impl A と完全一致)

宣言log: research/log/2026-11-29-ag2q-evenchar-complete-cap-pg-arc-correspondence-declaration.md
知識項目 (仮): research/knowledge/items/K1424-ag2q-evenchar-complete-cap-pg-arc-correspondence.md
