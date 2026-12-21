#!/bin/sh
# K1482 fresh run — 単項 hyperoval 指数センサス q=256 拡張
# 実行環境の注意: 本 kit は Vibe sandbox の TypeScript 実行環境で開発・検証された
# (node 依存 API 不使用・pure TS)。node 系で動かす場合は ts-node / esbuild で
# 各ファイルを実行すれば同一出力になる (console.log(main()) のみ)。
#
# 想定手順 (sandbox):
#   1. probe_k1482.ts を実行 → 出力が out/probe_k1482.txt と完全一致すること
#   2. verify_k1482.ts を実行 → 出力が out/verify_k1482.txt と完全一致すること
#      (verify は q=256 member の (q+2 choose 3) 完全列挙を含むため数分程度)
#   3. 2 走実行して byte 同一であることを確認すること
#
# 出力の同一性確認は diff を用いる:
#   diff <(run probe_k1482.ts) out/probe_k1482.txt
#   diff <(run verify_k1482.ts) out/verify_k1482.txt
#
# 参考所要 (sandbox TS 実行環境): probe ~10 秒 / verify ~2-3 分。
# 判定・証明・開示は PROOF.md 参照。
set -e
echo "K1482 kit: run probe_k1482.ts and verify_k1482.ts in the TS runtime; compare with out/*.txt"
