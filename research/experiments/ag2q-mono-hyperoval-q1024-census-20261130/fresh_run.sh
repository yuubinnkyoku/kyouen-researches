#!/bin/sh
# K1484 fresh run — 単項 hyperoval 指数センサス q=1024
# 実行: run_typescript (TS sandbox) で probe/verify を実行し out/*.txt と比較。
# 予算: probe ~20s・verify ~60s (16MiB メモリ上限内で sort-scan 方式必須)。
set -e
echo "== probe =="
# probe_k1484.ts を TS sandbox で実行 → out/probe_k1484.txt と byte 比較
echo "== verify =="
# verify_k1484.ts を TS sandbox で実行 → out/verify_k1484.txt と byte 比較
echo "compare with out/*.txt"
