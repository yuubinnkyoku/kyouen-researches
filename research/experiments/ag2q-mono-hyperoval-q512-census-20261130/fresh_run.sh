#!/bin/sh
# K1483 fresh run — 単項 hyperoval 指数センサス q=512
# 実行環境の注意: 本 kit は Vibe sandbox の TypeScript 実行環境で開発・検証された
# (node 依存 API 不使用・pure TS・console.log(main()) のみ)。
#
# 手順:
#   1. probe_k1483.ts を実行 → out/probe_k1483.txt と完全一致すること
#   2. verify_k1483.ts を実行 → out/verify_k1483.txt と完全一致すること
#      (verify は全指数の witness 探索と代表 6 member の C(514,3) 完全列挙を含み
#       数分程度かかる)
#   3. 2 走実行して byte 同一であることを確認すること
#
# 参考所要 (sandbox TS 実行環境): probe ~20 秒 / verify ~2-4 分。
# 判定補題 (slope-injectivity) の証明は K1482 PROOF §2。
set -e
echo "K1483 kit: run probe_k1483.ts and verify_k1483.ts in the TS runtime; compare with out/*.txt"
